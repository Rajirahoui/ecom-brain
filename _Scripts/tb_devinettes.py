"""Jeu des devinettes (méthode de Raji, 15/11) : un texte SEO est bon si une IA neutre devine son sujet
quand on cache le mot-clé principal de la page sous toutes ses coupures (et toutes les images).

Chaque texte part dans une NOUVELLE conversation ChatGPT, non connectée (aucune mémoire) :
`_Scripts/chatgpt_devinette.mjs`, sur un Chrome dédié (port 9280, profil ~/.claude/chrome-chatgpt-devinettes).

    python -I _Scripts/tb_devinettes.py prep <dossier> [handle…]     # écrit les textes masqués, un dossier par page
    node _Scripts/chatgpt_devinette.mjs <dossier>/<handle>/*.txt      # une conversation neuve par texte
    python -I _Scripts/tb_devinettes.py juge <dossier>                # verdicts : devine / proche / rate
    python -I _Scripts/tb_devinettes.py prep-fiches <dossier> <slug>…  # fiches produits (mot-clé = collection mère)
Fiches produits : ajoutées le 18/11 sur demande de Raji (d'abord les 30 du carrousel v2). Le 15/11 elles étaient exclues.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tb_collections_seo import Source, lire_source, normaliser  # noqa: E402

MASQUE = "███"
CONSIGNE = ("Voici le texte d'une section d'une page web. Les images ont été retirées et certains mots ont été cachés par ███.\n"
            "Devine de quoi parle ce texte : quel est le produit ou le sujet principal ?\n"
            "Réponds sur la première ligne par ta meilleure supposition, en quelques mots seulement. "
            "Puis, sur une deuxième ligne, dis en une phrase ce qui t'a mis sur la piste.\n\nTexte :\n\"\"\"\n{}\n\"\"\"")
LIENS = r"de|d'|d’|en|à|a|avec|et|hauts?|hautes?"
ACCENTS = {"a": "aàâä", "e": "eéèêë", "i": "iîï", "o": "oôö", "u": "uùûü", "c": "cç"}
VIDES = {"de", "en", "a", "avec", "et", "le", "la", "les", "du", "des", "pour", "cm"}


def _ascii(t: str) -> str:
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()


def mots_cles(handle: str) -> list[str]:
    """« tabouret-de-bar-bois-et-metal » → [tabouret, bar, bois, metal] : la base, « bar », puis les mots propres à la page."""
    return [m for m in handle.split("-") if m not in VIDES]


def racine(mot: str) -> str:
    m = _ascii(mot)
    if len(m) > 3 and m.endswith(("s", "x")):
        m = m[:-1]
    if len(m) > 3 and m.endswith("e"):
        m = m[:-1]
    return m


def _motif(mot: str) -> str:
    if mot == "sans":                      # « sans » n'est une coupure du mot-clé que devant « dossier »
        return r"\bsans(?=\s+(?:" + MASQUE + r"|dossiers?\b))"
    if mot.isdigit():
        return r"\b" + mot + r"\b(?:\s*cm\b)?"
    r = racine(mot)
    lettres = lambda t: "".join(f"[{ACCENTS[c]}]" if c in ACCENTS else re.escape(c) for c in t)
    corps = lettres(r[:-2]) + "(?:al|aux)" if r.endswith("al") else lettres(r)          # métal → métaux
    # accords : verte, blanche, grise, italienne, naturelle, et leurs pluriels
    return r"\b" + corps + r"(?:e|es|s|x|he|hes|se|ses|ne|nes|le|les)?" + r"(?:\b|(?=[àâ]))"


def masquer(texte: str, mots: list[str]) -> str:
    for m in sorted(mots, key=len, reverse=True):
        texte = re.sub(_motif(m), MASQUE, texte, flags=re.I)
    # « ███ hauts de ███ en ███ » ne laisse pas deviner la structure du mot-clé : un seul masque
    texte = re.sub(MASQUE + r"(?:(?:[ \t]+(?:" + LIENS + r"))*[ \t]+" + MASQUE + ")+", MASQUE, texte, flags=re.I)
    return re.sub(MASQUE + r"(?=[^\W\d_])", MASQUE + " ", texte)


def _texte(md: str) -> str:
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    t = re.sub(r"[*_`]", "", t)
    return re.sub(r"^#{1,6}\s*", "", t, flags=re.M)


def _slug(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", _ascii(t)).strip("-")[:30].strip("-")


def blocs_collection(src: Source, h1: str) -> list[tuple[str, str]]:
    """Les textes d'une page collection, dans l'ordre : H1 + intro, chaque bloc H2 (avec ses H3/H4), la FAQ."""
    blocs = [("intro", h1 + "\n" + _texte(src.intro))]
    for morceau in re.split(r"(?m)^(?=## )", src.corps):
        lignes = [l.strip() for l in _texte(morceau).splitlines() if l.strip()]
        if lignes:
            blocs.append((_slug(lignes[0]), "\n".join(lignes)))
    if src.faq:
        blocs.append(("faq", "\n".join([src.faq_titre] + [x for q, r in src.faq for x in (_texte(q), _texte(r))])))
    return [(f"{i:02d}-{nom}", t) for i, (nom, t) in enumerate(blocs, 1)]


FICHES = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/fiches-produits"


def charger_fiche(slug: str) -> dict:
    """La fiche telle que la boutique la range : sans les tags cédés à ses copies (son 1er tag est sa vraie mère)."""
    from tb_copies import toutes_les_fiches
    return next(f for f in toutes_les_fiches() if f["slug"] == slug)


def mots_fiche(f: dict) -> list[str]:
    """Le mot-clé d'une fiche = celui de sa collection mère (1er tag), avec la base de son titre (tabouret ou chaise)."""
    base = "chaise" if _ascii(f["titre"]).startswith("chaise") else "tabouret"
    return [base] + mots_cles(f["tags"][0])[1:]


