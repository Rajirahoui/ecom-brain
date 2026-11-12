"""Recalage géométrique par corrélation des contours : (x, y) de la cible 400x711 -> (sx*x+tx, sy*y+ty) dans l'image C."""
import numpy as np
from scipy import ndimage as ndi, optimize

W, H = 400, 711

def grad(img):
    g = ndi.gaussian_filter(img.mean(axis=2), 1.5)
    return np.hypot(ndi.sobel(g, 0), ndi.sobel(g, 1))

def echant(img, p, ys, xs, ordre=1):
    sx, sy, tx, ty = p
    return ndi.map_coordinates(img, [sy * ys + ty, sx * xs + tx], order=ordre, mode="mirror")  # W6 : miroir au bord, pas de bande étirée

def trouver(C, S, exclure=None, depart=None):
    h, w = C.shape[:2]
    GC, GS = grad(C), grad(S)
    yy, xx = np.mgrid[0:H:3, 0:W:3].astype(np.float32)
    poids = np.ones(yy.shape, bool) if exclure is None else ~exclure[::3, ::3]
    b = GS[::3, ::3][poids]; b = (b - b.mean()) / (b.std() + 1e-6)
    def cout(p):
        a = echant(GC, p, yy, xx)[poids]
        a = (a - a.mean()) / (a.std() + 1e-6)
        return -float((a * b).mean())
    cands = [(w / W, h / H, 0, 0), (w / W, w / W, 0, (h - H * w / W) / 2), (h / H, h / H, (w - W * h / H) / 2, 0)]
    if depart is not None: cands.append(tuple(depart))
    best = min(cands, key=cout)
    res = optimize.minimize(cout, best, method="Nelder-Mead", options={
        "xatol": 0.01, "fatol": 1e-5, "maxiter": 800,
        "initial_simplex": np.array(best) + np.array([[0, 0, 0, 0], [0.03, 0, 0, 0], [0, 0.03, 0, 0], [0, 0, 8, 0], [0, 0, 0, 8]])})
    return np.array(res.x), -float(res.fun)

def appliquer(C, p):
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    return np.stack([echant(C[..., c], p, Y, X, ordre=3) for c in range(3)], axis=2)
