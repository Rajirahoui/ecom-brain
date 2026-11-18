# Trace les cotes fournisseur (Temu 603446023411305, refs/5-cotes-fournisseur.jpg = galerie/05.jpg) sur la base générée 03-cotes-base.png.
# Copie du cotes.py du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py) : seules les valeurs et les coordonnées changent.
# Valeurs du fournisseur : dossier 26 cm de large, assise 32 x 32 cm, assise à 60 cm du sol, hauteur totale 87 cm,
# 37 cm de large au sol (pieds avant). Jamais de « Ø ».
# Pas tracés : la profondeur au sol (45 cm) et la profondeur d'assise (32 cm), illisibles de face ; les 29 cm du fournisseur, mesurés
# en biais le long du montant (une verticale de 29 cm contredirait 87 - 60 = 27 cm).
# Coordonnées mesurées sur la base (balayage des lignes et des colonnes sombres, puis zoom) :
#   haut du dossier y = 153, panneau du dossier x 462-754 ;
#   assise : bord arrière y = 436, arête avant du dessus y = 492, bas du chant avant y = 514, bord avant x 412-806 ;
#   sol = bas des pieds avant y = 1146, bords extérieurs des pieds avant x 394-830 ;
#   échelle 11,41 px/cm (87 cm = 1146 - 153) : le dessus de l'assise à 60 cm tombe à y = 461, sur le flanc droit de l'assise.
from PIL import Image, ImageDraw, ImageFont
import sys, math
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); B = (255, 255, 255); LW = 2
SOL = 1146; HAUT = 153; ASSISE = 461

def tirets(x1, y1, x2, y2, dash=9, gap=7):
    L = math.hypot(x2 - x1, y2 - y1); n = 0.0
    while n < L:
        a = n / L; b = min(n + dash, L) / L
        d.line([(x1 + (x2 - x1) * a, y1 + (y2 - y1) * a), (x1 + (x2 - x1) * b, y1 + (y2 - y1) * b)], fill=C, width=LW)
        n += dash + gap

def etiquette(cx, cy, txt):
    w = d.textlength(txt, font=F); h = 34
    d.rectangle([cx - w / 2 - 10, cy - h / 2 - 6, cx + w / 2 + 10, cy + h / 2 + 6], fill=B)
    d.text((cx - w / 2, cy - h / 2 - 7), txt, font=F, fill=C)

def trait(p1, p2, liseré=False):
    if liseré: d.line([p1, p2], fill=B, width=LW + 4)   # liseré blanc : le trait reste lisible sur le panneau noir
    d.line([p1, p2], fill=C, width=LW)

def verticale(x, y1, y2, txt, tick=14):
    trait((x, y1), (x, y2)); trait((x - tick, y1), (x + tick, y1)); trait((x - tick, y2), (x + tick, y2))
    etiquette(x, (y1 + y2) / 2, txt)

def horizontale(x1, x2, y, txt, tick=14, liseré=False):
    trait((x1, y), (x2, y), liseré)
    trait((x1, y - tick), (x1, y + tick), liseré); trait((x2, y - tick), (x2, y + tick), liseré)
    etiquette((x1 + x2) / 2, y, txt)


# 26 cm : largeur du dossier, au-dessus du panneau
tirets(462, 150, 462, 100); tirets(754, 150, 754, 100); horizontale(462, 754, 112, '26 cm')
# 32 cm : largeur de l'assise, sur le chant avant (liseré blanc sur le noir)
horizontale(412, 806, 503, '32 cm', liseré=True)
# 60 cm : hauteur d'assise, à droite
tirets(814, ASSISE, 935, ASSISE); verticale(925, ASSISE, SOL, '60 cm')
# 87 cm : hauteur totale, à gauche
tirets(458, HAUT, 300, HAUT); verticale(310, HAUT, SOL, '87 cm')
# 37 cm : largeur au sol, entre les bords extérieurs des pieds avant
tirets(394, 1150, 394, 1205); tirets(830, 1150, 830, 1205); horizontale(394, 830, 1195, '37 cm')
# sol
tirets(300, SOL, 935, SOL, dash=4, gap=8)
base.save(sys.argv[2])
