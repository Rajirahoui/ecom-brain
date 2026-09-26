#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derives WebP des images de bande des deux fiches cactus, et leur televersement.

  python3 bandes_cactus.py --deriver      ecrit les six webp dans assets/sections/
  python3 bandes_cactus.py --televerser   les envoie dans Files, ecrit urls_cactus.json

Une bande de fiche ne pointe PAS la galerie : elle sert son image depuis Files,
et `televerser_images.televerser` refuse tout fichier au-dela de 250 Ko (regle
des images de section). D'ou la derivation en WebP a qualite degressive.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

RACINE = Path(__file__).parent
ASSETS = RACINE.parent / "assets"
SORTIE = ASSETS / "sections"
URLS = RACINE / "urls_cactus.json"
PLAFOND = 250 * 1024

# source dans assets/, nom servi dans Files
A_DERIVER = [
    # La bande des cotes montre le PRODUIT, pas une infographie : decision de Raji
    # du 26/09. Les chiffres vivent dans le tableau de la bande, l'image sert a
    # voir l'objet. L'infographie reste dans la galerie.
    ("chat-g6-cactus/01-packshot-vert.png", "ch-g6-vert-packshot"),
    ("chat-g6-cactus-jute/01-packshot-jute.png", "ch-g6-jute-packshot"),
    ("chat-g6-cactus/03-salon.png", "ch-g6-vert-ou-le-poser"),
    ("chat-g6-cactus/06-cotes.png", "ch-g6-vert-cotes"),
    ("chat-g6-cactus/04-base.png", "ch-g6-vert-base"),
    ("chat-g6-cactus-jute/03-salon.png", "ch-g6-jute-ou-le-poser"),
    ("chat-g6-cactus-jute/06-cotes.png", "ch-g6-jute-cotes"),
    ("chat-g6-cactus-jute/04-base.png", "ch-g6-jute-base"),
]

ALTS = {
    "ch-g6-vert-packshot": "Griffoir cactus a base verte, vue d'ensemble sur fond clair",
    "ch-g6-jute-packshot": "Griffoir cactus a base jute, vue d'ensemble sur fond clair",
    "ch-g6-vert-ou-le-poser": "Griffoir cactus a base verte pose au sol pres d'un canape",
    "ch-g6-vert-cotes": "Cotes du griffoir cactus a base verte, troncs de 83, 58 et 33 cm",
    "ch-g6-vert-base": "Base ronde verte du griffoir cactus, a ras du parquet",
    "ch-g6-jute-ou-le-poser": "Griffoir cactus a base jute pose au sol pres d'un canape",
    "ch-g6-jute-cotes": "Cotes du griffoir cactus a base jute, troncs de 83, 58 et 33 cm",
    "ch-g6-jute-base": "Base ronde jute du griffoir cactus, a ras du parquet",
}


def deriver(src, dst):
    """Carre 1200, WebP, qualite degressive jusqu'a passer sous le plafond."""
    from PIL import Image
    dst = Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(ASSETS / src).convert("RGB").resize((1200, 1200), Image.LANCZOS)
    for q in (82, 78, 72, 66, 60):
        im.save(dst, "WEBP", quality=q, method=6)
        if dst.stat().st_size <= PLAFOND:
            break
    return dst


def deriver_tout():
    for src, nom in A_DERIVER:
        out = deriver(src, SORTIE / f"{nom}.webp")
        print(f"  {nom}.webp  {out.stat().st_size // 1024} Ko")


def televerser_tout():
    from televerser_images import televerser
    urls = {}
    for _src, nom in A_DERIVER:
        chemin = SORTIE / f"{nom}.webp"
        if not chemin.exists():
            sys.exit(f"derive absent : {chemin}. Lancer --deriver d'abord.")
        url, _fid = televerser(chemin, ALTS[nom])
        urls[nom] = url
        print(f"  {nom} -> {url}")
    URLS.write_text(json.dumps(urls, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"urls_cactus.json ecrit : {len(urls)} entrees")


if __name__ == "__main__":
    if "--televerser" in sys.argv:
        televerser_tout()
    elif "--deriver" in sys.argv:
        deriver_tout()
    else:
        raise SystemExit(__doc__)
