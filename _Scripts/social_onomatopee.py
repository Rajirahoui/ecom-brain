#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose une onomatopée de BD sur une image sociale.

POURQUOI CE SCRIPT EXISTE — idée de Raji, 2026-09-11. Sur un carrousel qui se
lit déjà sans texte, une phrase est un doublon : elle dit ce que l'image montre.
Une onomatopée, non. « Pfff… » posé près du personnage ajoute le SOUPIR, qui
n'est pas dessinable — c'est le geste des bandes dessinées.

Différence avec `social-texte.py` (vault Obsidian Google), qui pose une phrase
d'accroche centrée dans le tiers supérieur : ici le texte est PETIT, placé
librement près de qui le prononce, et légèrement penché.

USAGE :
  social_onomatopee.py <image> <sortie> "Pfff…" [--x 0.42] [--y 0.40]
                       [--taille 0.075] [--angle -8] [--couleur "#2B2622"]

  --x / --y : position du CENTRE du texte, en fraction de l'image (0 = bord
              gauche/haut, 1 = bord droit/bas).
"""

import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

# Mêmes polices manuscrites que le lettrage d'accroche : une onomatopée dans une
# autre fonte se verrait comme un corps étranger.
POLICES = [
    ("/System/Library/Fonts/Noteworthy.ttc", 1),
    ("/System/Library/Fonts/Supplemental/ChalkboardSE.ttc", 2),
    ("/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf", 0),
    ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 0),
]


def police(taille):
    for chemin, index in POLICES:
        if os.path.exists(chemin):
            try:
                return ImageFont.truetype(chemin, taille, index=index)
            except Exception:
                continue
    return ImageFont.load_default()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("image")
    p.add_argument("sortie")
    p.add_argument("texte")
    p.add_argument("--x", type=float, default=0.42)
    p.add_argument("--y", type=float, default=0.40)
    p.add_argument("--taille", type=float, default=0.075, help="hauteur de police en fraction de l'image")
    p.add_argument("--angle", type=float, default=-8.0)
    p.add_argument("--couleur", default="#2B2622")
    a = p.parse_args()

    img = Image.open(a.image).convert("RGBA")
    L, H = img.size
    f = police(int(H * a.taille))

    # Le texte est dessiné sur son propre calque, tourné, puis collé : une
    # rotation directe sur l'image entière abîmerait le dessin.
    mesure = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    x0, y0, x1, y1 = mesure.textbbox((0, 0), a.texte, font=f)
    marge = int(H * 0.03)
    calque = Image.new("RGBA", (x1 - x0 + 2 * marge, y1 - y0 + 2 * marge), (0, 0, 0, 0))
    d = ImageDraw.Draw(calque)
    # Un léger halo clair détache le texte d'un fond chargé sans faire d'ombre portée.
    for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3), (-2, -2), (2, 2), (-2, 2), (2, -2)):
        d.text((marge - x0 + dx, marge - y0 + dy), a.texte, font=f, fill=(255, 252, 245, 210))
    d.text((marge - x0, marge - y0), a.texte, font=f, fill=a.couleur)
    calque = calque.rotate(a.angle, expand=True, resample=Image.BICUBIC)

    cx, cy = int(L * a.x), int(H * a.y)
    img.alpha_composite(calque, (cx - calque.width // 2, cy - calque.height // 2))
    img.convert("RGB").save(a.sortie)
    print(f"{a.sortie} — « {a.texte} » à {a.x:.2f}/{a.y:.2f}, {int(H * a.taille)}px, {a.angle}°")


if __name__ == "__main__":
    sys.exit(main())
