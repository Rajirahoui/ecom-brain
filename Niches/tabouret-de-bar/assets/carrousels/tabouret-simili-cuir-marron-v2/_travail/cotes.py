# Trace les cotes fournisseur (Temu 601102599222829, refs/5-cotes-fournisseur.jpg = galerie/03.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-plastique-noir-ajoure-65-cm-v2/_travail/cotes.py (quatre pieds, cote au sol oblique), elle-même issue du gris.
# Valeurs du fournisseur : dossier 32,5 cm au-dessus de l'assise, assise 46 cm de large, assise fixe à 66,5 cm du sol,
# hauteur totale 98 cm, 41 cm au sol entre les deux pieds avant.
# Pas de profondeur d'assise (39,5 cm), de profondeur hors tout (50 cm) ni d'épaisseur du coussin (9 cm) : illisibles de face.
# Pas de largeur du dossier (43 cm) : l'étiquette tomberait sur le capitonnage ; le gris ne la trace pas non plus.
# Coordonnées mesurées sur la base (balayage des lignes non blanches) : haut du dossier y = 131 ; dessus de l'assise au coin avant
# droit (715, 507), contre le dossier y = 478 ; face avant de l'assise de x = 305 à 715 ; bas des pieds avant à (327, 1132) et
# (694, 1096) (bords extérieurs). Les hauteurs partent du pied avant droit (y = 1096), sous le coin d'assise mesuré.
from PIL import Image, ImageDraw, ImageFont
import sys, math
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1096; HAUT = 131; ASSISE = 507; ASSISE_DOS = 478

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




# 32,5 cm : hauteur du dossier au-dessus de l'assise, à gauche du tabouret
tirets(100, HAUT, 420, HAUT); tirets(100, ASSISE_DOS, 192, ASSISE_DOS); verticale(116, HAUT, ASSISE_DOS, '32,5 cm')
# 46 cm : largeur de l'assise, sur sa face avant
horizontale(305, 715, 556, '46 cm')
# 66,5 cm : hauteur d'assise
tirets(722, ASSISE, 840, ASSISE); verticale(848, ASSISE, SOL, '66,5 cm')
# 98 cm : hauteur totale
tirets(500, HAUT, 1010, HAUT); verticale(1018, HAUT, SOL, '98 cm')
# sol, au niveau du pied avant droit
tirets(712, SOL, 1018, SOL, dash=4, gap=8)
# 41 cm : écart des deux pieds avant, au sol
oblique((327, 1132), (694, 1096), '41 cm')
base.save(sys.argv[2])
