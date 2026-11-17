# Trace les cotes fournisseur (Temu 601099677866368, refs/5-cotes-fournisseur.jpg = detail/03.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du gris ; coordonnées mesurées sur la base (balayage des rangs non blancs et des pixels saturés du bois).
# Valeurs du fournisseur tracées : galette du dossier 21 cm de haut, assise 42 cm de large, assise à 65 cm du sol, hauteur totale 92 cm,
# traverse repose-pieds à 22 cm du sol, 38 cm entre les pieds avant au sol.
# Non tracées : profondeur d'assise (36 cm) et profondeur au sol (43 cm), illisibles de face ; largeur de la galette (38,5 cm)
# et 27,5 cm (haut du dossier au-dessus de l'assise), pour ne pas surcharger et ne pas contredire 92 - 65 = 27.
# Sol : le pied avant droit (bas à y = 1055) pour les verticales de droite ; le pied avant gauche, le plus proche, touche le sol à y = 1105.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1055          # bas du pied avant droit
HAUT = 175          # haut de la galette du dossier
GAL_BAS = 360       # bas de la galette, côté gauche
ASSISE = 465        # dessus de l'assise, avant droit
TRAV = 852          # dessus de la traverse avant, contre le pied avant droit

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


# 21 cm : hauteur de la galette du dossier
tirets(160, HAUT, 330, HAUT); tirets(160, GAL_BAS, 262, GAL_BAS); verticale(176, HAUT, GAL_BAS, '21 cm')
# 42 cm : largeur de l'assise, sur sa face avant
horizontale(302, 742, 492, '42 cm')
# 22 cm : traverse repose-pieds avant
tirets(744, TRAV, 836, TRAV); verticale(828, TRAV, SOL, '22 cm')
# 65 cm : hauteur d'assise
tirets(742, ASSISE, 966, ASSISE); verticale(958, ASSISE, SOL, '65 cm')
# 92 cm : hauteur totale
tirets(600, HAUT, 1096, HAUT); verticale(1088, HAUT, SOL, '92 cm')
# sol, sous le pied avant droit
tirets(762, SOL, 1096, SOL, dash=4, gap=8)
# 38 cm : entre les pieds avant, au sol
tirets(407, 1105, 407, 1170); tirets(762, 1055, 762, 1170); horizontale(407, 762, 1160, '38 cm')
base.save(sys.argv[2])
