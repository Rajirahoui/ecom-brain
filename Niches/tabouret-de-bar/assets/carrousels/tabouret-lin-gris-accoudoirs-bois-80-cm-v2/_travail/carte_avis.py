# Carte d'avis posée sur le fond de l'image 12. Copie de ../../tabouret-pliant-noir-80-cm-v2/_travail/carte_avis.py (PC), elle-même
# du cannage (Mac) et du gris ; PC, 21-11.
# Avis réel de CE modèle (même fiche Temu 603746419486250), n° 5 de refs/temu-603746419486250/avis.md :
# « très bonne qualité identique à la photo » — my***er, 3 janv. 2026, 5 étoiles, coloris gris foncé (le seul de la fiche).
# Texte complet, mots inchangés, rien de coupé. Il parle du produit (qualité, fidèle aux photos), ni du prix, ni de la livraison,
# ni de Temu. Écartés : n° 1 (anglais, parle de la livraison et du prix), n° 2 (« livraison super rapide, parfaitement protégé et
# encore plus beau en vrai. Je recommande le vendeur » : il faudrait couper la livraison, l'emballage et le vendeur), n° 3 et n° 4
# (la livraison d'abord), n° 6 (espagnol), n° 7 à 13 sans texte.
# Usage : python -I carte_avis.py <dossier polices> <fond 12-fond-avis.png> <sortie 12-avis-client.png> [y du haut de la carte, 330 par défaut]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
CY0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (40, 28, 18); GRIS = (90, 88, 84); CARTE = (250, 247, 240); ETOILE = (244, 165, 28)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
def D(s, w):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
lignes = ['« très bonne qualité', 'identique à la photo »']
mesure = ImageDraw.Draw(img)
cw = max(390, int(max(mesure.textlength(l, font=G) for l in lignes)) + 64)
ch = 125 + 46 * len(lignes) + 11
cx0 = (W - cw) // 2; cy0 = CY0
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
    w = d.textlength(l, font=G); d.text(((W - w) / 2, y), l, font=G, fill=NOIR); y += 46
# Ni trait, ni nom, ni date, ni ligne de modèle : demande de Raji du 16/11, la carte porte les étoiles et l'avis, c'est tout.
print('carte', cw, 'x', ch, 'en y =', cy0)
img.save(OUT)
