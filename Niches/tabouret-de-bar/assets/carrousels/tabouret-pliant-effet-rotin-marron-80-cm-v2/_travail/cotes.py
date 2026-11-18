# Trace les cotes fournisseur (Temu 603357506816352, refs/5-cotes-fournisseur.jpg = galerie/03.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-acacia-rond-75-cm-v2/_travail/cotes.py, elle-même issue du gris. Valeurs du fournisseur seulement
# (galerie/03 et texte : « Tabouret déplié H x l x P : 80 x 32,5 x 29 cm ») :
# - hauteur 80 cm : assise fixe, pas de dossier, c'est aussi la hauteur totale ;
# - largeur 32,5 cm : vue de face, entre les bords extérieurs des deux pieds avant, au sol (comme la flèche de galerie/03).
# Pas tracées : la profondeur (29 cm), illisible de face ; le diamètre de l'assise, que le fournisseur ne donne pas
# (jamais de « Ø ») ; la hauteur des repose-pieds, pas donnée non plus. Le plié (105 x 32,5 x 5 cm) n'est pas sur cette vue.
#
# Lancer : python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png
from PIL import Image, ImageDraw, ImageFont
import sys, math
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2

# --- coordonnées mesurées sur la base (balayage des lignes et colonnes non blanches, seuil 200, le 18-11)
# Ellipse de l'assise de y 98 à y 210, la plus large de y 158 à 174 (x 212 à 612) ; rivets de pivot vers y 436-442 ;
# barres repose-pieds vers y 718-731 (arrière) et 790-805 (avant) ; pieds arrière jusqu'à y 1007 ; pieds avant jusqu'à y 1134,
# bords extérieurs au sol x 159 et 666 (lignes 1120-1131).
ASSISE = 166              # y du dessus de l'assise, pris à sa ligne la plus large (comme l'acacia)
SEAT_X2 = 612
SOL = 1134                # y du bas des embouts des pieds avant
PIED_X1, PIED_X2 = 159, 666
X_HAUT = 770              # verticale « 80 cm », dans la bande blanche à droite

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

def horizontale(x1, x2, y, txt, tick=14, fond=True, ty=None):
    d.line([(x1, y), (x2, y)], fill=C, width=LW)
    d.line([(x1, y - tick), (x1, y + tick)], fill=C, width=LW)
    d.line([(x2, y - tick), (x2, y + tick)], fill=C, width=LW)
    if fond: etiquette((x1 + x2) / 2, y if ty is None else ty, txt)


# 80 cm : hauteur d'assise (= hauteur totale)
tirets(SEAT_X2 + 5, ASSISE, X_HAUT + 8, ASSISE); verticale(X_HAUT, ASSISE, SOL, '80 cm')
# 32,5 cm : largeur au sol, entre les bords extérieurs des pieds avant, sous le sol
tirets(PIED_X1, SOL + 6, PIED_X1, SOL + 64); tirets(PIED_X2, SOL + 6, PIED_X2, SOL + 64); horizontale(PIED_X1, PIED_X2, SOL + 56, '32,5 cm')
# sol
tirets(PIED_X1 - 20, SOL, X_HAUT + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
