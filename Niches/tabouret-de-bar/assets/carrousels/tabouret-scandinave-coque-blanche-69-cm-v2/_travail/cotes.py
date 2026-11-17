# Trace les cotes fournisseur (Temu 603735682040120, refs/5-cotes-fournisseur.jpg = galerie/05.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py).
# Valeurs du fournisseur tracées (galerie/05.jpg, reprises dans fiches-produits/tabouret-scandinave-coque-blanche-69-cm.json) :
#   hauteur totale 91 cm, hauteur d'assise 69 cm, repose-pieds (anneau) à 30 cm du sol, assise 38,5 cm de large.
# Non tracées :
#   - profondeur d'assise 33 cm et profondeur au sol 42,5 cm : illisibles sur une vue presque de face ;
#   - largeur au sol 38,5 cm (entre les pieds avant) : les pieds sont très écartés, plus larges que l'assise sur la photo ;
#     deux traits de longueurs très différentes portant tous deux « 38,5 cm » se contrediraient à l'œil ;
#   - 22 cm de dossier au-dessus de l'assise : ce n'est pas une valeur du fournisseur (91 - 69), on ne l'invente pas.
# Jamais de « Ø ».
#
# Usage :
#   python3 cotes.py --mesure _travail/03-cotes-base.png   -> profil des rangs non blancs, pour relever les coordonnées ci-dessous
#   python3 cotes.py _travail/03-cotes-base.png 03-cotes.png -> trace les cotes
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des rangs non blancs, comme le gris, puis zoom à la grille).
HAUT = 98          # y du haut du dossier
ASSISE = 400        # y du dessus de l'assise (coussin), à l'avant, côté droit (pointe droite du coussin x = 698)
ANNEAU = 820        # y du dessus de l'anneau chromé, contre le pied avant droit
SOL = 1138          # y du bas du pied avant droit (sol des verticales de droite)
LARG = (253, 698, 397)   # (x gauche, x droit, y) : pointes gauche et droite du coussin, pour les 38,5 cm
X_ASSISE_D = 728    # x du bord droit de l'assise (départ des tirets des 69 cm)
X_ANNEAU_D = 690    # x du bord droit du pied avant droit à la hauteur de l'anneau (départ des tirets des 30 cm)
X_DOSSIER_D = 545   # x du bord droit du dossier, à sa hauteur (départ des tirets des 91 cm)
X_PIED_D = 752      # x du pied avant droit au sol (départ des tirets du sol)
X_30, X_69, X_91 = 830, 950, 1070   # x des trois verticales, dans la bande blanche de droite, de gauche à droite


def mesure(chemin):
    im = Image.open(chemin).convert('RGB'); W, H = im.size; px = im.load()
    print('taille', W, H)
    for y in range(0, H, 6):
        xs = [x for x in range(W) if min(px[x, y]) < 236]
        if not xs: continue
        bois = [x for x in xs if max(px[x, y]) - min(px[x, y]) > 45]           # hêtre : pixels saturés
        noir = [x for x in xs if max(px[x, y]) < 70]                          # support et douilles noirs
        chrome = [x for x in xs if max(px[x, y]) - min(px[x, y]) < 18 and max(px[x, y]) < 200]   # anneau, gris neutre
        f = lambda l: f'{l[0]}-{l[-1]}({len(l)})' if l else '-'
        print(f'y={y:4d} tout {f(xs):>16} bois {f(bois):>16} noir {f(noir):>14} chrome {f(chrome):>14}')


if len(sys.argv) > 2 and sys.argv[1] == '--mesure':
    mesure(sys.argv[2]); sys.exit(0)

manque = [n for n in ('HAUT', 'ASSISE', 'ANNEAU', 'SOL', 'LARG', 'X_ASSISE_D', 'X_ANNEAU_D', 'X_DOSSIER_D', 'X_PIED_D', 'X_30', 'X_69', 'X_91')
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


# 38,5 cm : largeur de l'assise, sur sa face avant
horizontale(LARG[0], LARG[1], LARG[2], '38,5 cm')
# 30 cm : anneau repose-pieds
tirets(X_ANNEAU_D, ANNEAU, X_30 + 8, ANNEAU); verticale(X_30, ANNEAU, SOL, '30 cm')
# 69 cm : hauteur d'assise
tirets(X_ASSISE_D, ASSISE, X_69 + 8, ASSISE); verticale(X_69, ASSISE, SOL, '69 cm')
# 91 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_91 + 8, HAUT); verticale(X_91, HAUT, SOL, '91 cm')
# sol, sous le pied avant droit
tirets(X_PIED_D, SOL, X_91 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
