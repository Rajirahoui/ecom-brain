# Trace les cotes fournisseur (Temu 603746419486250, refs/5-cotes-fournisseur.jpg) sur la base générée 03-cotes-base.png. PC, 21-11.
# Copie du cotes.py du chenille terracotta (PC, 18-11), lui-même du transparent à pieds noirs et du cannage (Mac).
# Valeurs tracées : coussin d'assise 39 cm de large, repose-pieds 27 cm, hauteur d'assise 80 cm, hauteur totale 100 cm.
# Non tracées : 37 cm de profondeur d'assise et 55 × 48 cm d'encombrement au sol (vue de trois-quarts, profondeurs illisibles).
# Jamais de « Ø ».
#
# Usage :
#   python -I cotes.py --mesure _travail/03-cotes-base.png
#   python -I cotes.py _travail/03-cotes-base.png 03-cotes.png
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 21-11 sur la base générée (balayage + agrandissements quadrillés).
HAUT = 160          # y du haut du dossier (x 387-468)
LARG = (318, 656, 466)   # (x gauche, x droit, y) : coins avant gauche et droit du coussin, au milieu de sa face avant
ASSISE = 442        # y du dessus du coussin, à son coin avant droit (x 657)
SOL = 1052          # y du bas de l'embout du pied avant droit (x 675)
REPOSE = 852        # y du repose-pieds, à sa jonction avec le pied avant droit (x 628)
X_REPOSE_D = 632    # x de cette jonction (départ des tirets des 27 cm)
X_ASSISE_D = 660    # x du coin avant droit du coussin (départ des tirets des 80 cm)
X_DOSSIER_D = 470   # x du point haut du dossier (départ des tirets des 100 cm)
X_PIED_D = 690      # x de l'embout avant droit au sol (départ des tirets du sol)
X_27, X_65, X_93 = 790, 920, 1050   # x des trois verticales, dans la bande blanche de droite (X_65 = 80 cm, X_93 = 100 cm)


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

manque = [n for n in ('HAUT', 'ASSISE', 'SOL', 'LARG', 'REPOSE', 'X_REPOSE_D', 'X_ASSISE_D', 'X_DOSSIER_D', 'X_PIED_D', 'X_27', 'X_65', 'X_93')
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


# 39 cm : largeur du coussin d'assise (cotes fournisseur : 39 × 37 cm)
horizontale(LARG[0], LARG[1], LARG[2], '39 cm')
# 27 cm : hauteur du repose-pieds
tirets(X_REPOSE_D, REPOSE, X_27 + 8, REPOSE); verticale(X_27, REPOSE, SOL, '27 cm')
# 80 cm : hauteur d'assise
tirets(X_ASSISE_D, ASSISE, X_65 + 8, ASSISE); verticale(X_65, ASSISE, SOL, '80 cm')
# 100 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_93 + 8, HAUT); verticale(X_93, HAUT, SOL, '100 cm')
# sol, sous le pied avant droit
tirets(X_PIED_D, SOL, X_93 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
