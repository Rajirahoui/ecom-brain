# Trace les cotes fournisseur (Temu 603524406589858, refs/5-cotes-fournisseur.jpg = detail/04.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du cannage et bois 66 cm (../../tabouret-cannage-rotin-bois-66-cm-v2/_travail/cotes.py), lui-même copie du gris.
# Valeurs du fournisseur tracées (detail/04.jpg, reprises dans la fiche) :
#   largeur de l'assise 45 cm, anneau repose-pieds de 48,5 cm (sa largeur, lue d'un bord à l'autre), anneau à 21,5 cm du sol,
#   hauteur d'assise 66 cm, hauteur totale 102 cm.
# Non tracées :
#   - profondeur d'assise 39 cm : illisible sur une vue presque de face ;
#   - 41,5 et 59 cm au sol : le schéma ne dit pas laquelle est la profondeur (la fiche ne les retient pas non plus).
# Jamais de « Ø » : la largeur de l'anneau est écrite « 48,5 cm ».
# Base : essai 2 (_travail/03-cotes-base.png). L'essai 1 (_travail/03-cotes-base-essai1-45-degres.png) était vu à 45 degrés,
# largeur d'assise illisible.
#
# Usage :
#   python3 cotes.py --mesure _travail/03-cotes-base.png   -> étendue des rangs non blancs, pour relever les coordonnées ci-dessous
#   python3 cotes.py _travail/03-cotes-base.png 03-cotes.png -> trace les cotes
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des rangs non blancs, puis zoom à la grille).
HAUT = 122          # y du haut du dossier
X_DOSSIER_D = 444   # x du bord droit du haut du dossier (départ des tirets des 102 cm)
ASSISE = 505        # y du dessus de l'assise, à son bord droit (pointe droite x = 704, y = 512)
X_ASSISE_D = 706    # x du bord droit de l'assise (départ des tirets des 66 cm)
LARG = (249, 704, 512)   # (x gauche, x droit, y) : bords gauche et droit de l'assise à sa plus grande largeur, pour les 45 cm
ANNEAU = (236, 677, 895) # (x gauche, x droit, y) : bords gauche et droit de l'anneau, à mi-tube, pour les 48,5 cm
Y_48 = 1172         # y de la cote des 48,5 cm, sous les patins
REPOSE = 895        # y de l'anneau (milieu du tube) contre le pied avant droit
X_REPOSE_D = 680    # x de l'anneau au pied avant droit (départ des tirets des 21,5 cm)
SOL = 1110          # y du bas du patin du pied avant droit (sol des verticales de droite)
X_PIED_D = 718      # x du patin avant droit au sol (départ des tirets du sol)
X_21, X_66, X_102 = 805, 940, 1085   # x des trois verticales, dans la bande blanche de droite


def mesure(chemin):
    im = Image.open(chemin).convert('RGB'); W, H = im.size; px = im.load()
    print('taille', W, H)
    for y in range(0, H, 6):
        xs = [x for x in range(W) if min(px[x, y]) < 236]
        if not xs: continue
        noir = [x for x in xs if max(px[x, y]) < 70]                          # patins noirs
        f = lambda l: f'{l[0]}-{l[-1]}({len(l)})' if l else '-'
        print(f'y={y:4d} tout {f(xs):>16} noir {f(noir):>14}')


if len(sys.argv) > 2 and sys.argv[1] == '--mesure':
    mesure(sys.argv[2]); sys.exit(0)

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


# 45 cm : largeur de l'assise, à sa plus grande largeur
horizontale(LARG[0], LARG[1], LARG[2], '45 cm')
# 48,5 cm : largeur de l'anneau repose-pieds, rappels en tirets depuis ses bords jusque sous les patins
tirets(ANNEAU[0], ANNEAU[2] + 8, ANNEAU[0], Y_48 + 8); tirets(ANNEAU[1], ANNEAU[2] + 8, ANNEAU[1], Y_48 + 8)
horizontale(ANNEAU[0], ANNEAU[1], Y_48, '48,5 cm')
# 21,5 cm : anneau repose-pieds
tirets(X_REPOSE_D, REPOSE, X_21 + 8, REPOSE); verticale(X_21, REPOSE, SOL, '21,5 cm')
# 66 cm : hauteur d'assise
tirets(X_ASSISE_D, ASSISE, X_66 + 8, ASSISE); verticale(X_66, ASSISE, SOL, '66 cm')
# 102 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_102 + 8, HAUT); verticale(X_102, HAUT, SOL, '102 cm')
# sol, sous le pied avant droit
tirets(X_PIED_D, SOL, X_102 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
