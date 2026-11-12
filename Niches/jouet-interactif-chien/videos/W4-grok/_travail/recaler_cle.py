"""Recale une image Codex sur l'image source du GIF : 400x711, même cadrage, couleurs du décor d'origine.
Usage : python3 recaler_cle.py <brut.png> <source.jpg> <sortie.png>
Modèle : (x, y) de la sortie -> (sx*x + tx, sy*y + ty) dans l'image Codex, cherché sur les contours
(le chien a changé de couleur, la légende a été retirée : on corrèle les gradients, hors légende)."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi, optimize

W, H = 400, 711
brut_p, src_p, out_p = sys.argv[1:4]
C = np.array(Image.open(brut_p).convert("RGB")).astype(np.float32)
S = np.array(Image.open(src_p).convert("RGB")).astype(np.float32)
h, w = C.shape[:2]

def grad(img):
    g = img.mean(axis=2)
    g = ndi.gaussian_filter(g, 1.5)
    return np.hypot(ndi.sobel(g, 0), ndi.sobel(g, 1))

# légende d'origine exclue de la mesure (blanc pur)
legende = np.zeros(S.shape[:2], bool); legende[158:225, 58:342] = True  # pastille fixe W4 (y 166-216, x 67-332)
GS = grad(S)
GC = grad(C)
yy, xx = np.mgrid[0:H:3, 0:W:3].astype(np.float32)
poids = ~legende[::3, ::3]

def echant(img, p, ys=yy, xs=xx, ordre=1):
    sx, sy, tx, ty = p
    return ndi.map_coordinates(img, [sy * ys + ty, sx * xs + tx], order=ordre, mode="nearest")

def cout(p):
    a = echant(GC, p)[poids]
    b = GS[::3, ::3][poids]
    a = (a - a.mean()) / (a.std() + 1e-6)
    b = (b - b.mean()) / (b.std() + 1e-6)
    return -float((a * b).mean())

cands = [
    (w / W, h / H, 0, 0),
    (w / W, w / W, 0, (h - H * w / W) / 2),
    (h / H, h / H, (w - W * h / H) / 2, 0),
]
best = min(cands, key=cout)
res = optimize.minimize(cout, best, method="Nelder-Mead",
                        options={"xatol": 0.01, "fatol": 1e-5, "maxiter": 800,
                                 "initial_simplex": np.array(best) + np.array(
                                     [[0, 0, 0, 0], [0.03, 0, 0, 0], [0, 0.03, 0, 0], [0, 0, 8, 0], [0, 0, 0, 8]])})
p = res.x
print(f"depart {[round(v,3) for v in best]} cout {cout(best):.3f} -> {[round(v,3) for v in p]} cout {res.fun:.3f}")

Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
out = np.stack([echant(C[..., c], p, Y, X, ordre=3) for c in range(3)], axis=2)

# étalonnage couleur sur le décor : régression par canal, en écartant les pixels les plus différents
# (le chien recoloré, la légende retirée)
diff = np.abs(out - S).mean(axis=2)
zone = (~ndi.binary_dilation(legende, iterations=2)) & (diff < np.percentile(diff, 75))
for c in range(3):
    a, b = np.polyfit(out[..., c][zone], S[..., c][zone], 1)
    out[..., c] = a * out[..., c] + b
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(out_p)
print("ecart moyen decor", round(float(np.abs(out - S).mean(axis=2)[zone].mean()), 1))
