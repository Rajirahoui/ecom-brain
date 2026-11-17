# Trace les cotes fournisseur (Temu 601101558970824, refs/5-cotes-fournisseur.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 50 cm de large et 25 cm de haut, assise 48 cm de large, assise de 63 à 85 cm du sol, socle 36 cm.
# Pas de profondeur d'assise (40 cm) : elle ne se lit pas de face. Pas de hauteur totale : le fournisseur ne la donne pas.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1092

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


# 50 cm : largeur du dossier
horizontale(240, 718, 140, '50 cm')
tirets(240, 154, 240, 318); tirets(718, 154, 718, 318)
# 25 cm : hauteur du dossier
tirets(150, 186, 410, 186); tirets(150, 395, 250, 395); verticale(166, 186, 395, '25 cm')
# 48 cm : largeur de l'assise
horizontale(276, 736, 530, '48 cm')
# 63 à 85 cm : hauteur d'assise
tirets(736, 460, 812, 460); verticale(820, 460, SOL, '63 à 85 cm')
# 36 cm : socle
tirets(324, 1040, 324, 1150); tirets(686, 1040, 686, 1150); horizontale(324, 686, 1160, '36 cm')
# sol
tirets(150, SOL, 820, SOL, dash=4, gap=8)
base.save(sys.argv[2])
