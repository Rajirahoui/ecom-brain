# Trace les cotes fournisseur (Temu 604195763654611, refs/5-cotes-fournisseur.jpg = galerie/02.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du cannage (../../tabouret-cannage-rotin-bois-66-cm-v2/_travail/cotes.py), lui-même issu du gris.
# Valeurs du fournisseur tracées (galerie/02.jpg et texte de la fiche : « Hauteur totale : 120 cm, Hauteur d'assise : env. 77 cm,
# Dimensions assise : 39 x 39 cm ») :
#   hauteur totale 120 cm, hauteur d'assise 77 cm, largeur de l'assise 39 cm (sur sa face avant).
# Non tracées :
#   - profondeur de l'assise (39 cm) : illisible sur une vue presque de face ;
#   - hauteur du repose-pieds, largeur au sol, hauteur du dossier : le fournisseur ne les donne pas.
# Jamais de « Ø ».
#
# Usage :
#   python3 cotes.py --mesure _travail/03-cotes-base.png   -> segments sombres par rang, pour relever les coordonnées ci-dessous
#   python3 cotes.py _travail/03-cotes-base.png 03-cotes.png -> trace les cotes
from PIL import Image, ImageDraw, ImageFont
import sys, math

# --- Coordonnées relevées le 18-11 sur la base générée (2e essai, presque de face) : balayage des rangs sombres (seuil 120),
#     puis zoom à la grille. Face avant de l'assise de x 295 à 622 ; son haut descend de 492 (droite) à 515 (gauche), à peine incliné.
HAUT = 73            # y du haut du dossier (rang 73, x 229-322)
X_HAUT = 330         # x du bout droit du point haut du dossier (départ des tirets des 120 cm)
ASSISE = 492         # y du dessus de l'assise, à son bord avant droit (x 600)
X_ASSISE_D = 622     # x du bord droit de l'assise (départ des tirets des 77 cm)
LARG = (295, 622, 604)   # (x gauche, x droit, y) : coins avant de l'assise et y de la cote des 39 cm, sous la face avant
LARG_Y0 = 566        # y du bas de la face avant de l'assise (départ des rappels en tirets)
SOL = 1169           # y du bas du pied avant gauche, le plus proche (sol des verticales)
X_PIED = 321         # x du bord droit de ce pied (départ des tirets du sol)
X_77, X_120 = 850, 1000   # x des deux verticales, dans la bande blanche de droite


def mesure(chemin):
    a = Image.open(chemin).convert('L'); W, H = a.size; px = a.load()
    print('taille', W, H)
    for y in range(0, H, 4):
        xs = [x for x in range(W) if px[x, y] < 120]
        if not xs: continue
        seg = []; s = p = xs[0]
        for v in xs[1:]:
            if v > p + 3: seg.append((s, p)); s = v
            p = v
        seg.append((s, p))
        print(f'y={y:4d}', ' '.join(f'{u}-{v}' for u, v in seg))


if len(sys.argv) > 2 and sys.argv[1] == '--mesure':
    mesure(sys.argv[2]); sys.exit(0)

manque = [n for n in ('HAUT', 'X_HAUT', 'ASSISE', 'X_ASSISE_D', 'LARG', 'LARG_Y0', 'SOL', 'X_PIED', 'X_77', 'X_120') if globals()[n] is None]
if manque:
    sys.exit('Coordonnées non mesurées : ' + ', '.join(manque) + " (lancer d'abord --mesure sur la base générée)")

base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2

def tirets(x1, y1, x2, y2, dash=9, gap=7):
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

def horizontale(x1, x2, y, txt, tick=14):
    d.line([(x1, y), (x2, y)], fill=C, width=LW)
    d.line([(x1, y - tick), (x1, y + tick)], fill=C, width=LW)
    d.line([(x2, y - tick), (x2, y + tick)], fill=C, width=LW)
    etiquette((x1 + x2) / 2, y, txt)


# 39 cm : largeur de l'assise, sous sa face avant, rappels en tirets depuis ses deux coins avant
tirets(LARG[0], LARG_Y0 + 4, LARG[0], LARG[2] + 8); tirets(LARG[1], LARG_Y0 + 4, LARG[1], LARG[2] + 8)
horizontale(LARG[0], LARG[1], LARG[2], '39 cm')
# 77 cm : hauteur d'assise
tirets(X_ASSISE_D + 4, ASSISE, X_77 + 8, ASSISE); verticale(X_77, ASSISE, SOL, '77 cm')
# 120 cm : hauteur totale
tirets(X_HAUT, HAUT, X_120 + 8, HAUT); verticale(X_120, HAUT, SOL, '120 cm')
# sol, sous le pied avant le plus proche
tirets(X_PIED + 4, SOL, X_120 + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
