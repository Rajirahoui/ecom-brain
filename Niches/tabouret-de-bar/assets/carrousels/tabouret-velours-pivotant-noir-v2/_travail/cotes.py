# Trace les cotes fournisseur (Temu 601100684549472, galerie/05.jpg) sur la base générée.
# Pas de profondeur d'assise (38 cm) ni de hauteur totale : la première ne se trace pas en trois-quarts, la seconde n'est pas donnée par le fournisseur.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1106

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

# 51 cm : largeur accoudoirs compris
horizontale(162, 706, 40, '51 cm')
tirets(706, 54, 706, 290)
# 41 cm : largeur du dossier
horizontale(162, 455, 100, '41 cm')
tirets(162, 54, 162, 200); tirets(455, 114, 455, 150)
# 37 cm : dossier au-dessus de l'assise
tirets(100, 140, 300, 140); tirets(100, 420, 200, 420); verticale(86, 140, 420, '37 cm')
# 53 à 73 cm : hauteur d'assise
tirets(700, 420, 772, 420); verticale(780, 420, SOL, '53 à 73 cm')
# 41 cm : socle
tirets(234, 1060, 234, 1150); tirets(624, 1060, 624, 1150); horizontale(234, 624, 1160, '41 cm')
# sol
tirets(86, SOL, 780, SOL, dash=4, gap=8)
base.save(sys.argv[2])
