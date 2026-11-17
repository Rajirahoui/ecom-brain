# Trace les cotes fournisseur (Temu 601099667516774, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 23,5 cm au-dessus de l'assise, assise 42,5 cm de large, assise de 59,5 à 81 cm du sol,
# hauteur totale 82,5 à 104 cm, socle 38,5 cm. Pas de profondeur d'assise (35 cm) : elle ne se lit pas de face.
# Coordonnées mesurées sur la base générée (balayage des lignes non blanches) : haut du dossier y = 165, bas du socle y = 1159,
# dessus de l'assise (bord avant) y = 470, bord avant de l'assise de x = 285 à 810, socle de x = 308 à 737 (ligne la plus large, y = 1088).
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1158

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


# 23,5 cm : hauteur du dossier au-dessus de l'assise
tirets(130, 165, 330, 165); tirets(130, 470, 262, 470); verticale(146, 165, 470, '23,5 cm')
# 42,5 cm : largeur de l'assise, sous le bord avant
horizontale(285, 810, 585, '42,5 cm')
# 59,5 à 81 cm : hauteur d'assise
tirets(815, 470, 900, 470); verticale(905, 470, SOL, '59,5 à 81 cm')
# 82,5 à 104 cm : hauteur totale
tirets(600, 165, 1060, 165); verticale(1068, 165, SOL, '82,5 à 104 cm')
# 38,5 cm : socle
tirets(308, 1075, 308, 1192); tirets(737, 1075, 737, 1192); horizontale(308, 737, 1182, '38,5 cm')
# sol
tirets(130, SOL, 1068, SOL, dash=4, gap=8)
base.save(sys.argv[2])
