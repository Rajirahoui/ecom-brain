"""Ajoute la broche de terre (12 h) à une prise générée qui n'en a pas, en la reprenant sur une prise française propre. Mac et PC.

PC, 18-11 (groupe 9 des copies). L'ombrage de la broche du donneur (broche + petite ombre) est transféré par RAPPORT au fond, avec un fondu vers le bord de la fenêtre :
pixel cible x (pixel donneur / fond du donneur), donc la face de la cible garde sa teinte et son grain.

Usage : python -I prise_broche.py <entrée.png> <sortie.png> <donneur.png> x0,y0,x1,y1 cx,cy [échelle]
  x0,y0,x1,y1 : fenêtre de la broche dans le donneur (broche au centre, un peu de face claire autour) ;
  cx,cy       : centre de la broche dans la cible (à ~0,72 × l'écart entre les deux trous, au-dessus de leur milieu) ;
  échelle     : écart des trous de la cible / écart des trous du donneur (1 par défaut).
"""
import sys
import numpy as np
from PIL import Image

src, out, don = sys.argv[1:4]
x0, y0, x1, y1 = map(int, sys.argv[4].split(','))
cx, cy = map(float, sys.argv[5].split(','))
ech = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
p = Image.open(don).convert('RGB').crop((x0, y0, x1 + 1, y1 + 1))
if ech != 1.0:
    p = p.resize((max(3, round(p.width * ech)), max(3, round(p.height * ech))), Image.LANCZOS)
a = np.asarray(p).astype(float)
lum = a.mean(axis=2)
fond = np.median(a[lum >= np.percentile(lum, 60)], axis=0)        # face claire autour de la broche
ratio = a / fond
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
r = np.hypot(yy - (a.shape[0] - 1) / 2, xx - (a.shape[1] - 1) / 2); rmax = min(a.shape[:2]) / 2
poids = np.clip((rmax - r) / (0.4 * rmax), 0, 1)[..., None]         # fondu vers le bord : pas de carré visible
ratio = 1 + (ratio - 1) * poids
img = Image.open(src).convert('RGB'); t = np.asarray(img).astype(float).copy()
h, w = lum.shape
X0 = int(round(cx - w / 2)); Y0 = int(round(cy - h / 2))
t[Y0:Y0 + h, X0:X0 + w] = np.clip(t[Y0:Y0 + h, X0:X0 + w] * ratio, 0, 255)
Image.fromarray(t.astype(np.uint8)).save(out)
print(out, 'broche', w, 'x', h, 'en', X0, Y0)
