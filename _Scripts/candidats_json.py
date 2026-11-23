#!/usr/bin/env python3
"""Écrit et vérifie le candidats.json d'une campagne de recherche produit (seul écrivain du fichier).

  python3 _Scripts/candidats_json.py construire <dossier> [--corriger]
  python3 _Scripts/candidats_json.py verifier <dossier>

Sortie : une faute par ligne, `faute: <id ou campagne> : <texte>`, code 1 s'il y en a.

CONTRAT de <dossier>/candidats.json (schema 1)
  {"schema": 1,
   "campagne": {numero (int|null), dossier (nom du dossier = clé), date, titre, canal, canal_source, marche},
   "candidats": [{id, nom, canal, reference, pays, verdict, rang, raison, mesures, sources,
                  vetos, grille, concurrents, delai_fournisseur}]}
  canal            : google | meta | double (null si non déductible)
  canal_source     : declare (fiches.json) | deduit (ancien classeur converti)
  verdict          : retenu | reserve | ecarte | a_mesurer ; rang seulement pour retenu ; raison obligatoire si ecarte
  mesures          : les 21 clés de MESURES, toutes présentes, null tant que non relevées.
                     intention et courbe_4_semaines : texte ; rentabilite : RENTABILITES ; le reste : nombre.
  sources          : {mesure: {outil, date[, approximatif: true]}} ; toute mesure non nulle en exige une, sauf les
                     mesures calculées (coefficient, pv_ht, contribution, cac_max, roas_point_mort, cac_prevu_*,
                     conversion_mini, rentabilite). approximatif n'est admis que si canal_source = deduit.
  vetos            : [{code, libelle, etat}] ; grille : {echelle, total, criteres:[{code, libelle, note, sur}]} | null
  concurrents      : [{domaine, pays, ads_actives, ads_plus_un_mois, ads_inactives, visites}]
  reference: true  : niche de comparaison, jamais comptée dans les totaux.

ENTRÉES de construire, dans <dossier>/_donnees/
  rows.json   : format de build_recherche.py (lignes[{A..Q, cpc_ubersuggest, frais_variables_ht}]).
                Lues sur la ligne : nom (A), cout_livre (D), prix_vente_ttc (E), cpc, frais_variables_ht,
                quand la fiche ne les porte pas.
  fiches.json : {"schema": 1,
                 "campagne": {titre, canal, marche, date},
                 "fiches": [{id (facultatif, sinon slug du nom), nom (= colonne A de la ligne), canal (facultatif,
                             sinon celui de la campagne), reference, pays, verdict, rang, raison,
                             mesures: {clés non calculées}, sources: {mesure: {outil, date}},
                             vetos, grille, concurrents, delai_fournisseur}]}
  Une fiche s'apparie à sa ligne par `nom` (NFC, espaces réduits). Les mesures calculées sont écrasées par le calcul
  de rentabilite(), jamais lues de la fiche. Canal double : calcul Google + ROAS de point mort ; rentabilite = méthode Google.
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

SCHEMA = 1
CANAUX = ("google", "meta", "double")
VERDICTS = ("retenu", "reserve", "ecarte", "a_mesurer")
RENTABILITES = ("rentable", "rentable_2_pct", "conversion_trop_haute", "pas_rentable")
MESURES = ("volume_fr", "cpc", "difficulte", "intention", "ads_actives", "ads_plus_un_mois", "ads_inactives",
           "courbe_4_semaines", "prix_vente_ttc", "cout_livre", "coefficient", "plancher_detail_fr",
           "frais_variables_ht", "pv_ht", "contribution", "cac_max", "roas_point_mort", "cac_prevu_0_5",
           "cac_prevu_2", "conversion_mini", "rentabilite")
CALCULEES = ("coefficient", "pv_ht", "contribution", "cac_max", "roas_point_mort", "cac_prevu_0_5",
             "cac_prevu_2", "conversion_mini", "rentabilite")
ETATS_VETO = ("leve", "en_attente", "tombe")
TEXTES = ("intention", "courbe_4_semaines")
ORDRE_CANDIDAT = ("id", "nom", "canal", "reference", "pays", "verdict", "rang", "raison", "mesures", "sources",
                  "vetos", "grille", "concurrents", "delai_fournisseur")
# mêmes constantes que build_recherche.py (non importées : ce script n'exige pas openpyxl)
TVA = 1.2
SEUIL_ROAS_META = 2
MARGE_NETTE_VISEE = 0.45
BORNE_BASSE, BORNE_HAUTE, CONV_PLAFOND = 0.005, 0.02, 0.025


def norm(s) -> str:
    return " ".join(unicodedata.normalize("NFC", str(s)).split())


def slugifier(nom: str) -> str:
    s = unicodedata.normalize("NFKD", str(nom)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def nombre(cellule):
    """« 64,90 » -> 64.9 ; « à relever », vide ou illisible -> None."""
    if isinstance(cellule, bool):
        return None
    if isinstance(cellule, (int, float)):
        return float(cellule)
    s = re.sub(r"[\s  €]", "", str(cellule or "")).replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def rentabilite(canal: str, m: dict) -> dict:
    """Mêmes calculs que formules() de build_recherche.py ; None dès qu'une entrée manque."""
    out = dict.fromkeys(CALCULEES[1:])
    ttc, cout, frais, cpc = (nombre(m.get(k)) for k in ("prix_vente_ttc", "cout_livre", "frais_variables_ht", "cpc"))
    pvht = ttc / TVA if ttc is not None else None
    contrib = pvht - cout - frais if None not in (pvht, cout, frais) else None
    cacmax = contrib - MARGE_NETTE_VISEE * pvht if contrib is not None else None
    ar = lambda v, n=2: None if v is None else round(v, n)  # noqa: E731
    out.update(pv_ht=ar(pvht), contribution=ar(contrib), cac_max=ar(cacmax))
    if canal in ("google", "double") and cpc is not None:
        out.update(cac_prevu_0_5=ar(cpc / BORNE_BASSE), cac_prevu_2=ar(cpc / BORNE_HAUTE))
        if cacmax is not None:
            conv = cpc / cacmax if cacmax > 0 else None
            out["conversion_mini"] = ar(conv, 4)
            if cacmax <= 0:
                out["rentabilite"] = "pas_rentable"
            elif cpc / BORNE_BASSE <= cacmax:
                out["rentabilite"] = "rentable"
            elif cpc / BORNE_HAUTE <= cacmax:
                out["rentabilite"] = "rentable_2_pct"
            else:
                out["rentabilite"] = "conversion_trop_haute" if conv > CONV_PLAFOND else "pas_rentable"
    if canal in ("meta", "double") and contrib is not None:
        roas = pvht / contrib if contrib > 0 else None
        out["roas_point_mort"] = ar(roas)
        if canal == "meta":
            out["rentabilite"] = "rentable" if roas is not None and roas <= SEUIL_ROAS_META else "pas_rentable"
    return out


