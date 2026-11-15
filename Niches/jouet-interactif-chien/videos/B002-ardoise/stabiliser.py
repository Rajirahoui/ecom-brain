"""Annule le zoom / déplacement de caméra que Grok ajoute dans un plan (15/11).
Mesure : plan P12, l'ardoise grossit de 3 à 5 % entre les images 455 et 475 chez nous, 0 % dans la source -> le garçon
« grandit puis se tasse ». Pour chaque image du rendu, on mesure l'échelle et le décalage de la zone fixe (l'ardoise) par
rapport à la MÊME image de la source, on lisse ces valeurs dans le temps, puis on applique la transformation inverse à toute
l'image : le cadrage redevient celui de la source. Gratuit, aucun appel réseau.
"""
import av
import numpy as np
import b002, recaler

ZONE_FIXE = {'P12': (0, 900, 720, 1280)}   # l'ardoise posée au sol, qui ne bouge pas dans la source


def images_source(a, n):
    out = []
    with av.open(str(b002.SOURCE)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if a <= i < a + n: out.append(f.to_image().convert('RGB'))
            if i >= a + n: break
    return out


def _lisser(v, r=3):
    v = np.asarray(v, dtype=np.float64); out = v.copy()
    for i in range(len(v)):
        out[i] = np.median(v[max(0, i - r):i + r + 1])
    return out


def stabiliser(pid, a, ims, journal=True):
    box = ZONE_FIXE[pid]; cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    src = images_source(a, len(ims))
    S, X, Y = [], [], []
    for k, im in enumerate(ims):
        (s, dx, dy), _ = recaler.estimer(src[k], im, box, fenetre=40)
        S.append(s); X.append(dx); Y.append(dy)
    S, X, Y = _lisser(S), _lisser(X), _lisser(Y)
    out = []
    for k, im in enumerate(ims):
        if abs(S[k] - 1) < 0.005 and abs(X[k]) <= 2 and abs(Y[k]) <= 2: out.append(im); continue
        out.append(recaler.transformer(im, S[k], X[k], Y[k], cx, cy))
    if journal:
        pire = max(range(len(ims)), key=lambda k: abs(S[k] - 1))
        print(f'{pid} : correction max échelle {S[pire]:.2f} à l\'image {a + pire}')
    return out
