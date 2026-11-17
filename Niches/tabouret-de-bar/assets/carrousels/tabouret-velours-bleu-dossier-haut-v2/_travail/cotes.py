# Trace les cotes fournisseur (Temu 601099676112099, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 37 cm au-dessus de l'assise, assise 50 cm de large (d'une aile à l'autre, comme sur la vue de face
# du fournisseur), assise de 64 à 85 cm du sol, hauteur totale 97 à 118 cm, socle 41 cm.
# Non tracées, car elles ne se lisent pas sur cette vue presque de face : profondeur d'assise (40 cm), largeur du repose-pieds (29 cm),
# et le « 56 cm » du fournisseur, pris en biais sur sa vue de trois-quarts (largeur ou profondeur hors tout, ambigu).
# Coordonnées mesurées sur la base générée par balayage des lignes non blanches.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1166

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


# 37 cm : hauteur du dossier au-dessus de l'assise (haut du dossier y=136, dessus des ailes et de l'assise y=452)
tirets(210, 136, 420, 136); tirets(210, 452, 300, 452); verticale(226, 136, 452, '37 cm')
# 50 cm : largeur de l'assise d'une aile à l'autre (x=295 à 805, ligne la plus large y=504), sur la face avant
# sur le velours foncé, la ligne sombre ne se lit pas : liseré blanc dessous
for (xa, ya, xb, yb) in [(295, 520, 805, 520), (295, 506, 295, 534), (805, 506, 805, 534)]:
    d.line([(xa, ya), (xb, yb)], fill=(255, 255, 255), width=6)
horizontale(295, 805, 520, '50 cm')
# 64 à 85 cm : hauteur d'assise
tirets(805, 455, 880, 455); verticale(890, 455, SOL, '64 à 85 cm')
# 97 à 118 cm : hauteur totale
tirets(575, 136, 1050, 136); verticale(1060, 136, SOL, '97 à 118 cm')
# 41 cm : socle (le plus large à y=1090, x=337 à 698)
tirets(337, 1090, 337, 1205); tirets(698, 1090, 698, 1205); horizontale(337, 698, 1195, '41 cm')
# sol
tirets(210, SOL, 1060, SOL, dash=4, gap=8)
base.save(sys.argv[2])
