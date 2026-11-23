"""Aplatit paa.json en une liste de questions uniques, avec les signaux utiles au tri.

Signaux par question :
- nb_serp : sur combien de recherches de départ Google l'a affichée (pertinence vue par Google) ;
- rang_min : sa meilleure position dans le bloc (1 = affichée d'emblée) ;
- domaines : qui tient la réponse aujourd'hui (seulement pour les questions dépliées) ;
- sujet : la question parle-t-elle de tabouret / chaise de bar / bar / îlot (sinon « hors sujet ? ») ;
- deja_hn : la question la plus proche déjà posée en titre sur une collection ou l'accueil ;
- semrush : le mot-clé de l'onglet Blog du tableur SEMrush le plus proche, avec son volume.

Sortie : questions.json et questions.csv (séparateur ;) dans ce dossier.
"""
import csv
import json
import re
import unicodedata
from pathlib import Path

import openpyxl

ICI = Path(__file__).parent
XLSX = ICI.parents[3] / "04_CERVEAU_NICHE_ET_SOURCING" / "Recherches" / "2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx"

VIDES = set("a au aux avec ce ces comment d de des du en est et faut il ils la le les l un une pour quel quelle quels quelles qu que qui sur sa son ses se peut on y t elle pas ou où dans par plus moins bien mon ma mes votre vos est-ce ce-que".split())


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"(\d)\s*cm\b", r"\1 cm", s)
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def mots(s: str) -> set:
    return {m for m in norm(s).split() if m not in VIDES and len(m) > 1}


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


SUJET = re.compile(r"tabouret|chaise|bar\b|ilot|comptoir|plan de travail|snack|mange debout|assise|table haute|verin")


def main() -> None:
    paa = json.loads((ICI / "paa.json").read_text(encoding="utf-8"))
    hn = json.loads((ICI / "hn_existants.json").read_text(encoding="utf-8"))
    hn_q = [(h, mots(h["titre"])) for h in hn if h["titre"].endswith("?")]

    wb = openpyxl.load_workbook(XLSX, read_only=True)
    sem = [(r[0], r[1]) for r in wb["Blog"].iter_rows(min_row=5, values_only=True) if r and r[0] and isinstance(r[1], (int, float))]
    sem_m = [(k, v, mots(k)) for k, v in sem]

    uniq: dict[str, dict] = {}
    for seed, v in paa.items():
        for p in v["paa"]:
            k = norm(p["q"])
            u = uniq.setdefault(k, {"question": p["q"], "seeds": set(), "rang_min": p["rang"], "domaines": set()})
            u["seeds"].add(seed)
            u["rang_min"] = min(u["rang_min"], p["rang"])
            if p.get("domaine"):
                u["domaines"].add(p["domaine"])

    lignes = []
    for k, u in uniq.items():
        m = mots(u["question"])
        best_hn = max(hn_q, key=lambda h: jaccard(m, h[1]), default=(None, set()))
        j_hn = jaccard(m, best_hn[1]) if best_hn[0] else 0
        best_sem = max(sem_m, key=lambda s: (len(s[2] & m) / len(s[2]) if s[2] else 0, s[1]), default=None)
        cov = len(best_sem[2] & m) / len(best_sem[2]) if best_sem and best_sem[2] else 0
        lignes.append({
            "question": u["question"],
            "nb_serp": len(u["seeds"]),
            "rang_min": u["rang_min"],
            "domaines": ", ".join(sorted(u["domaines"])),
            "sujet": "oui" if SUJET.search(k) else "hors sujet ?",
            "deja_hn": f'{best_hn[0]["page"]} : {best_hn[0]["titre"]} ({j_hn:.2f})' if j_hn >= 0.5 else "",
            "semrush": f"{best_sem[0]} ({best_sem[1]})" if cov == 1 else "",
            "seeds": " | ".join(sorted(u["seeds"])),
        })
    lignes.sort(key=lambda x: (x["sujet"] != "oui", -x["nb_serp"], x["rang_min"]))
    (ICI / "questions.json").write_text(json.dumps(lignes, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(ICI / "questions.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]), delimiter=";")
        w.writeheader()
        w.writerows(lignes)
    print(len(paa), "recherches,", len(lignes), "questions uniques,", sum(1 for x in lignes if x["sujet"] == "oui"), "dans le sujet")


if __name__ == "__main__":
    main()
