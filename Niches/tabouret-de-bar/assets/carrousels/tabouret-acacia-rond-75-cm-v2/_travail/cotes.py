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
# Coordonnées À MESURER sur _travail/03-cotes-base.png par balayage des lignes et colonnes non blanches (seuil 200), comme le gris,
# puis lancer : python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png
# Ne pas tracer une valeur qui ne se lit pas sur la vue (ex. une traverse cachée) : mettre sa ligne en commentaire et le noter au README.
from PIL import Image, ImageDraw, ImageFont
import sys, math
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2

# --- coordonnées mesurées sur la base (à remplir)
ASSISE = None             # y du dessus de l'assise (haut de l'ellipse ou bord avant, celui que prend la verticale)
SEAT_Y = None             # y où l'assise est la plus large
SEAT_X1 = SEAT_X2 = None  # bords gauche et droit de l'assise à SEAT_Y
SOL = None                # y du bas des pieds avant
TH_Y = None               # y juste sous la traverse avant HAUTE (la ligne passe sous elle, l'étiquette ne la couvre pas)
TH_X1 = TH_X2 = None      # faces internes des pieds avant à la hauteur de la traverse haute
TB_Y = None               # y juste sous la traverse avant BASSE
TB_X1 = TB_X2 = None      # faces internes des pieds avant à la hauteur de la traverse basse
PIED_X1 = PIED_X2 = None  # bords extérieurs des deux pieds avant au sol
X_HAUT = None             # x de la verticale « 75 cm », dans la bande blanche à droite
assert None not in (ASSISE, SEAT_Y, SEAT_X1, SEAT_X2, SOL, TH_Y, TH_X1, TH_X2, TB_Y, TB_X1, TB_X2, PIED_X1, PIED_X2, X_HAUT), \
    'mesurer les coordonnées sur _travail/03-cotes-base.png'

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
H30 = ASSISE - 50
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
