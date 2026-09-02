#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bascule l'onglet Infos du Massif sur le schema cote genere.

L'image porte desormais sa propre ligne de cote et son etiquette : les
surcouches HTML qui les dessinaient font double emploi et partent.

Usage : python3 patcher_infos.py [--dry-run]
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import MASSIF  # noqa: E402

RACINE = Path(__file__).parent
FICHE = RACINE / "sections" / "ch-fiche.liquid"
URLS = json.loads((RACINE / "images_urls.json").read_text(encoding="utf-8"))

# surcouches devenues redondantes : trait vertical, ses deux points, la pastille
SURCOUCHES = [
    (r'\s*<div style="position: absolute; left: 34px; top: 44px; bottom: 78px; width: 1\.5px; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 31px; top: 41px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 31px; bottom: 75px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 14px; top: 46%;[^>]*>144 à 180 CM</div>', 1),
    (r'\s*<div style="position: absolute; left: 26px; top: 30px; bottom: 62px; width: 1\.5px; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 23px; top: 27px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 23px; bottom: 59px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 8px; top: 47%;[^>]*>144 à 180 CM</div>', 1),
]


def main():
    s = FICHE.read_text(encoding="utf-8")
    fichier, _g, alt = MASSIF["onglet_infos"]
    url = URLS[fichier]

    motif = re.compile(r'src="https://cdn\.shopify\.com/[^"]*chatelier-hero-produit\.jpg[^"]*"'
                       r'\s+alt="Le Massif coté[^"]*"')
    n = len(motif.findall(s))
    if n != 2:
        raise SystemExit(f"ECHEC : image du schema trouvee {n} fois, attendu 2")
    s = motif.sub(f'src="{url}" alt="{alt}" width="1128" height="1400"', s)
    print(f"  2 x  image du schema -> {fichier}")

    for m, attendu in SURCOUCHES:
        k = len(re.findall(m, s))
        if k != attendu:
            raise SystemExit(f"ECHEC : {k} match au lieu de {attendu} pour {m[:60]}")
        s = re.sub(m, "", s)
    print(f"  retire : {len(SURCOUCHES)} surcouches HTML devenues redondantes")

    if "chatelier-hero-produit.jpg" in s:
        raise SystemExit("ECHEC : l'ancienne image du schema survit")
    if s.count("144 à 180 CM") != 0:
        raise SystemExit("ECHEC : une pastille HTML de hauteur survit, elle ferait doublon")
    if s.count(url) != 2:
        raise SystemExit(f"ECHEC : le schema est pose {s.count(url)} fois, attendu 2")

    if "--dry-run" in sys.argv:
        print("\n(dry-run, rien ecrit)")
        return
    FICHE.write_text(s, encoding="utf-8")
    print("\nsections/ch-fiche.liquid ecrit")


if __name__ == "__main__":
    main()
