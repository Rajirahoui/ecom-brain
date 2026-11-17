# Trace les cotes fournisseur (Temu 605581544943010, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 30 cm au-dessus de l'assise, assise 43 cm de large, assise de 55 à 76 cm du sol,
# hauteur totale 92 à 113 cm, socle 41 cm. Pas de profondeur d'assise (38 cm) : elle ne se lit pas sur cette vue.
# Coordonnées mesurées sur la base (balayage des pixels non blancs) : haut du dossier 161, jonction dossier/assise (245, 511),
# coin avant droit de l'assise (788, 548), face avant de l'assise de (445, 675) à (786, 595), socle de 290 à 675, sol 1155.
# La base est tournée d'environ 25 degrés : la largeur d'assise se trace parallèle à la face avant (oblique).
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1155

def tirets(x1, y1, x2, y2, dash=9, gap=7):
    import math
    L = math.hypot(x2 - x1, y2 - y1); n = 0.0
    while n < L:
        a = n / L; b = min(n + dash, L) / L
        d.line([(x1 + (x2 - x1) * a, y1 + (y2 - y1) * a), (x1 + (x2 - x1) * b, y1 + (y2 - y1) * b)], fill=C, width=LW)
        n += dash + gap

def etiquette(cx, cy, txt):
    w = d.textlength(txt, font=F); h = 34
    d.rectangle([cx - w / 2 - 10, cy - h / 2 - 6, cx + w / 2 + 10, cy + h / 2 + 6], fill=(255, 255, 255))
    d.text((cx - w / 2, cy - h / 2 - 7), txt, font=F, fill=C)

def verticale(x, y1, y2, txt, tick=14):
    d.line([(x, y1), (x, y2)], fill=C, width=LW)
    d.line([(x - tick, y1), (x + tick, y1)], fill=C, width=LW)
    d.line([(x - tick, y2), (x + tick, y2)], fill=C, width=LW)
    etiquette(x, (y1 + y2) / 2, txt)

def horizontale(x1, x2, y, txt, tick=14, fond=True):
    d.line([(x1, y), (x2, y)], fill=C, width=LW)
    d.line([(x1, y - tick), (x1, y + tick)], fill=C, width=LW)
    d.line([(x2, y - tick), (x2, y + tick)], fill=C, width=LW)
    if fond: etiquette((x1 + x2) / 2, y, txt)


def oblique(x1, y1, x2, y2, txt, tick=14):
    d.line([(x1, y1), (x2, y2)], fill=C, width=LW)
    d.line([(x1, y1 - tick), (x1, y1 + tick)], fill=C, width=LW)
    d.line([(x2, y2 - tick), (x2, y2 + tick)], fill=C, width=LW)
    etiquette((x1 + x2) / 2, (y1 + y2) / 2, txt)

# 30 cm : hauteur du dossier au-dessus de l'assise
tirets(126, 161, 420, 161); tirets(126, 511, 245, 511); verticale(140, 161, 511, '30 cm')
# 43 cm : largeur de l'assise, parallèle à la face avant
tirets(445, 675, 445, 728); tirets(786, 595, 786, 648); oblique(445, 712, 786, 632, '43 cm')
# 55 à 76 cm : hauteur d'assise
tirets(788, 548, 880, 548); verticale(888, 548, SOL, '55 à 76 cm')
# 92 à 113 cm : hauteur totale
tirets(520, 161, 1050, 161); verticale(1058, 161, SOL, '92 à 113 cm')
# 41 cm : socle
tirets(290, 1070, 290, 1210); tirets(675, 1070, 675, 1210); horizontale(290, 675, 1196, '41 cm')
# sol
tirets(126, SOL, 1058, SOL, dash=4, gap=8)
base.save(sys.argv[2])
