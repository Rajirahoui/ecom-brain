# NON UTILISÉ pour ce modèle (Temu 603446023411305) : ses 2 avis sont des notes sans texte, l'image 12 est 12-situation.png.
# Copie du kit du gris gardée pour mémoire ; l'avis cité plus bas est celui du gris.
# Carte d'avis posée sur le fond de l'image 12.
# Avis réel de CE modèle, Temu 601099657140716, avis n° 1 de refs/temu-601099657140716/avis.json :
# « reçu très rapidement , j'en ais déjà acheté 4 et je suis très satisfaite de mon achat, pour le prix ils sont très beaux, le tissu est joli
# mais comme c'est pour une cuisine j'ai commandé sur TEMUU des housses de protection, je recommande ce produit » — am**ng, 22 déc. 2025,
# coloris Gris clair, 5 étoiles. Coupé avec […], mots inchangés.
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
lignes = ['« très satisfaite', 'de mon achat […]', 'ils sont très beaux,', 'le tissu est joli »']
cw, ch = 390, 320; cx0 = (W - cw) // 2; cy0 = 330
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
img.save(OUT)
