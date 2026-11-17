# Trace les cotes fournisseur (Temu 601099685252829, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 21,5 cm au-dessus de l'assise, assise 38,5 cm de large, assise fixe à 64,5 cm du sol,
# hauteur totale 84,5 cm, 44 cm au sol entre les deux pieds avant. Pas de profondeur d'assise (36 cm) ni de profondeur au sol (47 cm) :
# elles ne se lisent pas sur cette vue presque de face.
# Coordonnées mesurées sur la base (balayage des lignes non blanches) : haut du dossier y = 157 ; rebord avant de l'assise y = 425
# (de x = 330 à 700 à l'intérieur de la coque) ; pied avant gauche en bas à (406, 1120), pied avant droit à (748, 1045).
# Les hauteurs partent du pied avant droit (y = 1045), le plus proche des verticales.
from PIL import Image, ImageDraw, ImageFont
import sys, math
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1045; HAUT = 157; ASSISE = 425

def tirets(x1, y1, x2, y2, dash=9, gap=7):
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

def horizontale(x1, x2, y, txt, tick=14):
    d.line([(x1, y), (x2, y)], fill=C, width=LW)
    d.line([(x1, y - tick), (x1, y + tick)], fill=C, width=LW)
    d.line([(x2, y - tick), (x2, y + tick)], fill=C, width=LW)
    etiquette((x1 + x2) / 2, y, txt)

def oblique(p1, p2, txt, decal=50, tick=14):
    # cote parallèle au segment p1-p2 (au sol), décalée vers le bas, avec lignes de rappel depuis les pieds
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]; L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    if ny < 0: nx, ny = -nx, -ny
    a = (p1[0] + nx * decal, p1[1] + ny * decal); b = (p2[0] + nx * decal, p2[1] + ny * decal)
    tirets(p1[0] + nx * 10, p1[1] + ny * 10, a[0] + nx * 8, a[1] + ny * 8)
    tirets(p2[0] + nx * 10, p2[1] + ny * 10, b[0] + nx * 8, b[1] + ny * 8)
    d.line([a, b], fill=C, width=LW)
    for p in (a, b):
        d.line([(p[0] - nx * tick, p[1] - ny * tick), (p[0] + nx * tick, p[1] + ny * tick)], fill=C, width=LW)
    etiquette((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, txt)


# 21,5 cm : hauteur du dossier au-dessus de l'assise
tirets(112, HAUT, 392, HAUT); tirets(112, ASSISE, 262, ASSISE); verticale(128, HAUT, ASSISE, '21,5 cm')   # à gauche de la coque : l'étiquette ne couvre pas le croisillon
# 38,5 cm : largeur de l'assise, sous son rebord avant
horizontale(330, 700, 505, '38,5 cm')
# 64,5 cm : hauteur d'assise
tirets(722, ASSISE, 840, ASSISE); verticale(848, ASSISE, SOL, '64,5 cm')
# 84,5 cm : hauteur totale
tirets(442, HAUT, 1010, HAUT); verticale(1018, HAUT, SOL, '84,5 cm')
# sol, au niveau du pied avant droit
tirets(766, SOL, 1018, SOL, dash=4, gap=8)
# 44 cm : écart des deux pieds avant, au sol
oblique((406, 1120), (748, 1045), '44 cm')
base.save(sys.argv[2])
