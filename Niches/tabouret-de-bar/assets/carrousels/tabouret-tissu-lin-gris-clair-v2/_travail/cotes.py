# Trace les cotes fournisseur (Temu 601099657140716, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 32 cm au-dessus de l'assise, assise 44 cm de large, assise de 62 à 84 cm du sol,
# hauteur totale 93 à 114 cm, socle 39 cm. Pas de profondeur d'assise (37 cm) : elle ne se lit pas de face.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1120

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


# 32 cm : hauteur du dossier au-dessus de l'assise
tirets(180, 168, 320, 168); tirets(180, 465, 292, 465); verticale(196, 168, 465, '32 cm')
# 44 cm : largeur de l'assise, sur la face avant
horizontale(322, 748, 566, '44 cm')
# 62 à 84 cm : hauteur d'assise
tirets(748, 540, 840, 540); verticale(848, 540, SOL, '62 à 84 cm')
# 93 à 114 cm : hauteur totale
tirets(640, 168, 1010, 168); verticale(1018, 168, SOL, '93 à 114 cm')
# 39 cm : socle
tirets(329, 1070, 329, 1180); tirets(689, 1070, 689, 1180); horizontale(329, 689, 1170, '39 cm')
# sol
tirets(180, SOL, 1018, SOL, dash=4, gap=8)
base.save(sys.argv[2])
