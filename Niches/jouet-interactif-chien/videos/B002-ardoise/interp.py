"""Image intermédiaire entre deux images Grok, par flux optique (OpenCV DIS), au lieu d'un mélange 50/50.
Cause trouvée le 15/11 : Grok rend 24 i/s, la vidéo est à 30 i/s ; pour les images manquantes, on mélangeait les deux images
voisines. Quand ça bouge vite (le garçon tourne la tête, la main passe), les deux images sont très différentes et le mélange
donne un double visage, une impression de visage « compressé » ou de produit qui se tord (image 510 du plan P12).
Ici : on calcule le mouvement de chaque pixel entre A et B, on déplace A et B jusqu'à l'instant f, puis on les fond.
"""
import numpy as np
import cv2

_DIS = None


def _gris(im):
    return cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)


def _flux(a, b):
    global _DIS
    if _DIS is None:
        _DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    return _DIS.calc(_gris(a), _gris(b), None)


def intermediaire(A, B, f):
    """A, B : tableaux float32 H x W x 3 ; f entre 0 (A) et 1 (B). Renvoie l'image à l'instant f (float32)."""
    if f <= 1e-3: return A
    if f >= 1 - 1e-3: return B
    h, w = A.shape[:2]
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    fab = _flux(A, B); fba = _flux(B, A)
    wa = cv2.remap(A, gx - f * fab[..., 0], gy - f * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    wb = cv2.remap(B, gx - (1 - f) * fba[..., 0], gy - (1 - f) * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return (1 - f) * wa + f * wb
