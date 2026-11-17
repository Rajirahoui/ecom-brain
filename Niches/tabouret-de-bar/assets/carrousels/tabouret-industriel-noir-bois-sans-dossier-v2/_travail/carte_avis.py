# Carte d'avis posée sur le fond de l'image 12. Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/carte_avis.py.
# Avis réel de CE modèle, Temu 601099662939845, avis n° 9 de refs/temu-601099662939845/avis.json :
# « Montage facile
#   Correspond au descriptif » — 4 étoiles, coloris « Couleur Du Grain De Bois Rétro / 2 pièces » (le coloris de la fiche), 28 juin 2026.
# C'est le seul avis en français du coloris rétro ; il parle du produit (montage, fidèle au descriptif). Texte entier, mots inchangés,
# coupé en deux lignes là où le client est allé à la ligne.
# Différences avec le gris : 4 étoiles pleines et une 5e grisée (l'avis a 4 étoiles) ; la carte prend la largeur de sa plus longue
# ligne et la hauteur de ses lignes (2 lignes ici), comme le rouge.
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
CY0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (40, 28, 18); CARTE = (250, 247, 240); ETOILE = (244, 165, 28); ETOILE_VIDE = (222, 214, 200)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
NOTE = 4
lignes = ['« Montage facile', 'Correspond au descriptif »']
mesure = ImageDraw.Draw(img)
cw = max(390, int(max(mesure.textlength(l, font=G) for l in lignes)) + 64)
ch = 125 + 46 * len(lignes) + 11
cx0 = (W - cw) // 2; cy0 = CY0
# ombre douce
om = Image.new('L', (W, H), 0); ImageDraw.Draw(om).rounded_rectangle([cx0 + 6, cy0 + 12, cx0 + cw + 6, cy0 + ch + 12], 28, fill=90)
om = om.filter(ImageFilter.GaussianBlur(18)); img.paste((0, 0, 0), (0, 0), om)
d = ImageDraw.Draw(img)
d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], 28, fill=CARTE)
def etoile(cx, cy, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)
for i in range(5): etoile(W / 2 + (i - 2) * 56, cy0 + 70, 24, ETOILE if i < NOTE else ETOILE_VIDE)
y = cy0 + 125
for l in lignes:
    w = d.textlength(l, font=G); d.text(((W - w) / 2, y), l, font=G, fill=NOIR); y += 46
# Ni trait, ni nom, ni date, ni ligne de modèle : demande de Raji du 16/11, la carte porte les étoiles et l'avis, c'est tout.
img.save(OUT)
print('carte', cw, 'x', ch)
