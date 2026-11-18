# Trace les cotes fournisseur (Temu 606996266883677, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du cannage (../../tabouret-cannage-rotin-bois-66-cm-v2/_travail/cotes.py), lui-même repris du gris.
# Valeurs du fournisseur tracées (galerie/04.jpg) :
#   dossier 31,5 cm (du dessus de l'assise au haut du dossier), hauteur d'assise 67 cm, hauteur totale 98 cm,
#   repose-pieds 23 cm (du sol au dessus de la traverse avant).
# Non tracées :
#   - 44 cm : sur galerie/04.jpg, cette flèche longe la FACE AVANT de l'assise (largeur), et 41 cm son côté (profondeur) ;
#     la fiche (fiches-produits/tabouret-osier-tresse-bois-lin-67-cm.json) dit l'inverse (« 41 cm de large, 44 cm de profondeur »).
#     On ne trace pas une valeur que le texte de la page contredit (comme le cannage pour ses 48 cm) : écart signalé dans le README ;
#   - 41 cm de profondeur : illisible sur une vue de face ;
#   - 50 cm : flèche en biais depuis le haut du dossier, on ne sait pas ce qu'elle mesure ;
#   - 9 cm (épaisseur du coussin) : trop petit à cette échelle.
# Jamais de « Ø ».
#
# Usage :
#   python3 cotes.py --mesure _travail/03-cotes-base.png   -> profil des rangs non blancs, pour relever les coordonnées ci-dessous
#   python3 cotes.py _travail/03-cotes-base.png 03-cotes.png -> trace les cotes
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des rangs non blancs, puis zoom à la grille).
# Échelle prise sur la hauteur totale : (1125 - 134) / 98 = 10,11 px/cm ; à cette échelle, 67 cm tombe à y = 448, sur le haut du coussin (450).
HAUT = 134          # y du haut du dossier (tressage central, x 468-778)
ASSISE = 450        # y du dessus du coussin, à son bord droit (x 831) et à son bord gauche (x 410)
REPOSE = 914        # y du dessus de la traverse avant (repose-pieds), entre les pieds avant
SOL = 1125          # y du bas du patin du pied avant droit (sol des verticales de droite)
X_HAUT_G = 428      # x du haut du montant gauche (départ des tirets du haut, à gauche)
X_ASSISE_G = 410    # x du bord gauche du coussin (départ des tirets de l'assise, à gauche)
X_ASSISE_D = 831    # x du bord droit du coussin (départ des tirets des 67 cm)
X_REPOSE_D = 855    # x du bord droit du pied avant droit à la hauteur du repose-pieds (départ des tirets des 23 cm)
X_DOSSIER_D = 789   # x du coin haut droit du tressage (départ des tirets des 98 cm)
X_PIED_D = 850      # x du patin avant droit au sol (départ des tirets du sol)
X_31 = 300          # x de la verticale des 31,5 cm, dans la bande blanche de gauche
X_23, X_67, X_98 = 935, 1045, 1155   # x des trois verticales de droite, de gauche à droite


def mesure(chemin):
    im = Image.open(chemin).convert('RGB'); W, H = im.size; px = im.load()
    print('taille', W, H)
    for y in range(0, H, 6):
        xs = [x for x in range(W) if min(px[x, y]) < 236]
        if not xs: continue
        bois = [x for x in xs if max(px[x, y]) - min(px[x, y]) > 60 and max(px[x, y]) < 230]   # chêne clair : pixels saturés
        f = lambda l: f'{l[0]}-{l[-1]}({len(l)})' if l else '-'
        print(f'y={y:4d} tout {f(xs):>16} bois {f(bois):>16}')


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


# 31,5 cm : hauteur du dossier au-dessus de l'assise, à gauche
tirets(X_HAUT_G, HAUT, X_31 - 8, HAUT); tirets(X_ASSISE_G, ASSISE, X_31 - 8, ASSISE)
verticale(X_31, HAUT, ASSISE, '31,5 cm')
# 23 cm : repose-pieds (traverse avant)
tirets(X_REPOSE_D, REPOSE, X_23 + 8, REPOSE); verticale(X_23, REPOSE, SOL, '23 cm')
# 67 cm : hauteur d'assise
tirets(X_ASSISE_D, ASSISE, X_67 + 8, ASSISE); verticale(X_67, ASSISE, SOL, '67 cm')
# 98 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_98 + 8, HAUT); verticale(X_98, HAUT, SOL, '98 cm')
# sol, sous le pied avant droit
tirets(X_PIED_D, SOL, X_98 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
