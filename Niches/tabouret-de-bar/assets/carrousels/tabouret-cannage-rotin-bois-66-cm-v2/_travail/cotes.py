# Trace les cotes fournisseur (Temu 605638771992879, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du scandinave coque blanche (../../tabouret-scandinave-coque-blanche-69-cm-v2/_travail/cotes.py), lui-même copie du gris.
# Valeurs du fournisseur tracées (galerie/04.jpg) :
#   largeur du dossier 39 cm, largeur de l'assise 41,5 cm, hauteur d'assise 66 cm, hauteur totale 96 cm, repose-pieds à 22 cm du sol.
# Non tracées :
#   - profondeur d'assise 38 cm et profondeur au sol 46 cm : illisibles sur une vue presque de face ;
#   - largeur au sol 48 cm (galerie/04) : la fiche (fiches-produits/tabouret-cannage-rotin-bois-66-cm.json) dit « 46 × 46 cm » ;
#     on ne trace pas une valeur que le texte de la page contredit (écart signalé dans le README) ;
#   - 32 cm de dossier (vue de profil du fournisseur) : sur la base de face, son point bas ne se lit pas.
# Jamais de « Ø ».
#
# Usage :
#   python3 cotes.py --mesure _travail/03-cotes-base.png   -> profil des rangs non blancs, pour relever les coordonnées ci-dessous
#   python3 cotes.py _travail/03-cotes-base.png 03-cotes.png -> trace les cotes
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des rangs non blancs, puis zoom à la grille).
HAUT = 101          # y du haut du dossier (point le plus haut, x = 463)
DOSSIER = (188, 571, 220)   # (x gauche, x droit, y) : bords du dossier à sa plus grande largeur, pour les 39 cm
Y_39 = 58           # y de la cote des 39 cm, au-dessus du dossier
ASSISE = 458        # y du dessus du coussin, à son bord droit (pointe droite x = 715)
LARG = (224, 722, 472)   # (x gauche, x droit, y) : bords gauche et droit de l'assise, pour les 41,5 cm
REPOSE = 887        # y du dessus du repose-pieds, contre le pied avant droit
SOL = 1086          # y du bas du patin du pied avant droit (sol des verticales de droite)
X_ASSISE_D = 726    # x du bord droit de l'assise (départ des tirets des 66 cm)
X_REPOSE_D = 731    # x du bord droit du pied avant droit à la hauteur du repose-pieds (départ des tirets des 22 cm)
X_DOSSIER_D = 470   # x du point haut du dossier (départ des tirets des 96 cm)
X_PIED_D = 756      # x du patin avant droit au sol (départ des tirets du sol)
X_22, X_66, X_96 = 830, 950, 1070   # x des trois verticales, dans la bande blanche de droite, de gauche à droite


def mesure(chemin):
    im = Image.open(chemin).convert('RGB'); W, H = im.size; px = im.load()
    print('taille', W, H)
    for y in range(0, H, 6):
        xs = [x for x in range(W) if min(px[x, y]) < 236]
        if not xs: continue
        bois = [x for x in xs if max(px[x, y]) - min(px[x, y]) > 60 and max(px[x, y]) < 230]   # noyer : pixels saturés
        noir = [x for x in xs if max(px[x, y]) < 70]                          # tiges et repose-pieds noirs, patins
        f = lambda l: f'{l[0]}-{l[-1]}({len(l)})' if l else '-'
        print(f'y={y:4d} tout {f(xs):>16} bois {f(bois):>16} noir {f(noir):>14}')


if len(sys.argv) > 2 and sys.argv[1] == '--mesure':
    mesure(sys.argv[2]); sys.exit(0)

manque = [n for n in ('HAUT', 'DOSSIER', 'Y_39', 'ASSISE', 'REPOSE', 'SOL', 'LARG', 'X_ASSISE_D', 'X_REPOSE_D', 'X_DOSSIER_D', 'X_PIED_D', 'X_22', 'X_66', 'X_96')
          if globals()[n] is None]
if manque:
    sys.exit('Coordonnées non mesurées : ' + ', '.join(manque) + ' (lancer d\'abord --mesure sur la base générée)')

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


# 39 cm : largeur du dossier, cote au-dessus, rappels en tirets depuis ses bords
tirets(DOSSIER[0], DOSSIER[2], DOSSIER[0], Y_39 - 8); tirets(DOSSIER[1], DOSSIER[2], DOSSIER[1], Y_39 - 8)
horizontale(DOSSIER[0], DOSSIER[1], Y_39, '39 cm')
# 41,5 cm : largeur de l'assise, sur sa face avant
horizontale(LARG[0], LARG[1], LARG[2], '41,5 cm')
# 22 cm : repose-pieds
tirets(X_REPOSE_D, REPOSE, X_22 + 8, REPOSE); verticale(X_22, REPOSE, SOL, '22 cm')
# 66 cm : hauteur d'assise
tirets(X_ASSISE_D, ASSISE, X_66 + 8, ASSISE); verticale(X_66, ASSISE, SOL, '66 cm')
# 96 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_96 + 8, HAUT); verticale(X_96, HAUT, SOL, '96 cm')
# sol, sous le pied avant droit
tirets(X_PIED_D, SOL, X_96 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