def _lignes_html(h: str) -> list[str]:
    import html
    t = re.sub(r"(?i)</?(?:p|h[1-6]|li|ul|ol|br)\b[^>]*>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace(" ", " ").replace(" ", " ")
    return [" ".join(l.split()) for l in t.splitlines() if l.strip()]


def blocs_fiche(f: dict) -> list[tuple[str, str]]:
    """Les textes d'une fiche, dans l'ordre de la page : H1 + accroche + puces, intro, chaque section Hn, la FAQ.
    La phrase du produit suivant (navigation) est retirée."""
    from tb_descriptions_seo import rendre
    morceaux = re.split(r"(?i)(?=<h[2-6][\s>])", rendre(f["description_html"], None, None))
    haut = [f["titre"], f.get("accroche", "")] + [p.replace("|", "") for p in f.get("puces", [])]
    blocs = [("haut", "\n".join(x for x in haut if x))]
    if intro := _lignes_html(morceaux[0]):
        blocs.append(("intro", "\n".join(intro)))
    for m in morceaux[1:]:
        if lignes := _lignes_html(m):
            blocs.append((_slug(lignes[0]), "\n".join(lignes)))
    if f.get("faq"):
        blocs.append(("faq", "\n".join(x for qr in f["faq"] for x in qr.split("|", 1))))
    return [(f"{i:02d}-{nom}", t) for i, (nom, t) in enumerate(blocs, 1)]


def prep_fiche(f: dict, dossier: Path) -> None:
    d = dossier / f["slug"]
    d.mkdir(parents=True, exist_ok=True)
    mots = mots_fiche(f)
    for nom, texte in blocs_fiche(f):
        (d / f"{nom}.txt").write_text(CONSIGNE.format(masquer(texte, mots)), encoding="utf-8")
    (d / "mots.json").write_text(json.dumps(mots), encoding="utf-8")


# Vrais synonymes acceptés (même sens) ; les couleurs, la chaise et les hauteurs restent strictes.
SYNONYMES = {"exterieur": ["jardin", "terrasse", "plein air", "outdoor"], "pliant": ["pliabl"], "reglabl": ["ajustabl"],
             "pivotant": ["rotati", "tournant"], "modern": ["contemporain"], "scandinav": ["nordique"], "vintag": ["retro"],
             "metal": ["metalliqu", "acier"], "transparent": ["translucid"],
             "terracotta": ["terre cuite"], "marron": ["brun"], "tissu": ["textile"], "industriel": ["atelier", "loft"],
             "professionnel": ["restaurant", "cafe", "chr", "restauration"], "plastiqu": ["polypropylen", "polycarbonat"],
             "boi": ["chene", "noyer", "hetre", "acacia", "teck", "frene", "pin ", "bouleau"]}


def _trouve(racine_mot: str, texte: str) -> bool:
    return racine_mot in texte or any(s in texte for s in SYNONYMES.get(racine_mot, []))


def verdict(reponse: str, mots: list[str]) -> str:
    """devine : la base (tabouret / chaise) et tous les mots propres à la page ; proche : une partie ; rate : rien."""
    premiere = next((l for l in reponse.splitlines() if l.strip()), "")
    l = normaliser(premiere)
    if mots[0] == "tabouret" and "accoudoir" in mots:      # Raji, 15/11 : « fauteuil de bar » = tabouret de bar avec accoudoirs
        l = l.replace("fauteuil", "tabouret avec accoudoir")
    base, propres = racine(mots[0]), [racine(m) for m in mots[2:]]
    base_ok = base in l and any(k in l for k in ("bar", "haut", "ilot", "comptoir"))   # une chaise de jardin n'est pas une chaise de bar
    propres_ok = all(_trouve(p, l) for p in propres)
    if base_ok and propres_ok:
        return "devine"
    if base_ok or (propres and propres_ok) or (("tabouret" in l or "chais" in l) and propres_ok):
        return "proche"
    return "rate"


def _h1s() -> dict[str, str]:
    import shopify_admin as sa
    q = "{ collections(first:100){ nodes { handle title } } }"
    return {c["handle"]: c["title"] for c in sa.gql(q, {})["collections"]["nodes"]}


def prep(dossier: Path, handles: list[str]) -> None:
    from tb_collections_seo import SOURCES
    h1 = _h1s()
    for p in sorted(SOURCES.glob("*.md")):
        src = lire_source(p)
        if handles and src.handle not in handles:
            continue
        d = dossier / src.handle
        d.mkdir(parents=True, exist_ok=True)
        mots = mots_cles(src.handle)
        for nom, texte in blocs_collection(src, h1.get(src.handle, src.handle.replace("-", " ").capitalize())):
            (d / f"{nom}.txt").write_text(CONSIGNE.format(masquer(texte, mots)), encoding="utf-8")
        (d / "mots.json").write_text(json.dumps(mots), encoding="utf-8")
        print(src.handle, len(list(d.glob("*.txt"))) - len(list(d.glob("*.reponse.txt"))), "textes")


def juge(dossier: Path) -> dict:
    res = {}
    for d in sorted(x for x in dossier.iterdir() if (x / "mots.json").exists()):
        mots = json.loads((d / "mots.json").read_text(encoding="utf-8"))
        for t in sorted(d.glob("*.txt")):
            if t.name.endswith(".reponse.txt"):
                continue
            r = t.with_name(t.stem + ".reponse.txt")
            rep = r.read_text(encoding="utf-8") if r.exists() else ""
            if "rencontré un problème" in rep or "something went wrong" in rep.lower():   # erreur de ChatGPT : à retester
                r.unlink(); rep = ""
            res[f"{d.name}/{t.stem}"] = {"verdict": verdict(rep, mots) if rep else "absent", "reponse": rep.split("\n")[0][:120]}
    (dossier / "resultats.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd, dossier, *reste = sys.argv[1:]
    if cmd == "prep":
        prep(Path(dossier), reste)
    elif cmd == "prep-fiches":
        for slug in reste:
            prep_fiche(charger_fiche(slug), Path(dossier))
            print(slug, len(list((Path(dossier) / slug).glob("[0-9]*.txt"))), "textes")
    elif cmd == "juge":
        from collections import Counter
        r = juge(Path(dossier))
        print(Counter(v["verdict"] for v in r.values()))
        for k, v in r.items():
            if v["verdict"] != "devine":
                print(f"{v['verdict']:7} {k} → {v['reponse']}")
