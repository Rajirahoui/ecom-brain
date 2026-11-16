# Carte d'avis posée sur le fond de l'image 12.
# Avis réel de CE modèle, Temu 601103039285958, avis n° 2 de refs/temu-601103039285958/avis.md :
# « ils sont magnifiques comme sur la photo rien a dire facile à monter et superbe qualité. je recommande a 100% »
# ja***ed, 25 janv. 2026, coloris Beige, 5 étoiles. Coupé avec […], mots inchangés, forme masquée du nom gardée.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (23, 23, 23); GRIS = (90, 88, 84); CARTE = (250, 247, 240); ETOILE = (244, 165, 28)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 36)
def D(s, w):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
lignes = ['« ils sont magnifiques', 'comme sur la photo […]', 'facile à monter', 'et superbe qualité. »']
cw, ch = 470, 500; cx0 = (W - cw) // 2; cy0 = 330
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
    w = d.textlength(l, font=G); d.text(((W - w) / 2, y), l, font=G, fill=NOIR); y += 50
y += 18; d.line([(W / 2 - 50, y), (W / 2 + 50, y)], fill=NOIR, width=2); y += 26
n = 'ja***ed'; f = D(32, 'SemiBold'); w = d.textlength(n, font=f); d.text(((W - w) / 2, y), n, font=f, fill=NOIR); y += 50
s = 'Avis sur ce modèle, coloris beige'; f = D(21, 'Regular'); w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=GRIS); y += 30
s = 'janvier 2026'; w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=GRIS)
img.save(OUT)
