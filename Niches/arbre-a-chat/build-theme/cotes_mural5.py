#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'infographie des cotes du mural 5 pieces, gravee par code.

  python3 cotes_mural5.py            les deux coloris
  python3 cotes_mural5.py clair      un seul

Le moteur ne grave aucun chiffre : il derive, et une cote inventee est un
mensonge au sens du gate HALAL. Ces neuf valeurs sont celles du visuel de
dimensions du fabricant et de son module de description, relevees le 2026-09-27.

La hauteur totale du montage n'existe pas : les cinq pieces sont independantes,
chacun place les siennes. Elle ne se grave nulle part, et un test le tient.

Mise en page reprise le 27/09 sur remarque de Raji. La premiere version posait
le texte PAR DESSUS le packshot voile : les filets traversaient les etageres, et
neuf lignes indifferenciees se lisaient mal. Desormais deux zones disjointes, la
photo en haut, les cotes en dessous, groupees par nature. `ZONE_PHOTO` et
`ZONE_TEXTE` sont exposees pour qu'un test mesure leur intersection au lieu de
la supposer.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import NICHE, SERIF, ENCRE, PAPIER  # noqa: E402

COTE = 1600
MARGE = 96

# Deux bandes qui ne se touchent pas. Le test le verifie, il ne le croit pas.
ZONE_PHOTO = (0, 0, COTE, 700)                       # gauche, haut, droite, bas
ZONE_TEXTE = (0, 700, COTE, COTE)

GROUPES = [
    ("Les surfaces", [
        ("84 × 30 cm", "la grande plateforme"),
        ("42 × 30 cm", "le perchoir"),
        ("30 × 20 cm", "le plateau du poteau"),
        ("42 × 30 cm", "le tapis à griffer"),
    ]),
    ("Les hauteurs", [
        ("64 cm", "le poteau de sisal"),
        ("45 cm", "la corde d'escalade"),
        ("22 cm", "le montant de l'escalier"),
    ]),
    ("Le poids", [
        ("18 kg", "la charge annoncée"),
        ("8,2 kg", "le poids de l'ensemble"),
    ]),
]
COTES = [c for _titre, lignes in GROUPES for c in lignes]

NOTE = ("Cotes publiées par le fabricant sur son visuel de dimensions, relevé le 2026-09-27. "
        "Il annonce une tolérance de 2 à 3 cm, la mesure étant manuelle. Nous ne les avons pas "
        "mesurées nous-mêmes sur pièce.")
DOSSIERS = {"clair": "chat-m4-mural5-clair", "noir": "chat-m4-mural5-noir"}

FILET = (226, 215, 195)     # #E2D7C3
KICKER = (138, 120, 96)     # #8A7860
BRIQUE = (180, 83, 42)      # #B4532A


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


def _boite_produit(im, tolerance=14):
    """La boite englobante de ce qui n'est pas le fond creme du packshot.

    Recadrer au jugé coupait l'escalier et le tapis : trois pieces sur cinq
    restaient dans le cadre. On mesure donc ou le produit se trouve au lieu de
    le supposer.
    """
    from PIL import ImageChops
    fond = Image.new("RGB", im.size, im.getpixel((6, 6)))
    ecart = ImageChops.difference(im, fond).convert("L").point(
        lambda v: 255 if v > tolerance else 0)
    return ecart.getbbox() or (0, 0, im.width, im.height)


def _photo(coloris):
    """Le packshot du coloris, entier, pose dans la bande du haut sans deformer."""
    src = NICHE / "assets" / DOSSIERS[coloris] / "01-packshot.png"
    if not src.exists():
        raise SystemExit(f"packshot absent : {src}. Generer la slide 01 d'abord.")
    im = Image.open(src).convert("RGB")
    creme = im.getpixel((6, 6))
    x0, y0, x1, y1 = _boite_produit(im)
    marge = round(max(x1 - x0, y1 - y0) * 0.05)
    im = im.crop((max(0, x0 - marge), max(0, y0 - marge),
                  min(im.width, x1 + marge), min(im.height, y1 + marge)))

    cible_l, cible_h = ZONE_PHOTO[2], ZONE_PHOTO[3] - ZONE_PHOTO[1]
    # `contain`, jamais `cover` : les CINQ pieces doivent rester dans le cadre.
    ratio = min(cible_l / im.width, cible_h / im.height)
    im = im.resize((round(im.width * ratio), round(im.height * ratio)), Image.LANCZOS)
    # La teinte de remplissage se prend sur l'image RECADREE, pas sur le packshot
    # d'origine : le fond porte un degrade d'ombre, et un aplat preleve ailleurs
    # laisse une couture verticale visible la ou il rencontre la photo.
    bord = [im.getpixel((0, y)) for y in range(0, im.height, max(1, im.height // 40))]
    creme = tuple(sum(c[i] for c in bord) // len(bord) for i in range(3))
    bande = Image.new("RGB", (cible_l, cible_h), creme)
    bande.paste(im, ((cible_l - im.width) // 2, (cible_h - im.height) // 2))
    return bande


def rendre(coloris):
    im = Image.new("RGB", (COTE, COTE), PAPIER)
    im.paste(_photo(coloris), (ZONE_PHOTO[0], ZONE_PHOTO[1]))
    dr = ImageDraw.Draw(im)

    kicker = ImageFont.truetype(SERIF, 27)
    titre = ImageFont.truetype(SERIF, 58)
    gros = ImageFont.truetype(SERIF, 44)
    petit = ImageFont.truetype(SERIF, 30)
    mini = ImageFont.truetype(SERIF, 23)

    y = ZONE_TEXTE[1] + 52
    dr.text((MARGE, y), "LES COTES DU FABRICANT", font=kicker, fill=KICKER)
    y += 46
    dr.text((MARGE, y), "Neuf mesures, et rien d'autre.", font=titre, fill=ENCRE)
    y += 96

    # Deux colonnes : les surfaces a gauche, les hauteurs et le poids a droite.
    # Neuf lignes en colonne unique feraient une liste maigre sur toute la hauteur.
    colonnes = [[GROUPES[0]], [GROUPES[1], GROUPES[2]]]
    largeur = (COTE - 2 * MARGE - 70) // 2
    for i, groupes in enumerate(colonnes):
        x = MARGE + i * (largeur + 70)
        yc = y
        for titre_groupe, lignes in groupes:
            dr.text((x, yc), titre_groupe.upper(), font=kicker, fill=BRIQUE)
            yc += 40
            dr.line([(x, yc), (x + largeur, yc)], fill=FILET, width=2)
            yc += 20
            for valeur, libelle in lignes:
                dr.text((x, yc), valeur, font=gros, fill=ENCRE)
                l = dr.textlength(libelle, font=petit)
                dr.text((x + largeur - l, yc + 12), libelle, font=petit, fill=KICKER)
                yc += 66
            yc += 34

    for i, ligne in enumerate(_replier(NOTE, 96)):
        dr.text((MARGE, COTE - 120 + i * 34), ligne, font=mini, fill=KICKER)

    sortie = NICHE / "assets" / DOSSIERS[coloris] / "07-cotes.png"
    im.save(sortie)
    print(f"  {coloris} -> {sortie.name}  {len(COTES)} cotes en {len(GROUPES)} groupes")
    return sortie


if __name__ == "__main__":
    voulus = [a for a in sys.argv[1:] if a in DOSSIERS] or list(DOSSIERS)
    for c in voulus:
        rendre(c)
