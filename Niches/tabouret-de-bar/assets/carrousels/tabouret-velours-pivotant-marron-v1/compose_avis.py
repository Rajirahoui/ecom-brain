"""Slide avis : correction couleur du velours (zones tabourets) + carte avis DA du site.
Usage : python -I compose_avis.py <fond.png> <sortie.png> <dossier_polices> [blanc|creme]
"""
import sys, colorsys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

fond_p, out_p, fdir = sys.argv[1], sys.argv[2], sys.argv[3]
teinte_carte = sys.argv[4] if len(sys.argv) > 4 else "blanc"

NOIR = (23, 23, 23)
CREME = (242, 241, 231)
BLANC = (255, 255, 255)

# ---------- 1. couleur du velours : teinte ramenée vers celle de la cover (14°) ----------
im = Image.open(fond_p).convert("RGB")
W, H = im.size
a = np.asarray(im).astype(np.float32) / 255.0
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx, mn = a.max(-1), a.min(-1)
v = mx
s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
d = np.maximum(mx - mn, 1e-6)
h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60.0

# zones des coques en velours (au-dessus des vérins), relevées sur le fond v2
zone = np.zeros((H, W), bool)
for x0, y0, x1, y1 in [(15, 410, 415, 712), (840, 410, 1240, 712)]:
    zone[y0:y1, x0:x1] = True
velours = zone & (h < 30) & (s > 0.38) & (v < 0.72) & (v > 0.06)
masque = Image.fromarray((velours * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
m = np.asarray(masque).astype(np.float32) / 255.0

DH = float(sys.argv[5]) if len(sys.argv) > 5 else -7.0   # degrés
h2 = (h + DH * m) % 360
v2 = v
s = s * (1 - 0.08 * m)
# HSV -> RGB
c = v2 * s
x = c * (1 - np.abs((h2 / 60.0) % 2 - 1))
z = v2 - c
hi = (h2 // 60).astype(int) % 6
rgb = np.zeros_like(a)
for k, (rr, gg, bb) in enumerate([(c, x, 0), (x, c, 0), (0, c, x), (0, x, c), (x, 0, c), (c, 0, x)]):
    sel = hi == k
    for ch, val in enumerate((rr, gg, bb)):
        rgb[..., ch] = np.where(sel, (val if not np.isscalar(val) else val) + z, rgb[..., ch])
im = Image.fromarray(np.clip(rgb * 255 + 0.5, 0, 255).astype(np.uint8))

# contrôle couleur
vel = velours & (m > 0.5)
print("teinte velours avant %.1f° après %.1f°  sat %.2f  val %.2f->%.2f" % (
    h[vel].mean(), h2[vel].mean(), s[vel].mean(), v[vel].mean(), v2[vel].mean()))

# ---------- 2. carte avis ----------
S = 2  # rendu en 2x puis réduit
gloock = ImageFont.truetype(f"{fdir}/Gloock-Regular.ttf", 34 * S)
def dm(size, wght):
    f = ImageFont.truetype(f"{fdir}/DMSans.ttf", size * S)
    try:
        f.set_variation_by_axes([14, wght])
    except Exception:
        pass
    return f
nom_f = dm(23, 600)
det_f = dm(19, 400)

NB = " "
citation = ("«" + NB + "Vraiment très doux et couleur identique aux photos. Pour le prix, "
            "j’étais un peu dubitative mais la qualité est là" + NB + "! très satisfaite" + NB + "!" + NB + "»")
nom = "Chirine D."
detail = "Coloris marron, lot de 2"

CARTE_W = 404 * S
PAD_X, PAD_Y = 30 * S, 42 * S
LH = 45 * S
txt_w = CARTE_W - 2 * PAD_X

tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
def larg(t, f):
    return tmp.textlength(t.replace(NB, " "), font=f)
def couper(texte, f, maxw):
    mots, lignes, cur = texte.split(" "), [], ""
    for w_ in mots:
        essai = (cur + " " + w_) if cur else w_
        if larg(essai, f) <= maxw or not cur:
            cur = essai
        else:
            lignes.append(cur); cur = w_
    lignes.append(cur)
    return lignes
lignes = couper(citation, gloock, txt_w)
n = len(lignes)
lo, hi_ = 100, txt_w            # équilibrage : largeur mini qui garde le même nombre de lignes
while hi_ - lo > 2:
    mid = (lo + hi_) / 2
    if len(couper(citation, gloock, mid)) <= n: hi_ = mid
    else: lo = mid
lignes = couper(citation, gloock, hi_)

ETOILE, ESP = 25 * S, 7 * S
h_carte = (PAD_Y + ETOILE + 30 * S + n * LH + 26 * S + 1 * S + 24 * S
           + 30 * S + 6 * S + 25 * S + PAD_Y)
cx, cy = W // 2, H // 2 + 8
X0, Y0 = cx * S - CARTE_W // 2, cy * S - h_carte // 2

calque = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
# ombre douce
ombre = Image.new("RGBA", calque.size, (0, 0, 0, 0))
ImageDraw.Draw(ombre).rounded_rectangle([X0, Y0 + 14 * S, X0 + CARTE_W, Y0 + h_carte + 14 * S], 6 * S, fill=(23, 23, 23, 60))
ombre = ombre.filter(ImageFilter.GaussianBlur(26 * S))
calque = Image.alpha_composite(calque, ombre)
dr = ImageDraw.Draw(calque)
fond_carte = BLANC if teinte_carte == "blanc" else CREME
dr.rounded_rectangle([X0, Y0, X0 + CARTE_W, Y0 + h_carte], 6 * S, fill=fond_carte + (248,))

# étoiles
import math
def etoile(cx_, cy_, R):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = R if i % 2 == 0 else R * 0.45
        pts.append((cx_ + rr * math.cos(ang), cy_ + rr * math.sin(ang)))
    return pts
y = Y0 + PAD_Y
tot = 5 * ETOILE + 4 * ESP
for i in range(5):
    ex = cx * S - tot / 2 + i * (ETOILE + ESP) + ETOILE / 2
    dr.polygon(etoile(ex, y + ETOILE / 2 + 1 * S, ETOILE / 2), fill=NOIR + (255,))
y += ETOILE + 30 * S

# citation
for ln in lignes:
    t = ln.replace(NB, " ")
    dr.text((cx * S - larg(ln, gloock) / 2, y), t, font=gloock, fill=NOIR + (255,))
    y += LH
y += 26 * S
# filet
dr.line([(cx * S - 20 * S, y), (cx * S + 20 * S, y)], fill=NOIR + (110,), width=1 * S)
y += 1 * S + 24 * S
dr.text((cx * S - larg(nom, nom_f) / 2, y), nom, font=nom_f, fill=NOIR + (255,))
y += 30 * S + 6 * S
dr.text((cx * S - larg(detail, det_f) / 2, y), detail, font=det_f, fill=NOIR + (150,))

calque = calque.resize((W, H), Image.LANCZOS)
res = Image.alpha_composite(im.convert("RGBA"), calque).convert("RGB")
res.save(out_p)
print("carte", (X0 // S, Y0 // S, (X0 + CARTE_W) // S, (Y0 + h_carte) // S), "lignes", n, lignes)
