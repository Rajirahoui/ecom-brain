#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fabrique le schema coté d'une couleur, par composition et non par generation.

  python3 cotes_couleur.py vert brun jute

Pourquoi pas img2img : `05-cotes.png` n'est pas une photo, c'est une INFOGRAPHIE
de marque (titre « Les cotes. », trois chiffres, filets, note de bas de bloc).
Demande a ChatGPT le 2026-09-12, deux fois, dont une dans un fil neuf avec 900 s
d'attente : aucune reponse, ni image ni texte. Il laisse tomber en silence les
demandes de reproduction d'une maquette portant du texte.

La composition est de toute facon meilleure : les chiffres publies (6,5 cm, M8,
3,5 cm, 7 cm) restent ceux du fabricant, au pixel pres, alors qu'une generation
peut les deriver. Le gate HALAL interdit un chiffre invente ; ici aucun chiffre
ne passe par le modele.

L'encart photo est detecte, pas code en dur : si la maquette est redessinee, le
script suit, ou echoue franchement.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

RACINE = Path(__file__).parent
ASSETS = RACINE.parent / "assets"
SCHEMA_ECRU = ASSETS / "chat-p1-poteau" / "05-cotes.png"
FOND = np.array([253, 251, 248])


def cadre_photo(im):
    """Le carre de l'encart photo, detecte par difference au fond creme uni.

    On se limite a la moitie gauche (le texte cote est a droite) et on ignore le
    titre du haut. Le cadre attendu est carre : on le verifie plutot que de le
    supposer.
    """
    a = np.asarray(im.convert("RGB")).astype(int)
    diff = np.abs(a - FOND).max(axis=2)
    gauche = diff[:, : im.width // 2 + 20] > 1
    xs = np.where(gauche.sum(axis=0) > 40)[0]
    lignes = np.where(gauche.sum(axis=1) > 40)[0]
    bas = lignes[lignes > im.height // 4]
    if not len(xs) or not len(bas):
        raise SystemExit("encart photo introuvable : la maquette a change")
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(bas.min()), int(bas.max())
    l, h = x1 - x0, y1 - y0
    if abs(l - h) > 4:
        raise SystemExit(f"encart non carre ({l}x{h}) : la maquette a change")
    return x0, y0, x1, y1


def construire(cle):
    packshot = ASSETS / f"chat-p1-poteau-{cle}" / "01-packshot.png"
    if not packshot.exists():
        raise SystemExit(f"packshot absent : {packshot}")
    schema = Image.open(SCHEMA_ECRU).convert("RGB")
    box = cadre_photo(schema)
    taille = (box[2] - box[0], box[3] - box[1])
    neuf = Image.open(packshot).convert("RGB").resize(taille, Image.LANCZOS)
    sortie_im = schema.copy()
    sortie_im.paste(neuf, (box[0], box[1]))
    sortie = ASSETS / f"chat-p1-poteau-{cle}" / "05-cotes.png"
    sortie_im.save(sortie)
    # le texte doit etre reste identique : on le prouve hors de l'encart
    a, b = np.asarray(schema).astype(int), np.asarray(sortie_im).astype(int)
    hors = np.ones(a.shape[:2], bool)
    hors[box[1]:box[3], box[0]:box[2]] = False
    ecart = np.abs(a - b).max(axis=2)[hors].max()
    if ecart:
        raise SystemExit(f"le texte a bouge hors de l'encart (ecart {ecart})")
    print(f"  {cle} : {sortie.name} ecrit, encart {taille[0]}x{taille[1]} en {box[:2]}, "
          "texte identique hors encart")
    return sortie


def normaliser(cle):
    """Repasse les rendus en RGB opaque, comme les visuels ecrus.

    Le canvas du navigateur rend du RGBA : Shopify l'accepte, mais le fichier
    pese pres du double pour une image sans transparence. Conversion sur fond
    blanc, qui est deja le fond des packshots.
    """
    dossier = ASSETS / f"chat-p1-poteau-{cle}"
    avant = apres = 0
    for p in sorted(dossier.glob("*.png")):
        im = Image.open(p)
        avant += p.stat().st_size
        if im.mode == "RGBA":
            fond = Image.new("RGB", im.size, (255, 255, 255))
            fond.paste(im, mask=im.split()[3])
            fond.save(p, optimize=True)
        elif im.mode != "RGB":
            im.convert("RGB").save(p, optimize=True)
        apres += p.stat().st_size
    if avant:
        print(f"  {cle} : {avant // 1024} Ko -> {apres // 1024} Ko en RGB")


if __name__ == "__main__":
    cles = sys.argv[1:] or ["vert", "brun", "jute"]
    for c in cles:
        # normaliser AVANT de composer : le schema reprend le packshot converti
        normaliser(c)
        construire(c)
