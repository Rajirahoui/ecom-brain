#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'infographie des cotes du mural 5 pieces, gravee par code.

  python3 cotes_mural5.py            les deux coloris
  python3 cotes_mural5.py clair      un seul

Le moteur ne grave aucun chiffre : il derive, et une cote inventee est un
mensonge au sens du gate HALAL. Ces huit valeurs sont celles du visuel de
dimensions du fabricant et de son module de description, relevees le 2026-09-27.

La hauteur totale du montage n'existe pas : les cinq pieces sont independantes,
chacun place les siennes. Elle ne se grave nulle part, et un test le tient.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import NICHE, SERIF, ENCRE, PAPIER  # noqa: E402

COTES = [
    ("84 × 30 cm", "la grande plateforme"),
    ("42 × 30 cm", "le perchoir"),
    ("30 × 20 cm", "le plateau du poteau"),
    ("64 cm", "le poteau de sisal"),
    ("45 cm", "la corde d'escalade"),
    ("22 cm", "le montant de l'escalier"),
    ("18 kg", "la charge annoncée"),
    ("8,2 kg", "le poids de l'ensemble"),
]
NOTE = ("Cotes publiées par le fabricant sur son visuel de dimensions, relevé le 2026-09-27. "
        "Il annonce une tolérance de 2 à 3 cm, la mesure étant manuelle. Nous ne les avons pas "
        "mesurées nous-mêmes sur pièce.")
DOSSIERS = {"clair": "chat-m4-mural5-clair", "noir": "chat-m4-mural5-noir"}
FILET = (226, 215, 195)     # #E2D7C3

# Le voile est regle PAR COLORIS. Voiles pareil, le noir ressort aussi pale que
# le clair et sa planche donne a croire au bois clair sur la fiche noire : c'est
# exactement le defaut que le reste du plan traque. Le noir garde donc plus de
# matiere, ce qui reste lisible puisque le texte tient dans la moitie gauche.
VOILE = {"clair": 0.80, "noir": 0.58}


def _replier(texte, largeur):
    lignes, courante = [], ""
    for mot in texte.split():
        if len(courante) + len(mot) + 1 > largeur:
            lignes.append(courante)
            courante = mot
        else:
            courante = (courante + " " + mot).strip()
    if courante:
        lignes.append(courante)
    return lignes


def rendre(coloris):
    d = NICHE / "assets" / DOSSIERS[coloris]
    fond = d / "01-packshot.png"
    if not fond.exists():
        raise SystemExit(f"packshot absent : {fond}. Generer la slide 01 d'abord.")
    # Le packshot du bon coloris sert de fond, tres voile : la page reste lisible
    # et l'acheteur voit quand meme quel objet est cote.
    im = Image.open(fond).convert("RGB").resize((1600, 1600), Image.LANCZOS)
    im = Image.blend(im, Image.new("RGB", (1600, 1600), PAPIER), VOILE[coloris])
    dr = ImageDraw.Draw(im)
    titre = ImageFont.truetype(SERIF, 66)
    gros = ImageFont.truetype(SERIF, 52)
    petit = ImageFont.truetype(SERIF, 34)
    mini = ImageFont.truetype(SERIF, 25)

    dr.text((110, 118), "Les cotes du fabricant", font=titre, fill=ENCRE)
    dr.line([(110, 232), (1490, 232)], fill=FILET, width=3)

    y = 290
    for valeur, libelle in COTES:
        dr.text((110, y), valeur, font=gros, fill=ENCRE)
        dr.text((640, y + 14), libelle, font=petit, fill=ENCRE)
        y += 92
        dr.line([(110, y - 14), (1490, y - 14)], fill=FILET, width=2)

    for i, ligne in enumerate(_replier(NOTE, 74)):
        dr.text((110, 1392 + i * 40), ligne, font=mini, fill=ENCRE)

    sortie = d / "07-cotes.png"
    im.save(sortie)
    print(f"  {coloris} -> {sortie.name}  {len(COTES)} cotes")
    return sortie


if __name__ == "__main__":
    voulus = [a for a in sys.argv[1:] if a in DOSSIERS] or list(DOSSIERS)
    for c in voulus:
        rendre(c)
