# Carte d'avis posée sur le fond de l'image 12 (copie de la carte du gris, hauteur adaptée à 5 lignes).
# Avis réel de CE modèle, Temu 601101906944196, avis n° 11 de refs/temu-601101906944196/avis.json :
# « Vraiment très doux et couleur identique aux photos. Pour le prix, j'étais un peu dubitative mais la qualité est là ! très satisfaite ! »
# — 1 oct. 2025, coloris 【Brun】 / 2 pièces, 5 étoiles. Coupé avec […] (la phrase sur le prix sort), mots inchangés.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (40, 28, 18); GRIS = (90, 88, 84); CARTE = (250, 247, 240); ETOILE = (244, 165, 28)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
def D(s, w):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
lignes = ['« Vraiment très doux', 'et couleur identique', 'aux photos. […]', 'la qualité est là !', 'très satisfaite ! »']
cw = 390; ch = 125 + 46 * len(lignes) + 30; cx0 = (W - cw) // 2; cy0 = int(sys.argv[4]) if len(sys.argv) > 4 else 300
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
for i in range(5): etoile(W / 2 + (i - 2) * 56, cy0 + 70, 24)
y = cy0 + 125
for l in lignes:
    w = d.textlength(l, font=G); assert w < cw - 30, (l, w)
    d.text(((W - w) / 2, y), l, font=G, fill=NOIR); y += 46
# Ni trait, ni nom, ni date, ni ligne de modèle : demande de Raji du 16/11, la carte porte les étoiles et l'avis, c'est tout.
img.save(OUT)
