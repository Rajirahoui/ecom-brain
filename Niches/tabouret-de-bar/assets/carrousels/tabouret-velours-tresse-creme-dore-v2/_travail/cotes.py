# Trace les cotes fournisseur (Temu 601103039285958, galerie/04.jpg) sur la base générée.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1128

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

# 51 cm : largeur au dossier
horizontale(148, 662, 92, '51 cm')
tirets(148, 106, 148, 170); tirets(662, 106, 662, 150)
# 40 cm : assise
horizontale(252, 676, 418, '40 cm', tick=10, fond=False)
w = d.textlength('40 cm', font=F); d.text((464 - w / 2, 368), '40 cm', font=F, fill=C)
# 55 à 77 cm : hauteur d'assise
tirets(690, 418, 772, 418); verticale(780, 418, SOL, '55 à 77 cm')
# 98 cm max : hauteur totale au plus haut
tirets(662, 148, 942, 148); verticale(950, 148, SOL, '98 cm max')
# 40,5 cm : repose-pieds
tirets(222, 722, 428, 722); verticale(214, 722, SOL, '40,5 cm')
# sol
tirets(214, SOL, 950, SOL, dash=4, gap=8)
base.save(sys.argv[2])
