# Trace les cotes fournisseur (Temu 604384222104195, refs/5-cotes-fournisseur.jpg = galerie/03.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du gris ; coordonnées mesurées sur la base (balayage des rangs non blancs, pixels saturés du rotin, pixels sombres des pieds).
# Valeurs du fournisseur tracées : hauteur totale 102 cm, assise à 66 cm du sol, assise de 42,5 cm de large.
# Non tracées : profondeur d'assise (39 cm) et profondeur au sol (52 cm), illisibles de face ; largeur au sol (42,5 cm) : sur la vue,
# l'écart des pieds avant (356 px) est nettement plus étroit que l'assise (425 px), la même valeur s'y contredirait.
# Pas de hauteur du dossier au-dessus de l'assise : le fournisseur ne la donne pas.
# Mesures : haut du dossier y = 138 ; pied avant droit, bas à y = 1125 (x 733-750) ; dessus de l'assise au coin avant droit y = 535 (x 740) ;
# coin avant gauche de l'assise vers x = 320.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1125          # bas du pied avant droit
HAUT = 138          # haut du dossier
ASSISE = 535        # dessus de l'assise, coin avant droit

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


# 42,5 cm : largeur de l'assise, sur son bord avant
horizontale(320, 745, 548, '42,5 cm')
# 66 cm : hauteur d'assise
tirets(750, ASSISE, 870, ASSISE); verticale(862, ASSISE, SOL, '66 cm')
# 102 cm : hauteur totale
tirets(505, HAUT, 1040, HAUT); verticale(1032, HAUT, SOL, '102 cm')
# sol, sous le pied avant droit
tirets(752, SOL, 1040, SOL, dash=4, gap=8)
base.save(sys.argv[2])
