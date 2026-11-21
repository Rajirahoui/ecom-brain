# Trace les cotes fournisseur (Temu 609855205152024, refs/5-cotes-fournisseur.jpg = detail/04.jpg) sur la base générée 03-cotes-base.png.
# Fait sur le PC le 18-11. Copie du cotes.py du transparent à pieds chromés (../../tabouret-transparent-pieds-chromes-66-cm-v2/_travail/cotes.py),
# lui-même copie du cannage et du gris (Mac). Police : DM Sans Medium au lieu d'Avenir Next (absente du PC).
# Valeurs du fournisseur tracées (detail/04.jpg) :
#   largeur de l'assise 43 cm, hauteur d'assise 65 cm, hauteur totale 101,6 cm, repose-pieds à 16,7 cm du sol.
# Non tracées :
#   - « 27 cm » en haut du dossier sur la vue de face du fournisseur : on ne sait pas ce qu'il mesure (la coque est plus large en haut) ;
#   - 40,6 cm de dossier, 38 cm de profondeur d'assise, 50,8 cm de profondeur totale : lus sur la vue de profil, illisibles de face ;
#   - 42 cm (largeur intérieure de l'assise), doublon des 43 cm.
# Jamais de « Ø ».
#
# Usage :
#   python -I cotes.py --mesure _travail/03-cotes-base.png   -> profil des rangs non blancs, pour relever les coordonnées ci-dessous
#   python -I cotes.py _travail/03-cotes-base.png 03-cotes.png -> trace les cotes
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des rangs non blancs, puis grille).
HAUT = 173          # y du haut du dossier (x 493-565)
LARG = (203, 657, 505)   # (x gauche, x droit, y) : bords gauche et droit de l'assise, pour les 43 cm
ASSISE = 500        # y du bord droit de l'assise (x 657)
REPOSE = 925        # y du dessus de la barre avant du repose-pieds, contre le pied avant droit
SOL = 1108          # y du bas de l'embout du pied avant droit (sol des verticales de droite)
X_ASSISE_D = 662    # x du bord droit de l'assise (départ des tirets des 65 cm)
X_REPOSE_D = 524    # x du bord droit du pied avant droit à la hauteur du repose-pieds (départ des tirets des 16,7 cm)
X_DOSSIER_D = 566   # x du point haut du dossier (départ des tirets des 101,6 cm)
X_PIED_D = 546      # x de l'embout avant droit au sol (départ des tirets du sol)
X_17, X_65, X_102 = 800, 920, 1060   # x des trois verticales, dans la bande blanche de droite, de gauche à droite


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

manque = [n for n in ('HAUT', 'ASSISE', 'REPOSE', 'SOL', 'LARG', 'X_ASSISE_D', 'X_REPOSE_D', 'X_DOSSIER_D', 'X_PIED_D', 'X_17', 'X_65', 'X_102')
          if globals()[n] is None]
if manque:
    sys.exit('Coordonnées non mesurées : ' + ', '.join(manque) + ' (lancer d\'abord --mesure sur la base générée)')

base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
# Avenir Next (police du Mac) n'existe pas sur le PC : DM Sans Medium, la police du guide des hauteurs (../../_polices/).
F = ImageFont.truetype(str(Path(__file__).resolve().parents[2] / '_polices/DMSans.ttf'), 34); F.set_variation_by_name('Medium')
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


# 43 cm : largeur de l'assise, sur sa face avant
horizontale(LARG[0], LARG[1], LARG[2], '43 cm')
# 16,7 cm : repose-pieds
tirets(X_REPOSE_D, REPOSE, X_17 + 8, REPOSE); verticale(X_17, REPOSE, SOL, '16,7 cm')
# 65 cm : hauteur d'assise
tirets(X_ASSISE_D, ASSISE, X_65 + 8, ASSISE); verticale(X_65, ASSISE, SOL, '65 cm')
# 101,6 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_102 + 8, HAUT); verticale(X_102, HAUT, SOL, '101,6 cm')
# sol, sous le pied avant droit
tirets(X_PIED_D, SOL, X_102 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
