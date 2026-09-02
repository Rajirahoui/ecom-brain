#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace les images de sections du Massif dans sections/ch-fiche.liquid.

La cle de remplacement est le couple (nom de fichier, texte alternatif) : c'est
lui qui distingue un panneau d'onglet d'une slide de galerie, les deux servant
parfois le meme fichier. Chaque couple apparait exactement deux fois, desktop
et mobile.

Intouchables : la galerie (carton alt="La livraison") et l'onglet Infos
(hero-produit alt="Le Massif cote : ..."), hors perimetre.

Usage : python3 patcher_massif.py [--dry-run]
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

# (fragment du nom de fichier actuel, alt actuel) -> cle MASSIF
CIBLES = [
    ("chatelier-salon.jpg",            "Chat installé sur le perchoir du Massif",      "maison_salon"),
    ("chatelier-detail-bouclette.jpg", "Chat endormi sur la bouclette",                "maison_bouclette"),
    ("chatelier-detail-sisal.jpg",     "Griffes sur le poteau sisal",                  "maison_sisal"),
    ("chatelier-detail-sisal.jpg",     "Griffes sur le poteau sisal du Massif",        "onglet_matieres"),
    ("chatelier-massif-12-carton.png", "Le carton du Massif à la livraison",           "onglet_livraison"),
    ("chatelier-hero-produit.jpg",     "La niche du Massif",                           "maison_niche"),
]

# ce qui doit survivre intact, avec son compte
INTOUCHABLES = [
    ("chatelier-massif-12-carton.png", 2),   # les deux slides de galerie
    ("chatelier-hero-produit.jpg", 2),       # l'onglet Infos, desktop et mobile
]


def main():
    sec = FICHE.read_text(encoding="utf-8")
    for ancien, alt_actuel, cle in CIBLES:
        fichier, _gab, alt = MASSIF[cle]
        url = URLS[fichier]
        motif = re.compile(
            r'src="https://cdn\.shopify\.com/[^"]*' + re.escape(ancien) + r'[^"]*"'
            r'\s+alt="' + re.escape(alt_actuel) + r'"')
        n = len(motif.findall(sec))
        if n != 2:
            raise SystemExit(f"ECHEC : ({ancien}, {alt_actuel}) trouve {n} fois, attendu 2")
        sec = motif.sub(f'src="{url}" alt="{alt}" width="1400" height="1176"', sec)
        print(f"  2 x  {alt_actuel[:42]:44} -> {fichier}")

    for nom, attendu in INTOUCHABLES:
        n = sec.count(nom)
        if n != attendu:
            raise SystemExit(f"ECHEC : {nom} reste {n} fois, attendu {attendu}")
        print(f"  intact  {nom} ({n})")

    for cle in ("maison_salon", "maison_bouclette", "maison_sisal",
                "maison_niche", "onglet_matieres", "onglet_livraison"):
        f = MASSIF[cle][0]
        n = sec.count(URLS[f])
        if n != 2:
            raise SystemExit(f"ECHEC : {f} pose {n} fois, attendu 2")

    if "--dry-run" in sys.argv:
        print("\n(dry-run, rien ecrit)")
        return
    FICHE.write_text(sec, encoding="utf-8")
    print("\nsections/ch-fiche.liquid ecrit")


if __name__ == "__main__":
    main()
