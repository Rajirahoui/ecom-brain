# Trace les cotes fournisseur (Temu 601099664204268, galerie/04.jpg) sur la base générée.
# Pas de profondeur d'assise (38 cm) : en trois-quarts elle ne se trace pas sans ambiguïté.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1112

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

# 47 cm : largeur hors tout
horizontale(166, 530, 92, '47 cm')
tirets(166, 106, 166, 215); tirets(530, 106, 530, 258)
# 26,5 cm : dossier au-dessus de l'assise
tirets(100, 150, 300, 150); tirets(100, 425, 200, 425); verticale(86, 150, 425, '26,5 cm')
# 61 à 82 cm : hauteur d'assise
tirets(698, 425, 772, 425); verticale(780, 425, SOL, '61 à 82 cm')
# 83 à 104 cm : hauteur totale
tirets(480, 148, 942, 148); verticale(950, 148, SOL, '83 à 104 cm')
# 39 cm : socle
tirets(240, 1075, 240, 1150); tirets(634, 1075, 634, 1150); horizontale(240, 634, 1160, '39 cm')
# sol
tirets(86, SOL, 950, SOL, dash=4, gap=8)
base.save(sys.argv[2])
