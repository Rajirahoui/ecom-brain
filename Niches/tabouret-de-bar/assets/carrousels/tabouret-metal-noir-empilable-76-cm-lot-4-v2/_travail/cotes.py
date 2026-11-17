# Trace les cotes fournisseur (Temu 603976200220155, refs/5-cotes-fournisseur.jpg = galerie/05.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py. Valeurs du fournisseur seulement :
# assise carrée de 31 cm, hauteur 76 cm (assise fixe, pas de dossier : c'est aussi la hauteur totale), encombrement au sol 43 cm
# (entre les pieds avant), repose-pieds avant à 31 cm du sol. Jamais de « Ø ».
# Pas tracée : la cote « 72,5 cm » de la planche du fournisseur, dont on ne sait pas d'où elle part (elle ne se lit pas sur la vue).
# La profondeur de l'assise (31 cm) et du piètement (43 cm) ne se lit pas de face : seule la largeur est tracée.
# Coordonnées mesurées sur la base par balayage des lignes non blanches (seuil 200) :
# dessus de l'assise à y 105 ; rebord roulé le plus large de x 232 à 639 (y ≈ 195) ; pieds avant jusqu'à y 1132,
# bord extérieur des pieds avant au sol à x 171 et 710 ; barreau avant de y 771 à 790, entre les pieds (x 303 à 580).
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1132; ASSISE = 105; BARREAU = 790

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


# 31 cm : largeur de l'assise, au-dessus d'elle
tirets(232, 190, 232, 50); tirets(639, 190, 639, 50); horizontale(232, 639, 58, '31 cm')
# 76 cm : hauteur d'assise (= hauteur totale)
tirets(645, ASSISE, 800, ASSISE); verticale(790, ASSISE, SOL, '76 cm')
# 31 cm : hauteur du barreau repose-pieds avant, du sol au barreau, au milieu de la face avant
verticale(441, BARREAU, SOL, '31 cm')
# 43 cm : encombrement au sol, entre les bords extérieurs des pieds avant
tirets(171, 1138, 171, 1196); tirets(710, 1138, 710, 1196); horizontale(171, 710, 1188, '43 cm')
# sol
tirets(150, SOL, 800, SOL, dash=4, gap=8)
base.save(sys.argv[2])
