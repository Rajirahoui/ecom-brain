"""Fond figé (« clean plate ») derrière le sujet, pour un plan à caméra fixe (15/11).
Problème : avec le décor d'origine, Grok fait bouger ou tomber des objets derrière le garçon (armoire, vêtements).
Méthode : 1) fond propre = médiane temporelle de toutes les images du plan (ce qui bouge disparaît) ;
2) sur chaque image, masque du sujet = ce qui diffère du fond propre ET touche le sujet (garçon relié au tapis et à l'ardoise),
les objets isolés qui bougent dans le décor ne sont pas gardés ; la bande du bas (ardoise, tapis, doigt) est gardée telle quelle ;
3) image finale = sujet (bords adoucis) posé sur le fond propre. Gratuit, aucun appel réseau.
"""
import numpy as np
import cv2
from PIL import Image


def fond_propre(ims):
    pile = np.stack([np.asarray(im, dtype=np.uint8) for im in ims], 0)
    return np.median(pile, axis=0).astype(np.float32)


def masque_sujet(im, fond, garde_bas=860, seuil=38):
    x = np.asarray(im, dtype=np.float32)
    d = (np.abs(x - fond).sum(2) > seuil).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    d[garde_bas:] = 1                                         # ardoise, tapis, doigt : toujours ceux de l'image
    n, lab, stats, _ = cv2.connectedComponentsWithStats(d, 8)
    garder = {lab[-1, :].max()} | set(np.unique(lab[garde_bas:, :]))  # composantes reliées au bas de l'image (le sujet)
    m = np.isin(lab, [g for g in garder if g != 0]).astype(np.float32)
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    return cv2.GaussianBlur(m, (21, 21), 0)[..., None]


def figer(ims, garde_bas=860):
    fond = fond_propre(ims)
    out = []
    for im in ims:
        m = masque_sujet(im, fond, garde_bas)
        x = np.asarray(im, dtype=np.float32)
        out.append(Image.fromarray(np.clip(m * x + (1 - m) * fond, 0, 255).astype(np.uint8)))
    return out, fond
