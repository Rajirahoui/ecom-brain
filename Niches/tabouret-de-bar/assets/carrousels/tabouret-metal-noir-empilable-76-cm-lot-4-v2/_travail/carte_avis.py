# Carte d'avis posée sur le fond de l'image 12. Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/carte_avis.py.
# Avis réel de CE modèle, Temu 603976200220155, avis n° 3 de refs/temu-603976200220155/avis.json :
# « super tabouret de qualité » — 5 étoiles, coloris Noir (le seul coloris du modèle), 23 juin 2025, avec une photo du client.
# Choix : seuls les avis n° 1, 2 et 3 sont en français et rattachés à cette fiche (goodsId 603976200220155). Le n° 1 parle du prix
# (« 2x le prix ») et de la livraison, le n° 2 surtout de la livraison (« bien livré et rapidement ») ; le n° 3 ne parle que du produit.
# Texte entier, mots inchangés, coupé en deux lignes pour la carte.
# Comme l'industriel noir et bois : la carte prend la largeur de sa plus longue ligne et la hauteur de ses lignes.
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
CY0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (40, 28, 18); CARTE = (250, 247, 240); ETOILE = (244, 165, 28); ETOILE_VIDE = (222, 214, 200)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
NOTE = 5
lignes = ['« super tabouret', 'de qualité »']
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
