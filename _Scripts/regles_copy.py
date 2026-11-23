#!/usr/bin/env python3
"""Règles de copy uniques du vault : un texte entre, des noms de fautes sortent.

  python3 _Scripts/regles_copy.py <fichier.txt> [--charte <Charte éditoriale.md>]
Code 1 si faute.
"""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

REGLES = (
    ("cadratin", r"—"),
    ("avis ou note chiffrée", r"\d[.,]\d\s*/\s*5|\b\d+\s*avis\b|\b\d+\s*étoiles?\b|\bnote de \d"),
    ("fausse rareté", r"\bplus que \d+\b|\bil (n['’]en )?reste (que )?\d+\b|\bdernières? pièces?\b|\bstock limité\b"),
    ("fausse urgence", r"\b\d{1,2}:\d{2}:\d{2}\b|\b(dans|plus que|encore)\s+\d{1,2}:\d{2}\b|\bse termine dans\b|\bdernières? heures?\b|\bfin (de l['’]offre )?dans\b"),
    ("texte provisoire", r"lorem ipsum|\bTODO\b|\bXXX\b|\[à compléter\]|(?-i:\[[A-ZÀ-Ü][A-ZÀ-Ü _]*\])"),
    ("formule bannie", r"ce que nous ne savons pas encore|ce qu['’]il a\b"),
    ("emoji", "[\U0001F300-\U0001FAFF\u2600-\u27BF]"),
    ("asterisque", r"\*\s*$|\(\*\)|\w\*"),
    ("demi-cadratin", r"\s–\s"),
    ("avis clients", r"\bavis clients?\b|aggregateRating|\bnote moyenne\b"),
    ("aveu d'ignorance", r"mesurez avant de commander|pas encore v[ée]rifi|d[èe]s qu['’]on mesure|nous ne l['’]annoncerons pas|nous pr[ée]f[ée]rons ne pas vendre"),
    ("cta système", r"\bcliquez ici\b|\ben savoir plus\b"),
    ("superlatif sans source", r"\ble meilleur\b|\bnuméro 1\b|\bn°\s*1\b|\bleader\b"),
)

_UNITE = re.compile(r"\d+(?:[.,]\d+)?\s?(?:cm|mm|kg|g|L|W|%|€|j|h)(?!\w)")  # (?!\w) et non \b : « € » et « % » sont non-mots


def _sans_accent(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).casefold()


def fautes(texte: str, mots_bannis=()) -> list[str]:
    trouvees = [nom for nom, motif in REGLES if re.search(motif, texte, re.I)]
    plat = _sans_accent(texte)
    if any(re.search(r"(?<!\w)" + re.escape(_sans_accent(m)) + r"(?!\w)", plat) for m in mots_bannis if m.strip()):
        trouvees.append("mot banni")
    return trouvees


def est_code(texte: str) -> bool:
    return any(j in texte for j in ("<style", "<script", "{%", "{{", "/*"))


def mots_bannis_de(charte: str) -> list[str]:
    """Lignes `- mot` de la section `## Mots bannis` (casse et accents ignorés), jusqu'au `##` suivant."""
    mots, dedans = [], False
    for ligne in charte.splitlines():
        if ligne.startswith("##"):
            dedans = _sans_accent(ligne.lstrip("#").strip()) == "mots bannis"
        elif dedans and (m := re.match(r"\s*[-*]\s+(.+?)\s*$", ligne)):
            mots.append(m.group(1))
    return mots


def nombres_avec_unite(texte: str) -> list[str]:
    return [m.group(0) for m in _UNITE.finditer(texte)]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("fichier")
    ap.add_argument("--charte")
    a = ap.parse_args()
    mots = mots_bannis_de(Path(a.charte).read_text(encoding="utf-8")) if a.charte else []
    f = fautes(Path(a.fichier).read_text(encoding="utf-8"), mots)
    print("\n".join(f) if f else "ok")
    sys.exit(1 if f else 0)
