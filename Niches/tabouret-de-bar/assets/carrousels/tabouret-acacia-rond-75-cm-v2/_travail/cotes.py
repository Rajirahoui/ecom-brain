# Trace les cotes fournisseur (Temu 604085990334732, refs/5-cotes-fournisseur.jpg = galerie/07.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-industriel-noir-bois-sans-dossier-v2/_travail/cotes.py (même tabouret rond sans dossier à deux niveaux
# de traverses), elle-même issue du gris. Valeurs du fournisseur seulement :
# - assise ronde de 30 cm (galerie/07 et texte du fournisseur ; jamais de « Ø » sur notre image) ;
# - hauteur 75 cm : assise fixe, pas de dossier, c'est aussi la hauteur totale. Le texte du fournisseur et la fiche disent 75 cm,
#   la planche galerie/07 dit 75,5 cm : on garde 75 cm, la valeur du titre et de la fiche ;
# - traverses avant de 18 cm (niveau haut) et 24 cm (niveau bas), tracées comme sur la planche du fournisseur, d'un pied à l'autre ;
# - encombrement au sol de 34 cm (galerie/07 et fiche ; le texte du fournisseur dit 35 x 35 cm hors tout), entre les bords
#   extérieurs des deux pieds avant.
# Pas tracée : la profondeur (34 cm), illisible de face.
#
# Lancer : python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png
from PIL import Image, ImageDraw, ImageFont
import sys, math
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2

# --- coordonnées mesurées sur la base (balayage des lignes et colonnes non blanches, seuil 200, le 18-11)
# Haut de l'ellipse de l'assise à y 163, assise la plus large à y 214 (x 269 à 679) ; pieds avant jusqu'à y 1115,
# bords extérieurs au sol x 228 et 714. Traverse avant haute y 578-621, basse y 896-939 (colonne x 470) ; les pieds avant font
# environ 48 px de large (y 950 : 247-295 et 647-695), d'où leurs faces internes : 332 et 611 au niveau haut, 298 et 648 au niveau bas.
HAUT_ELLIPSE = 163        # haut de l'ellipse de l'assise (la cote de 30 cm passe au-dessus)
ASSISE = 214              # y du dessus de l'assise, pris à sa ligne la plus large (comme l'industriel noir et bois)
SEAT_Y = 214              # y où l'assise est la plus large
SEAT_X1, SEAT_X2 = 269, 679
SOL = 1115                # y du bas des pieds avant
TH_Y = 650                # sous la traverse avant HAUTE (bas à 621) : l'étiquette ne la couvre pas
TH_X1, TH_X2 = 332, 611   # faces internes des pieds avant à cette hauteur
TB_Y = 967                # sous la traverse avant BASSE (bas à 939)
TB_X1, TB_X2 = 298, 648
PIED_X1, PIED_X2 = 228, 714
X_HAUT = 800              # verticale « 75 cm », dans la bande blanche à droite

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


# 30 cm : largeur de l'assise, au-dessus d'elle
H30 = HAUT_ELLIPSE - 55
tirets(SEAT_X1, SEAT_Y, SEAT_X1, H30); tirets(SEAT_X2, SEAT_Y, SEAT_X2, H30); horizontale(SEAT_X1, SEAT_X2, H30, '30 cm')
# 75 cm : hauteur d'assise (= hauteur totale)
tirets(SEAT_X2 + 5, ASSISE, X_HAUT + 8, ASSISE); verticale(X_HAUT, ASSISE, SOL, '75 cm')
# 18 cm et 24 cm : traverses avant, d'un pied à l'autre, juste sous chaque traverse
horizontale(TH_X1, TH_X2, TH_Y, '18 cm', tick=10)
horizontale(TB_X1, TB_X2, TB_Y, '24 cm', tick=10)
# 34 cm : encombrement au sol, entre les bords extérieurs des pieds avant, sous le sol
tirets(PIED_X1, SOL + 6, PIED_X1, SOL + 64); tirets(PIED_X2, SOL + 6, PIED_X2, SOL + 64); horizontale(PIED_X1, PIED_X2, SOL + 56, '34 cm')
# sol
tirets(PIED_X1 - 20, SOL, X_HAUT + 8, SOL, dash=4, gap=8)
base.save(sys.argv[2])
