# Trace les cotes fournisseur (Temu 605630802820401, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Valeurs du fournisseur : dossier 31 cm au-dessus de l'assise, 51 cm de large aux accoudoirs, assise fixe à 60 cm du sol,
# hauteur totale 90,5 cm. Coordonnées mesurées sur la base (balayage des lignes non blanches) : haut du dossier y = 192,
# bas du pied avant gauche y = 1114 (sol), d'où 10,19 px/cm et le dessus de l'assise à y = 503 (bord avant du coussin, vérifié au zoom) ;
# largeur maximale aux accoudoirs x = 190 à 717 vers y = 440.
# Pas de profondeur (51 cm) : illisible de face. Pas de 51 cm au sol ni de 43 cm entre les pieds : sur la vue, l'écart des pieds
# est nettement plus étroit que les accoudoirs, une même valeur de 51 cm s'y contredirait. Pas d'épaisseur d'assise (6 cm).
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1114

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
    # Sur le velours noir, un trait sombre disparaît : liseré blanc dessous, trait sombre dessus.
    for col, w in (((255, 255, 255), LW + 4), (C, LW)):
        d.line([(x1, y), (x2, y)], fill=col, width=w)
        d.line([(x1, y - tick), (x1, y + tick)], fill=col, width=w)
        d.line([(x2, y - tick), (x2, y + tick)], fill=col, width=w)
    if fond: etiquette((x1 + x2) / 2, y, txt)


# 31 cm : hauteur du dossier au-dessus de l'assise
tirets(84, 192, 228, 192); tirets(84, 503, 206, 503); verticale(100, 192, 503, '31 cm')
# 51 cm : largeur aux accoudoirs
horizontale(190, 717, 440, '51 cm')
# 60 cm : hauteur d'assise
tirets(718, 503, 812, 503); verticale(820, 503, SOL, '60 cm')
# 90,5 cm : hauteur totale
tirets(522, 192, 990, 192); verticale(998, 192, SOL, '90,5 cm')
# sol
tirets(84, SOL, 998, SOL, dash=4, gap=8)
base.save(sys.argv[2])
