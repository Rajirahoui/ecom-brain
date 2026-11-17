# Trace les cotes fournisseur (Temu 601099678696130, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 25 cm au-dessus de l'assise, assise 42 cm de large, assise de 61,5 à 83,5 cm du sol,
# hauteur totale 84 à 106 cm, socle 41,5 cm. Pas de profondeur d'assise (35 cm) : elle ne se lit pas de face.
# Coordonnées mesurées sur la base (balayage des lignes non blanches) : haut du dossier y = 199, dessus de l'assise
# (bord avant du coussin) y = 465, assise la plus large x = 304-755 (y = 470), socle x = 331-695, bas du socle y = 1093.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1093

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


# 25 cm : hauteur du dossier au-dessus de l'assise
tirets(180, 199, 400, 199); tirets(180, 465, 296, 465); verticale(196, 199, 465, '25 cm')
# 42 cm : largeur de l'assise, sous l'assise (un trait sur le simili noir ne se verrait pas)
tirets(304, 470, 304, 562); tirets(755, 470, 755, 562); horizontale(304, 755, 552, '42 cm')
# 61,5 à 83,5 cm : hauteur d'assise
tirets(755, 465, 850, 465); verticale(858, 465, SOL, '61,5 à 83,5 cm')
# 84 à 106 cm : hauteur totale
tirets(560, 199, 1060, 199); verticale(1068, 199, SOL, '84 à 106 cm')
# 41,5 cm : socle
tirets(331, 1040, 331, 1150); tirets(695, 1040, 695, 1150); horizontale(331, 695, 1140, '41,5 cm')
# sol
tirets(180, SOL, 1068, SOL, dash=4, gap=8)
base.save(sys.argv[2])
