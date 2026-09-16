#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dessine une bulle de bande dessinée, avec sa queue pointée sur celui qui parle.

POURQUOI CE SCRIPT EXISTE — retour de Raji, 2026-09-11. Une onomatopée posée
librement dans l'image (`social_onomatopee.py`) flotte : on ne sait pas qui la
prononce. Une BULLE avec une queue qui pointe le personnage le dit sans
ambiguïté. C'est d'autant plus nécessaire chez nous que le personnage est
TOUJOURS DE DOS (gate HALAL : aucun visage d'homme visible) — sans la queue,
rien ne relie le son à lui.

USAGE :
  social_bulle.py <image> <sortie> "Pfff…" --vers 0.38,0.70 [--x 0.20] [--y 0.42]
                  [--taille 0.06] [--fond "#FFFCF5"] [--trait "#2B2622"]

  --vers : le point que la queue désigne, en fraction de l'image — la tête ou la
           bouche de celui qui parle.
  --x/--y : centre de la bulle. Par défaut, calculé au-dessus et en retrait du
            point désigné.

🔴 PLACEMENT AUTOMATIQUE (2026-09-11). Sans `--vers`, le script lit le fichier
`<image>.meta.json` posé par Codex à côté de l'image :

    {"tete": [0.375, 0.640], "bulle": [0.175, 0.545]}

`tete` = la tête de celui qui parle, `bulle` = un emplacement libre où la bulle
ne recouvre ni le chat ni le personnage. Codex les connaît, il vient de dessiner
la scène ; les deviner après coup coûtait une correction à la main à chaque fois
(la queue traversait le corps du chat aux deux premiers essais).

🔴 LA BULLE RESTE PRÈS DE LA TÊTE (2026-09-11, 2e correction). Codex, laissé
libre, place la bulle dans la plus grande zone vide — donc loin. Sur la série
« pluie » il l'a mise à 0,38 de la tête : la queue traversait toute l'image en
deux longues barres et cassait le dessin. Le script RAMÈNE désormais la bulle à
`--max-dist` (0,22 par défaut) sur la ligne qui la relie à la tête. Une bulle de
BD est toujours adjacente à qui parle, jamais dans le coin opposé.
"""

import argparse
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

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


def couple(valeur):
    a, b = valeur.split(",")
    return float(a), float(b)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("image")
    p.add_argument("sortie")
    p.add_argument("texte")
    p.add_argument("--vers", type=couple, default=None, help="x,y du personnage qui parle (fractions) ; par défaut lu dans <image>.meta.json")
    p.add_argument("--x", type=float, default=None)
    p.add_argument("--y", type=float, default=None)
    p.add_argument("--taille", type=float, default=0.06)
    p.add_argument("--max-dist", type=float, default=0.22,
                   help="distance maximale entre la bulle et la tête, en fraction de la largeur")
    p.add_argument("--fond", default="#FFFCF5")
    p.add_argument("--trait", default="#2B2622")
    a = p.parse_args()

    # Le fichier d'accompagnement écrit par Codex, s'il existe.
    meta = {}
    chemin_meta = os.path.splitext(a.image)[0] + ".meta.json"
    if os.path.exists(chemin_meta):
        with open(chemin_meta) as fh:
            meta = json.load(fh)

    if a.vers is None:
        if "tete" not in meta:
            sys.exit(f"ni --vers ni « tete » dans {chemin_meta} : impossible de savoir qui parle")
        a.vers = tuple(meta["tete"])
    if a.x is None and a.y is None and "bulle" in meta:
        a.x, a.y = meta["bulle"]

    img = Image.open(a.image).convert("RGB")
    L, H = img.size
    f = police(int(H * a.taille))
    d = ImageDraw.Draw(img)

    vx, vy = int(L * a.vers[0]), int(H * a.vers[1])

    # Sans position imposée, la bulle se place au-dessus et légèrement en retrait
    # du personnage — la place qu'occupe une bulle dans une planche de BD.
    cx = int(L * a.x) if a.x is not None else vx - int(L * 0.13)
    cy = int(H * a.y) if a.y is not None else vy - int(H * 0.26)

    # La bulle est ramenée près de la tête si elle en est trop loin : une longue
    # queue barre le dessin au lieu de le servir.
    dist = math.hypot(cx - vx, cy - vy)
    plafond = a.max_dist * L
    if dist > plafond:
        k = plafond / dist
        cx, cy = int(vx + (cx - vx) * k), int(vy + (cy - vy) * k)
        print(f"  bulle trop loin ({dist / L:.2f}) — ramenée à {a.max_dist:.2f} de la tête")

    x0, y0, x1, y1 = d.textbbox((0, 0), a.texte, font=f)
    tl, th = x1 - x0, y1 - y0
    marge_x, marge_y = int(H * 0.035), int(H * 0.028)
    bl, bh = tl + 2 * marge_x, th + 2 * marge_y
    bulle = [cx - bl // 2, cy - bh // 2, cx + bl // 2, cy + bh // 2]
    trait = max(2, int(H * 0.004))

    # La queue part du bord de la bulle le plus proche du personnage et se
    # rétrécit jusqu'à lui. Deux points de base écartés, un sommet : un triangle.
    ang = math.atan2(vy - cy, vx - cx)
    bord_x = cx + math.cos(ang) * (bl / 2) * 0.75
    bord_y = cy + math.sin(ang) * (bh / 2) * 0.9
    ecart = max(int(H * 0.018), 10)
    perp = ang + math.pi / 2
    base1 = (bord_x + math.cos(perp) * ecart, bord_y + math.sin(perp) * ecart)
    base2 = (bord_x - math.cos(perp) * ecart, bord_y - math.sin(perp) * ecart)
    # La pointe s'arrête un peu avant le personnage : une queue qui le touche
    # se lit comme un trait de dessin, pas comme une bulle.
    pointe = (vx - math.cos(ang) * L * 0.015, vy - math.sin(ang) * H * 0.015)

    d.polygon([base1, base2, pointe], fill=a.fond, outline=a.trait)
    d.line([base1, pointe], fill=a.trait, width=trait)
    d.line([base2, pointe], fill=a.trait, width=trait)
    # La bulle est dessinée APRÈS la queue : elle recouvre la base du triangle,
    # et le raccord devient invisible, comme dans une vraie planche.
    d.rounded_rectangle(bulle, radius=int(bh / 2), fill=a.fond, outline=a.trait, width=trait)
    d.text((cx - tl / 2 - x0, cy - th / 2 - y0), a.texte, font=f, fill=a.trait)

    img.save(a.sortie)
    origine = "meta.json" if meta and (a.vers == tuple(meta.get("tete", ()))) else "arguments"
    print(f"{a.sortie} — bulle « {a.texte} » centrée {cx},{cy}, queue vers {vx},{vy} (positions : {origine})")


if __name__ == "__main__":
    sys.exit(main())
