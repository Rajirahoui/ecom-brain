# Trace les cotes fournisseur (Temu 601102599222829, refs/5-cotes-fournisseur.jpg = galerie/03.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-plastique-noir-ajoure-65-cm-v2/_travail/cotes.py (quatre pieds, cote au sol oblique), elle-même issue du gris.
# Valeurs du fournisseur : dossier 32,5 cm au-dessus de l'assise, dossier 43 cm de large, assise 46 cm de large, assise fixe à 66,5 cm
# du sol, hauteur totale 98 cm, 41 cm au sol entre les deux pieds avant.
# Pas de profondeur d'assise (39,5 cm), de profondeur hors tout (50 cm) ni d'épaisseur du coussin (9 cm) : illisibles de face.
# Coordonnées à mesurer sur la base (balayage des lignes non blanches) avant de lancer : haut du dossier (HAUT), dessus de l'assise
# à l'avant (ASSISE), bas du pied avant le plus proche des verticales (SOL), bords du dossier et de l'assise, bas des deux pieds avant.
from PIL import Image, ImageDraw, ImageFont
import sys, math
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = HAUT = ASSISE = None   # à mesurer sur la base générée
assert SOL and HAUT and ASSISE, 'mesurer les coordonnées sur _travail/03-cotes-base.png'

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



# Tracés à placer une fois les coordonnées mesurées (modèle : ../../tabouret-plastique-noir-ajoure-65-cm-v2/_travail/cotes.py) :
# 32,5 cm : verticale à gauche du dossier, de HAUT à ASSISE ;
# 43 cm   : horizontale sur le haut du dossier, si les bords se lisent ;
# 46 cm   : horizontale sous le rebord avant de l'assise ;
# 66,5 cm : verticale à droite, de ASSISE à SOL ;
# 98 cm   : verticale à droite, de HAUT à SOL ;
# 41 cm   : oblique au sol entre les deux pieds avant.
base.save(sys.argv[2])
