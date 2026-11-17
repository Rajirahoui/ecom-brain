# Trace les cotes fournisseur (Temu 601099625246036, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py ; seules les valeurs et les coordonnées changent.
# Valeurs du fournisseur : largeur 49 cm, dossier 26,5 cm au-dessus de l'assise, assise de 63 à 83 cm du sol,
# hauteur totale 86 à 106 cm, socle 38,5 cm. Pas de profondeur d'assise (34,5 cm), d'épaisseur (4,5 cm) ni de repose-pieds (29 cm) :
# elles ne se lisent pas sur une vue presque de face.
# Coordonnées mesurées sur la base (balayage des lignes non blanches) : haut du dossier 164, jonction dossier-assise 440,
# dessus de l'avant de l'assise 525, coque la plus large 306-827 (y 470), socle 370-747, bas du socle (sol) 1150.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1150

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


# 49 cm : largeur de la coque, au-dessus du tabouret comme sur la photo du fournisseur
tirets(306, 115, 306, 440); tirets(827, 115, 827, 455); horizontale(306, 827, 105, '49 cm')
# 26,5 cm : hauteur du dossier au-dessus de l'assise
tirets(186, 164, 525, 164); tirets(186, 440, 300, 440); verticale(200, 164, 440, '26,5 cm')
# 63 à 83 cm : hauteur d'assise
tirets(828, 525, 905, 525); verticale(912, 525, SOL, '63 à 83 cm')
# 86 à 106 cm : hauteur totale
tirets(625, 164, 1070, 164); verticale(1078, 164, SOL, '86 à 106 cm')
# 38,5 cm : socle
tirets(370, 1090, 370, 1215); tirets(747, 1090, 747, 1215); horizontale(370, 747, 1205, '38,5 cm')
# sol
tirets(186, SOL, 1078, SOL, dash=4, gap=8)
base.save(sys.argv[2])
