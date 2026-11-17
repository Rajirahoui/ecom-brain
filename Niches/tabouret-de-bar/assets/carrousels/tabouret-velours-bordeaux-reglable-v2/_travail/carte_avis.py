# Carte d'avis posée sur le fond de l'image 12.
# Avis réel de CE modèle, Temu 601099667516774, avis n° 2 de refs/temu-601099667516774/avis.json :
# « couleurs superbe et qualité au rendez vous . je recommande++ » — 29 juil. 2025, coloris Bourgogne, 5 étoiles.
# Texte entier, mots inchangés (seule l'espace avant le point est retirée). Préféré au n° 1 (même coloris, « conforme à la description,
# montage facile ») parce que le n° 1 dit aussi que la couleur n'est pas celle de l'appellation : le couper changerait son sens.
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
lignes = ['« couleurs superbe', 'et qualité', 'au rendez vous.', 'je recommande++ »']
cw, ch = 390, 320; cx0 = (W - cw) // 2; cy0 = 470   # sur la façade bleu nuit de l'îlot, sous la carafe et la plante du plan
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
# Gloock dessine « ++ » en tout petit : ces deux signes passent en DM Sans, à la même hauteur que le texte.
P = D(30, 'SemiBold')
for l in lignes:
    morceaux = [(t, P if t == '++' else G) for t in l.replace('++', '\0++\0').split('\0') if t]
    w = sum(d.textlength(t, font=f) for t, f in morceaux); x = (W - w) / 2
    for t, f in morceaux:
        d.text((x, y + (3 if f is P else 0)), t, font=f, fill=NOIR); x += d.textlength(t, font=f)
    y += 46
# Ni trait, ni nom, ni date, ni ligne de modèle : demande de Raji du 16/11, la carte porte les étoiles et l'avis, c'est tout.
img.save(OUT)
