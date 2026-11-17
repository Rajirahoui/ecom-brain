# Trace les cotes fournisseur (Temu 601099657628589, refs/5-cotes-fournisseur.jpg = galerie/15.jpg, version velours à accoudoirs)
# sur la base générée 03-cotes-base.png. Valeurs du fournisseur : assise 42 cm de large, assise de 63 à 84 cm du sol,
# hauteur totale 95 à 116 cm, socle 41 cm. Pas de profondeur d'assise (37 cm) : illisible de face. Pas de hauteur de dossier :
# le fournisseur ne la donne que pour la version sans accoudoirs (32 cm, galerie/10.jpg), ce n'est pas ce modèle.
# Coordonnées mesurées sur la base (balayage des lignes non blanches) : haut du dossier 184, bas du socle 1118,
# avant de l'assise de x 388 à 789 (face avant de y 520 à 585), socle de x 333 à 704.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1118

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

def horizontale(x1, x2, y, txt, tick=14, fond=True, col=C):
    d.line([(x1, y), (x2, y)], fill=col, width=LW)
    d.line([(x1, y - tick), (x1, y + tick)], fill=col, width=LW)
    d.line([(x2, y - tick), (x2, y + tick)], fill=col, width=LW)
    if fond: etiquette((x1 + x2) / 2, y, txt)


# 42 cm : largeur de l'assise, sur la face avant
horizontale(390, 787, 553, '42 cm', col=(255, 255, 255))  # trait blanc : lisible sur le velours foncé
# 63 à 84 cm : hauteur d'assise
tirets(789, 518, 880, 518); verticale(888, 518, SOL, '63 à 84 cm')
# 95 à 116 cm : hauteur totale
tirets(600, 184, 1060, 184); verticale(1068, 184, SOL, '95 à 116 cm')
# 41 cm : socle
tirets(333, 1062, 333, 1180); tirets(704, 1062, 704, 1180); horizontale(333, 704, 1170, '41 cm')
# sol
tirets(300, SOL, 1068, SOL, dash=4, gap=8)
base.save(sys.argv[2])
