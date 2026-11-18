# Trace les cotes fournisseur (Temu 601099666161500, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée
# _travail/03-cotes-base.png. Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py.
# Valeurs du fournisseur : assise de 41,5 cm de large, hauteur d'assise de 60 à 81 cm (du dessus de l'assise au sol), socle de 41 cm.
# Pas de « Ø ». Pas de profondeur d'assise (31,5 cm sur la planche du fournisseur) : vue presque de face, elle ne se lit pas.
# Pas de hauteur totale : sans dossier, c'est la hauteur d'assise.
# Coordonnées mesurées sur la base par balayage des lignes et des colonnes non blanches (seuil 200) :
# assise x 363-843 (la plus large vers y 262-292), dessus de l'assise côté droit y 242-248 (colonne x 838),
# socle x 380-838 (le plus large vers y 1036), bas du socle y 1144.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2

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



SOL = 1144
# 41,5 cm : largeur de l'assise, tracée au-dessus de l'assise
tirets(363, 255, 363, 112); tirets(843, 255, 843, 112); horizontale(363, 843, 112, '41,5 cm')
# 60 à 81 cm : hauteur d'assise, du dessus de l'assise (côté droit) au sol
tirets(852, 246, 990, 246); verticale(975, 246, SOL, '60 à 81 cm')
# 41 cm : socle
tirets(380, 1040, 380, 1200); tirets(838, 1046, 838, 1200); horizontale(380, 838, 1192, '41 cm')
# sol
tirets(330, SOL, 990, SOL, dash=4, gap=8)
base.save(sys.argv[2])
