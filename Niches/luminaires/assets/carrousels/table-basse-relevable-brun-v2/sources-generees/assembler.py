#!/usr/bin/env python3
"""Assemble deux visuels du carrousel table basse, sans aucun texte.

grille  : 4 photos en 2 x 2 (fermée, grand plateau levé, deux plateaux levés, dépliée).
repas   : la table dressée en haut, la bande fermée / levée / dépliée en dessous.

Usage :
    python3 assembler.py grille <sortie.png> <a> <b> <c> <d>
    python3 assembler.py repas  <sortie.png> <dressee> <fermee> <levee> <depliee>
"""
import sys
from PIL import Image

COTE = 1254          # même taille que les autres images du carrousel
JOINT = 12           # filet blanc entre les photos
FOND = (255, 255, 255)


def carre_centre(img, cote, centre_y=0.56):
    """Recadre en carré autour de la table (un peu sous le milieu), puis redimensionne."""
    w, h = img.size
    c = min(w, h)
    x0 = (w - c) // 2
    y0 = int(min(max(h * centre_y - c / 2, 0), h - c))
    return img.crop((x0, y0, x0 + c, y0 + c)).resize((cote, cote), Image.LANCZOS)


def grille(sortie, chemins):
    case = (COTE - JOINT) // 2
    out = Image.new("RGB", (COTE, COTE), FOND)
    for i, p in enumerate(chemins):
        im = carre_centre(Image.open(p).convert("RGB"), case)
        out.paste(im, ((i % 2) * (case + JOINT), (i // 2) * (case + JOINT)))
    out.save(sortie)


def repas(sortie, dressee, fermee, levee, depliee):
    # Bande du bas : trois vignettes carrées de la même largeur, séparées par le filet.
    case = (COTE - 2 * JOINT) // 3
    haut_h = COTE - case - JOINT
    out = Image.new("RGB", (COTE, COTE), FOND)
    d = Image.open(dressee).convert("RGB")
    w, h = d.size
    # La photo dressée garde toute sa largeur, recadrée en hauteur autour de la table.
    echelle = COTE / w
    d = d.resize((COTE, int(h * echelle)), Image.LANCZOS)
    y0 = int(min(max(d.size[1] * 0.58 - haut_h / 2, 0), d.size[1] - haut_h))
    out.paste(d.crop((0, y0, COTE, y0 + haut_h)), (0, 0))
    for i, p in enumerate((fermee, levee, depliee)):
        im = carre_centre(Image.open(p).convert("RGB"), case, centre_y=0.6)
        out.paste(im, (i * (case + JOINT), haut_h + JOINT))
    out.save(sortie)


if __name__ == "__main__":
    mode, sortie, *chemins = sys.argv[1:]
    if mode == "grille" and len(chemins) == 4:
        grille(sortie, chemins)
    elif mode == "repas" and len(chemins) == 4:
        repas(sortie, *chemins)
    else:
        sys.exit(__doc__)
    print("ok", sortie)
