#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derive et televerse les images de bande des deux fiches du mural 5 pieces.

  python3 bandes_mural5.py --deriver      les six webp, en local
  python3 bandes_mural5.py --televerser   les six dans Files, ecrit urls_mural5.json

Une bande porte son image servie depuis Files, jamais depuis la galerie, et
`televerser_images.televerser` refuse tout fichier au-dela de 250 Ko : la
derivation baisse la qualite jusqu'a passer sous le plafond.

Trois bandes portent une image, sur deux fiches, donc six fichiers. La bande de
matieres du noir prend la macro du sisal, pas celle de la fixation : c'est la ou
le sisal teinte noir se voit, et c'est le seul ecart de matiere entre les deux
coloris.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

RACINE = Path(__file__).parent
ASSETS = RACINE.parent / "assets"
SORTIE = ASSETS / "sections"
URLS = RACINE / "urls_mural5.json"

A_DERIVER = [
    ("chat-m4-mural5-clair/02-mur-habite.png", "ch-m4-clair-ou-le-poser"),
    ("chat-m4-mural5-clair/07-cotes.png", "ch-m4-clair-cotes"),
    ("chat-m4-mural5-clair/04-fixation.png", "ch-m4-clair-fixation"),
    ("chat-m4-mural5-noir/02-mur-habite.png", "ch-m4-noir-ou-le-poser"),
    ("chat-m4-mural5-noir/07-cotes.png", "ch-m4-noir-cotes"),
    ("chat-m4-mural5-noir/05-sisal.png", "ch-m4-noir-matieres"),
]

ALTS = {
    "ch-m4-clair-ou-le-poser":
        "Ensemble mural en bois clair fixe au-dessus d'un canape, un chat couche sur la grande plateforme",
    "ch-m4-clair-cotes":
        "Cotes de l'ensemble mural en bois clair, plateforme de 84 cm et poteau de 64 cm",
    "ch-m4-clair-fixation":
        "Equerres metalliques noires vissees sous une plateforme en bois clair, sol degage dessous",
    "ch-m4-noir-ou-le-poser":
        "Ensemble mural noir fixe sur un grand mur clair, un chat couche sur la grande plateforme",
    "ch-m4-noir-cotes":
        "Cotes de l'ensemble mural noir, plateforme de 84 cm et poteau de 64 cm",
    "ch-m4-noir-matieres":
        "Poteau gaine de sisal teinte noir et tapis a griffer en sisal ecru borde de noir",
}


def deriver(src, dst):
    """Carre 1200, WebP, qualite degressive jusqu'a passer sous 250 Ko."""
    from PIL import Image
    im = Image.open(ASSETS / src).convert("RGB").resize((1200, 1200), Image.LANCZOS)
    dst = Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    for q in (82, 78, 72, 66, 60):
        im.save(dst, "WEBP", quality=q, method=6)
        if dst.stat().st_size <= 250 * 1024:
            break
    return dst


def televerser_tout():
    # Signature relevee le 27/09 : televerser(chemin, alt, gabarit=None) rend le
    # couple (url, file_id), et refuse d'elle-meme au-dela de 250 Ko.
    from televerser_images import televerser
    table = {}
    for src, nom in A_DERIVER:
        f = deriver(src, SORTIE / f"{nom}.webp")
        url, _fid = televerser(f, ALTS[nom])
        table[nom] = url
        print(f"  {nom}  {f.stat().st_size // 1024} Ko  {url}")
    URLS.write_text(json.dumps(table, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  {len(table)} URL dans {URLS.name}")


if __name__ == "__main__":
    if "--televerser" in sys.argv:
        televerser_tout()
    elif "--deriver" in sys.argv:
        for src, nom in A_DERIVER:
            f = deriver(src, SORTIE / f"{nom}.webp")
            print(f"  {nom}  {f.stat().st_size // 1024} Ko")
    else:
        print(__doc__)
