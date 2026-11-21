"""Trace les cotes d'un carrousel v2 sur la base générée 03-cotes-base.png (même style que les cotes.py du lot). PC, 21-11.

Usage :
  python -I -X utf8 cotes_v2.py mesure <03-cotes-base.png>
      haut de l'objet, bas, gauche, droite (pixels non blancs) pour repérer les coordonnées.
  python -I -X utf8 cotes_v2.py trace <03-cotes-base.png> <03-cotes.png> SOL X_SOL V... [H...]
      SOL   = y du sol (bas du pied ou du socle le plus en avant) ; X_SOL = x d'où partent les tirets du sol.
      V     = "v:<texte>:<y haut>:<x départ des tirets>:<x de la verticale>", ex. "v:119 cm:120:640:1050"
      H     = "h:<texte>:<x gauche>:<x droite>:<y>", ex. "h:50 cm:330:700:470"
Valeurs du fournisseur seulement, jamais de « Ø ».
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

POLICE = Path(__file__).resolve().parent.parent / "_polices/DMSans.ttf"
C = (34, 34, 34)
LW = 2


def mesure(f: str) -> None:
    im = Image.open(f).convert("L"); W, H = im.size; p = im.load()
    rows = [y for y in range(H) if any(p[x, y] < 225 for x in range(0, W, 2))]
    cols = [x for x in range(W) if any(p[x, y] < 225 for y in range(0, H, 2))]
    print("taille", W, H, "| haut", rows[0], "bas", rows[-1], "| gauche", cols[0], "droite", cols[-1])
    for y in (rows[0], rows[0] + 3):
        xs = [x for x in range(W) if p[x, y] < 225]; print(f"  y={y} x {xs[0]}-{xs[-1]}")
    yb = rows[-1] - 2; xs = [x for x in range(W) if p[x, yb] < 200]
    print(f"  pieds à y={yb} : x {xs[:2]} … {xs[-2:]}")


def trace(base: str, sortie: str, sol: int, x_sol: int, specs: list[str]) -> None:
    im = Image.open(base).convert("RGB"); d = ImageDraw.Draw(im)
    F = ImageFont.truetype(str(POLICE), 34)
    try:
        F.set_variation_by_name("Medium")
    except Exception:
        pass

    def tirets(x1, y1, x2, y2, dash=9, gap=7):
        L = math.hypot(x2 - x1, y2 - y1); n = 0.0
        while n < L:
            a = n / L; b = min(n + dash, L) / L
            d.line([(x1 + (x2 - x1) * a, y1 + (y2 - y1) * a), (x1 + (x2 - x1) * b, y1 + (y2 - y1) * b)], fill=C, width=LW)
            n += dash + gap

    def etiquette(cx, cy, txt):
        w = d.textlength(txt, font=F); h = 34
        d.rectangle([cx - w / 2 - 10, cy - h / 2 - 6, cx + w / 2 + 10, cy + h / 2 + 6], fill=(255, 255, 255))
        d.text((cx - w / 2, cy - h / 2 - 7), txt, font=F, fill=C)

    x_max = x_sol
    for s in specs:
        k, txt, *v = s.split(":")
        v = [int(a) for a in v]
        if k == "v":
            y_haut, x_dep, x = v
            tirets(x_dep, y_haut, x + 8, y_haut)
            d.line([(x, y_haut), (x, sol)], fill=C, width=LW)
            d.line([(x - 14, y_haut), (x + 14, y_haut)], fill=C, width=LW)
            d.line([(x - 14, sol), (x + 14, sol)], fill=C, width=LW)
            etiquette(x, (y_haut + sol) / 2, txt); x_max = max(x_max, x)
        else:
            x1, x2, y = v
            d.line([(x1, y), (x2, y)], fill=C, width=LW)
            d.line([(x1, y - 14), (x1, y + 14)], fill=C, width=LW)
            d.line([(x2, y - 14), (x2, y + 14)], fill=C, width=LW)
            etiquette((x1 + x2) / 2, y, txt)
    tirets(x_sol, sol, x_max + 8, sol, dash=4, gap=8)
    im.save(sortie)


if __name__ == "__main__":
    if sys.argv[1] == "mesure":
        mesure(sys.argv[2])
    else:
        trace(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6:])
