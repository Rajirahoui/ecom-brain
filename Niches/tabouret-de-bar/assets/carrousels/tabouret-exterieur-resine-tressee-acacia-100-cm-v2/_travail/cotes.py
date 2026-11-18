# Trace les cotes fournisseur (Temu 607013010521465, refs/5-cotes-fournisseur.jpg = galerie/07.jpg) sur la base générée 03-cotes-base.png.
# Fait sur le PC le 18-11. Copie de ../../tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/cotes.py (PC), elle-même du cannage (Mac).
# Valeurs tracées (galerie/07.jpg) : hauteur totale 100 cm, largeur 40 cm (le schéma la cote en haut, sur le dossier, aussi large que l'assise).
# Non tracées : la profondeur de 44 cm (au sol, illisible de face) ; la hauteur d'assise, que le fournisseur ne donne pas (environ 75 cm
# sur son schéma, la fiche et le guide disent « vers 75 cm » : pas de cote précise sur une valeur estimée). Jamais de « Ø ».
#
# Usage :
#   python -I cotes.py --mesure _travail/03-cotes-base.png
#   python -I cotes.py _travail/03-cotes-base.png 03-cotes.png
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des pixels sombres, puis grille).
HAUT = 152          # y du haut de la latte de dossier (coin droit, x 547-562)
DOSSIER = (240, 576, 168)   # (x gauche, x droit, y) : bouts de la latte de dossier, pour les 40 cm
Y_40 = 100          # y de la cote des 40 cm, au-dessus du dossier
SOL = 1045          # y du bas du patin du pied avant droit (x 690-720)
X_DOSSIER_D = 580   # x de départ des tirets du haut du dossier
X_PIED_D = 725      # x du patin avant droit au sol (départ des tirets du sol)
X_100 = 930         # x de la verticale, dans la bande blanche de droite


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

manque = [n for n in ('HAUT', 'SOL', 'DOSSIER', 'Y_40', 'X_DOSSIER_D', 'X_PIED_D', 'X_100')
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


# 40 cm : largeur, sur la latte de dossier, cote au-dessus, rappels en tirets depuis ses bouts
tirets(DOSSIER[0], DOSSIER[2], DOSSIER[0], Y_40 - 8); tirets(DOSSIER[1], DOSSIER[2], DOSSIER[1], Y_40 - 8)
horizontale(DOSSIER[0], DOSSIER[1], Y_40, '40 cm')
# 100 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_100 + 8, HAUT); verticale(X_100, HAUT, SOL, '100 cm')
# sol, sous le pied avant droit
tirets(X_PIED_D, SOL, X_100 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
