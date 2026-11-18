# Carte d'avis posée sur le fond de l'image 12.
# Copie de ../../tabouret-velours-pivotant-noir-v2/_travail/carte_avis.py (même modèle, même fiche Temu).
# Avis réel de CE modèle et de CE coloris, Temu 601100684549472, avis n° 4 de refs/temu-601100684549472/avis.md :
# « Trop doux excellent produit bonne qualité » — 9 févr. 2026, coloris Gris profond, 5 étoiles, avec 2 photos du client
# (avis-photos/004-1.jpeg, 004-2.jpeg). Texte complet, mots inchangés, posé sur trois lignes.
# Usage : carte_avis.py <polices> <fond> <sortie> [y du haut de la carte] [x du centre de la carte]
# Ici : y 520 (sous le bord du plan en noyer, sur l'enduit de l'îlot) et x 585, milieu du vide entre les deux tabourets
# (mesuré sur _travail/12-fond-avis.png : de x 378 à 791 à la hauteur des assises).
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
CY0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
CX = int(sys.argv[5]) if len(sys.argv) > 5 else None
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (23, 23, 23); GRIS = (90, 88, 84); CARTE = (250, 247, 240); ETOILE = (244, 165, 28)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
def D(s, w):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
lignes = ['« Trop doux', 'excellent produit', 'bonne qualité »']
cw, ch = 390, 280; CX = CX or W // 2; cx0 = CX - cw // 2; cy0 = CY0
# ombre douce
om = Image.new('L', (W, H), 0); ImageDraw.Draw(om).rounded_rectangle([cx0 + 6, cy0 + 12, cx0 + cw + 6, cy0 + ch + 12], 28, fill=90)
om = om.filter(ImageFilter.GaussianBlur(18)); img.paste((0, 0, 0), (0, 0), om)
d = ImageDraw.Draw(img)
d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], 28, fill=CARTE)
# étoiles
import math
def etoile(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=ETOILE)
for i in range(5): etoile(CX + (i - 2) * 56, cy0 + 70, 24)
y = cy0 + 125
for l in lignes:
    w = d.textlength(l, font=G); d.text((CX - w / 2, y), l, font=G, fill=NOIR); y += 46
# Ni trait, ni nom, ni date, ni ligne de modèle : demande de Raji du 16/11, la carte porte les étoiles et l'avis, c'est tout.
img.save(OUT)
