# Trace les cotes fournisseur (Temu 601099662939845, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py. Valeurs du fournisseur seulement :
# assise ronde de 30 cm, hauteur 71 cm (assise fixe, pas de dossier : c'est aussi la hauteur totale),
# barreaux avant de 18,5 cm (niveau haut) et 22,5 cm (niveau bas), tracés comme sur la planche du fournisseur,
# d'un pied à l'autre, sur les barreaux de la face avant. Jamais de « Ø ».
# Coordonnées mesurées sur la base par balayage des lignes et colonnes non blanches (seuil 200) :
# assise de x 187 à 585, plus large à y ≈ 197 ; dessus de l'ellipse à 142 ; pieds avant jusqu'à y 1096 ;
# barreau avant haut y 591-613 entre les faces internes des pieds (279 et 492, mesurées à y 585) ;
# barreau avant bas y 848-871 entre 264 et 508 (mesurées à y 845).
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1096; ASSISE = 197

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

def horizontale(x1, x2, y, txt, tick=14, fond=True, ty=None):
    d.line([(x1, y), (x2, y)], fill=C, width=LW)
    d.line([(x1, y - tick), (x1, y + tick)], fill=C, width=LW)
    d.line([(x2, y - tick), (x2, y + tick)], fill=C, width=LW)
    if fond: etiquette((x1 + x2) / 2, y if ty is None else ty, txt)


# 30 cm : largeur de l'assise, au-dessus d'elle
tirets(187, 197, 187, 92); tirets(585, 197, 585, 92); horizontale(187, 585, 92, '30 cm')
# 71 cm : hauteur d'assise (= hauteur totale)
tirets(590, ASSISE, 720, ASSISE); verticale(712, ASSISE, SOL, '71 cm')
# 18,5 cm et 22,5 cm : barreaux avant, d'un pied à l'autre, juste sous chaque barreau (l'étiquette ne couvre pas le barreau)
horizontale(279, 492, 648, '18,5 cm', tick=10)
horizontale(264, 508, 905, '22,5 cm', tick=10)
# sol
tirets(170, SOL, 720, SOL, dash=4, gap=8)
base.save(sys.argv[2])