def _lire(chemin: Path):
    return json.loads(chemin.read_text(encoding="utf-8"))


def construire(dossier: Path, corriger: bool = False) -> list[str]:
    dossier = Path(dossier)
    sortie = dossier / "candidats.json"
    if sortie.exists() and not corriger:
        return ["faute: campagne : candidats.json existe déjà, relancer avec --corriger"]
    try:
        lignes = _lire(dossier / "_donnees" / "rows.json")["lignes"]
        fiches = _lire(dossier / "_donnees" / "fiches.json")
    except (OSError, ValueError, KeyError) as e:
        return [f"faute: campagne : entrées illisibles dans _donnees/ ({e})"]
    camp = fiches.get("campagne") or {}
    par_nom = {norm(l.get("A", "")): l for l in lignes}
    fautes, candidats = [], []
    for f in fiches.get("fiches", []):
        ident = f.get("id") or slugifier(f.get("nom", ""))
        ligne = par_nom.get(norm(f.get("nom", "")))
        if ligne is None:
            fautes.append(f"faute: {ident} : aucune ligne de rows.json pour le nom « {f.get('nom')} »")
            continue
        canal = f.get("canal") or camp.get("canal")
        m = {k: None for k in MESURES}
        m.update({k: (v if k in TEXTES else nombre(v)) for k, v in (f.get("mesures") or {}).items()
                  if k in m and k not in CALCULEES})
        for cle, col in (("prix_vente_ttc", "E"), ("cout_livre", "D"), ("cpc", "cpc_ubersuggest"),
                         ("frais_variables_ht", "frais_variables_ht")):
            if m[cle] is None:
                m[cle] = nombre(ligne.get(col))
        calc = rentabilite(canal, m)
        m.update(calc)
        if m["prix_vente_ttc"] and m["cout_livre"]:
            m["coefficient"] = round(m["prix_vente_ttc"] / m["cout_livre"], 2)
        c = {"id": ident, "nom": f.get("nom"), "canal": canal, "reference": bool(f.get("reference")),
             "pays": f.get("pays"), "verdict": f.get("verdict"), "rang": f.get("rang"), "raison": f.get("raison"),
             "mesures": m, "sources": f.get("sources") or {}, "vetos": f.get("vetos") or [],
             "grille": f.get("grille"), "concurrents": f.get("concurrents") or [],
             "delai_fournisseur": f.get("delai_fournisseur")}
        candidats.append({k: c[k] for k in ORDRE_CANDIDAT})
    if fautes:
        return fautes
    num = re.search(r"Campagne (\d+)", dossier.name)
    doc = {"schema": SCHEMA,
           "campagne": {"numero": int(num.group(1)) if num else None, "dossier": unicodedata.normalize("NFC", dossier.name),
                        "date": camp.get("date"), "titre": camp.get("titre"), "canal": camp.get("canal"),
                        "canal_source": "declare", "marche": camp.get("marche")},
           "candidats": candidats}
    sortie.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return []


