# Trace les cotes fournisseur (Temu 609508654999146, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Fait sur le PC le 18-11. Copie de ../../tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/cotes.py (PC), elle-même du cannage (Mac).
# La base montre le vérin au plus bas ; les cotes de hauteur donnent la plage, comme les autres réglables du lot.
# Valeurs tracées (galerie/04.jpg) : largeur de l'assise 43 cm, hauteur d'assise 60 à 82 cm, hauteur totale 84 à 106 cm, socle 38,5 cm.
# Non tracées : 40 cm de profondeur d'assise et 48 cm de profondeur totale (illisibles de face), 26 cm de dossier (son point bas,
# derrière l'assise, ne se lit pas), repose-pieds à 21-43 cm (troisième plage, la planche serait trop chargée).
# Pas de « Ø » : le socle est coté « 38,5 cm ».
#
# Usage :
#   python -I cotes.py --mesure _travail/03-cotes-base.png
#   python -I cotes.py _travail/03-cotes-base.png 03-cotes.png
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

# --- Coordonnées relevées le 18-11 sur la base générée (balayage des pixels bleus et noirs, puis grille).
HAUT = 136          # y du haut du dossier (x 348-386)
LARG = (232, 786, 530)   # (x gauche, x droit, y) : bords gauche et droit de l'assise, pour les 43 cm
ASSISE = 505        # y du dessus de l'assise, à son bord droit (x 786)
SOL = 1148          # y du bas du socle (sol)
SOCLE = (247, 694, 1200)  # (x gauche, x droit, y de la cote) : bords du socle à sa plus grande largeur, cote sous le socle
X_ASSISE_D = 792    # x du bord droit de l'assise (départ des tirets de la hauteur d'assise)
X_DOSSIER_D = 392   # x du point haut du dossier (départ des tirets de la hauteur totale)
X_PIED_D = 696      # x du bord droit du socle au sol (départ des tirets du sol)
X_ASS, X_TOT = 905, 1075  # x des deux verticales, dans la bande blanche de droite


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

manque = [n for n in ('HAUT', 'ASSISE', 'SOL', 'LARG', 'SOCLE', 'X_ASSISE_D', 'X_DOSSIER_D', 'X_PIED_D', 'X_ASS', 'X_TOT')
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


# 43 cm : largeur de l'assise
horizontale(LARG[0], LARG[1], LARG[2], '43 cm')
# 60 à 82 cm : hauteur d'assise (plage du vérin)
tirets(X_ASSISE_D, ASSISE, X_ASS + 8, ASSISE); verticale(X_ASS, ASSISE, SOL, '60 à 82 cm')
# 84 à 106 cm : hauteur totale
tirets(X_DOSSIER_D, HAUT, X_TOT + 8, HAUT); verticale(X_TOT, HAUT, SOL, '84 à 106 cm')
# sol, sous le socle
tirets(X_PIED_D, SOL, X_TOT + 8, SOL, dash=4, gap=8)
# 38,5 cm : socle, cote sous le socle avec rappels en tirets
tirets(SOCLE[0], SOL - 40, SOCLE[0], SOCLE[2] + 8); tirets(SOCLE[1], SOL - 40, SOCLE[1], SOCLE[2] + 8)
horizontale(SOCLE[0], SOCLE[1], SOCLE[2], '38,5 cm')
base.save(sys.argv[2])
