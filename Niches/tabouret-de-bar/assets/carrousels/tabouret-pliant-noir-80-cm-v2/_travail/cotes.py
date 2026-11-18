# Trace les cotes fournisseur (Temu 608917560108173, refs/5-cotes-fournisseur.jpg = galerie/07.jpg) sur la base générée 03-cotes-base.png.
# Fait sur le PC le 18-11. Copie de ../../tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/cotes.py (PC), elle-même du cannage (Mac).
# Valeurs tracées (galerie/07.jpg) : hauteur 80 cm (assise fixe, sans dossier : c'est aussi la hauteur totale), assise de 29 cm de
# large (flèche horizontale de la vue de dessus du fournisseur, la vue de face montre cette largeur).
# Non tracée : la profondeur de l'assise, 33 cm (vue de dessus du fournisseur), illisible de face. Pas de « Ø » : l'assise n'est
# pas un cercle parfait (33 × 29 cm). La hauteur des repose-pieds n'est pas donnée par le fournisseur.
#
# Usage :
#   python -I cotes.py --mesure _travail/03-cotes-base.png
#   python -I cotes.py _travail/03-cotes-base.png 03-cotes.png
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des pixels noirs).
HAUT = 189          # y du dessus de l'assise (point le plus haut, x 441-489)
LARG = (288, 649, 241)   # (x gauche, x droit, y) : bords de l'assise à sa plus grande largeur
Y_29 = 140          # y de la cote des 29 cm, au-dessus de l'assise (sur l'assise noire, le trait ne se voyait pas)
SOL = 1014          # y du bas des embouts (sol)
X_HAUT_D = 600      # x de départ des tirets du dessus de l'assise
X_PIED_D = 660      # x de l'embout avant droit au sol (départ des tirets du sol)
X_80 = 840          # x de la verticale, dans la bande blanche de droite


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

manque = [n for n in ('HAUT', 'SOL', 'LARG', 'X_HAUT_D', 'X_PIED_D', 'X_80')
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


# 29 cm : largeur de l'assise, cote au-dessus, rappels en tirets depuis ses bords
tirets(LARG[0], LARG[2], LARG[0], Y_29 - 8); tirets(LARG[1], LARG[2], LARG[1], Y_29 - 8)
horizontale(LARG[0], LARG[1], Y_29, '29 cm')
# 80 cm : hauteur d'assise (et hauteur totale)
tirets(X_HAUT_D, HAUT, X_80 + 8, HAUT); verticale(X_80, HAUT, SOL, '80 cm')
# sol, sous les embouts
tirets(X_PIED_D, SOL, X_80 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