def charger(dossier: Path) -> dict:
    """Lit candidats.json et valide sa structure ; ValueError listant les fautes."""
    chemin = Path(dossier) / "candidats.json"
    if not chemin.is_file():
        raise ValueError("faute: campagne : candidats.json absent")
    try:
        d = _lire(chemin)
    except ValueError as e:
        raise ValueError(f"faute: campagne : candidats.json illisible ({e})")
    fautes = []
    if not isinstance(d, dict) or not isinstance(d.get("campagne"), dict) or not isinstance(d.get("candidats"), list):
        fautes.append("faute: campagne : structure attendue {schema, campagne, candidats[]}")
    elif not all(isinstance(c, dict) and isinstance(c.get("mesures"), dict) and isinstance(c.get("sources"), dict)
                 for c in d["candidats"]):
        fautes.append("faute: campagne : chaque candidat doit porter des objets mesures et sources")
    if fautes:
        raise ValueError("\n".join(fautes))
    return d


def verifier_donnees(d: dict) -> list[str]:
    """Contrôle du contrat sur un dict déjà chargé (pur)."""
    fautes = []
    camp = d["campagne"]
    if d.get("schema") != SCHEMA:
        fautes.append(f"faute: campagne : schema {d.get('schema')!r}, attendu {SCHEMA}")
    if camp.get("canal") is not None and camp["canal"] not in CANAUX:
        fautes.append(f"faute: campagne : canal {camp['canal']!r} inconnu")
    if camp.get("canal_source") not in ("declare", "deduit"):
        fautes.append("faute: campagne : canal_source doit valoir declare ou deduit")
    vus = set()
    for c in d["candidats"]:
        i = c.get("id") or "?"
        f = lambda t: fautes.append(f"faute: {i} : {t}")  # noqa: E731
        if i in vus:
            f("id en double")
        vus.add(i)
        if c.get("canal") is not None and c["canal"] not in CANAUX:
            f(f"canal {c['canal']!r} inconnu")
        if c.get("verdict") not in VERDICTS:
            f(f"verdict {c.get('verdict')!r} inconnu")
        if c.get("rang") is not None and c.get("verdict") != "retenu":
            f("rang sur un candidat non retenu")
        if c.get("verdict") == "ecarte" and not (c.get("raison") or "").strip():
            f("écarté sans raison")
        m = c["mesures"]
        if set(m) != set(MESURES):
            f("mesures : clés manquantes ou inconnues " + ", ".join(sorted(set(m) ^ set(MESURES))))
        for v in c.get("vetos") or []:
            if v.get("etat") not in ETATS_VETO:
                f(f"veto {v.get('code')} : etat {v.get('etat')!r} inconnu")
        g = c.get("grille")
        if g:
            ech = g.get("echelle")
            attendues = {"meta": (63,), "google": (10,), "double": (63, 10)}.get(c.get("canal"))
            if attendues and ech not in attendues:
                f(f"grille : echelle {ech!r}, attendu {' ou '.join(map(str, attendues))} pour le canal {c['canal']}")
            if not isinstance(g.get("total"), (int, float)) or not isinstance(ech, (int, float)) or g["total"] > ech:
                f("grille : total absent ou supérieur à l'échelle")
            for cr in g.get("criteres") or []:
                sur, note = cr.get("sur"), cr.get("note")
                if isinstance(sur, bool) or not isinstance(sur, int) or sur <= 0:
                    f(f"grille : critère {cr.get('code')} sur invalide")
                elif not isinstance(note, (int, float)) or note > sur:
                    f(f"grille : critère {cr.get('code')} note absente ou supérieure à sur")
        approx = False
        for k in MESURES:
            v = m.get(k)
            if v is None:
                continue
            if k == "rentabilite":
                if v not in RENTABILITES:
                    f(f"rentabilite {v!r} inconnue")
            elif k in TEXTES:
                if not isinstance(v, str):
                    f(f"mesure {k} doit être un texte")
            elif isinstance(v, bool) or not isinstance(v, (int, float)):
                f(f"mesure {k} doit être un nombre")
            if k not in CALCULEES and not isinstance(c["sources"].get(k), dict):
                f(f"mesure {k} sans source")
        for k, s in c["sources"].items():
            if not isinstance(s, dict) or not s.get("outil") or not s.get("date"):
                f(f"source {k} sans outil ou sans date")
            elif s.get("approximatif"):
                approx = True
        if approx and camp.get("canal_source") != "deduit":
            f("source approximative sur une campagne déclarée")
    return fautes


def verifier(dossier: Path) -> list[str]:
    try:
        d = charger(dossier)
    except ValueError as e:
        return str(e).splitlines()
    nom = unicodedata.normalize("NFC", Path(dossier).resolve().name)
    ecart = [] if d["campagne"].get("dossier") == nom else [
        f"faute: campagne : dossier {d['campagne'].get('dossier')} ne correspond pas au dossier {nom}"]
    return ecart + verifier_donnees(d)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("construire")
    c.add_argument("dossier", type=Path)
    c.add_argument("--corriger", action="store_true")
    sub.add_parser("verifier").add_argument("dossier", type=Path)
    a = ap.parse_args(argv)
    lignes = construire(a.dossier, a.corriger) if a.cmd == "construire" else verifier(a.dossier)
    if lignes:
        print("\n".join(lignes))
    return 1 if lignes else 0


if __name__ == "__main__":
    sys.exit(main())
