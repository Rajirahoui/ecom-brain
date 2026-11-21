# Trace les cotes du fournisseur (Temu 609503017822342) sur la base générée 03-cotes-base.png. PC, 21-11.
# Copie du cotes.py du lin gris (PC, 21-11). Seule valeur tracée : la hauteur totale de 96,5 cm (titre de la fiche :
# « 46.2*59.8*96.5 cm »). Non tracées : 46,2 et 59,8 cm (la fiche ne dit pas laquelle est la largeur et laquelle la profondeur)
# et la hauteur d'assise (environ 60 cm, estimée sur photo, pas une donnée du fournisseur). Jamais de « Ø ».
#
# Usage : python -I cotes.py _travail/03-cotes-base.png 03-cotes.png
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

HAUT = 172          # y du haut du dossier (coin haut droit, x 509-526)
X_DOSSIER_D = 552   # x du bord droit du dossier en haut (départ des tirets)
SOL = 1118          # y du bas de l'embout du pied avant gauche (x 378-390), le plus bas
X_PIED = 392        # x de cet embout (départ des tirets du sol)
X_TOTAL = 1000      # x de la verticale, dans la bande blanche de droite

base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
# Avenir Next (police du Mac) n'existe pas sur le PC : DM Sans Medium, la police du guide des hauteurs (../../_polices/).
F = ImageFont.truetype(str(Path(__file__).resolve().parents[2] / '_polices/DMSans.ttf'), 34); F.set_variation_by_name('Medium')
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


# 96,5 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_TOTAL + 8, HAUT); verticale(X_TOTAL, HAUT, SOL, '96,5 cm')
tirets(X_PIED, SOL, X_TOTAL + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
