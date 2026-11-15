"""Recalage géométrique d'une clé B002 sur l'image source (15/11).
Cause mesurée : avec le fond neutre, Codex dézoome ou décale parfois l'image (clé 463 : -6 %, 922 : -10 %, 951 : +5 %) ;
Grok déforme alors le sujet pour passer d'une clé à l'autre (« le petit se compresse », « le produit se déforme »).
Méthode : on cherche l'échelle s et le décalage (dx, dy) qui superposent les contours de la clé à ceux de la source dans une zone
qui ne change pas (l'ardoise, le produit), puis on applique cette transformation à toute la clé. Les bords découverts sont
complétés en prolongeant les pixels du bord (fond uni). Gratuit, aucun appel réseau.
  python recaler.py mesurer 463 922 951        écart actuel de chaque clé (échelle, dx, dy)
  python recaler.py recaler 463 922 951        écrit cle-XXXX.png recalée (l'ancienne archivée en -eN), puis re-mesure
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
import b002, codex_cles

# Zone de référence par plan (repère 720 x 1280) : le produit, qui doit garder taille et place.
ZONES = {'P12': (0, 880, 720, 1280), 'P13': (60, 300, 700, 1000), 'P14': (0, 300, 720, 900), 'P18': (60, 500, 700, 1100)}
ZONE_DEFAUT = (60, 300, 660, 1100)


def _bords(im, box):
    return np.asarray(im.convert('L').crop(box).filter(ImageFilter.FIND_EDGES), dtype=np.float32)


def transformer(im, s, dx, dy, cx, cy):
    """Image de sortie p -> image d'entrée (p - c - t) / s + c : agrandit de s autour de (cx, cy) puis décale de (dx, dy)."""
    a = np.asarray(im.convert('RGB'))
    pad = 200
    a = np.pad(a, ((pad, pad), (pad, pad), (0, 0)), mode='edge')
    big = Image.fromarray(a)
    cxp, cyp = cx + pad, cy + pad
    # PIL AFFINE : (x_in, y_in) = (a*x + b*y + c, d*x + e*y + f) pour chaque pixel de sortie (x, y) de l'image 720x1280
    coeffs = (1 / s, 0, cxp - (cx + dx) / s, 0, 1 / s, cyp - (cy + dy) / s)
    return big.transform((b002.W, b002.H), Image.AFFINE, coeffs, resample=Image.BICUBIC)


def _bords_plein(im):
    g = np.asarray(im.convert('L').resize((b002.W // 2, b002.H // 2)).filter(ImageFilter.FIND_EDGES), dtype=np.float32)
    return g - g.mean()


def estimer(src, cle, box, fenetre=70):
    """Cherche (s, dx, dy) tels que transformer(cle, s, dx, dy) superpose ses contours à ceux de src dans la zone box.
    Corrélation croisée par FFT avec bourrage (pas de repliement), décalage limité à +-fenetre px (demi-résolution)."""
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    S = _bords_plein(src); m = np.zeros_like(S); m[box[1] // 2:box[3] // 2, box[0] // 2:box[2] // 2] = 1; S = S * m
    H, W = S.shape; PH, PW = 2 * H, 2 * W
    FS = np.fft.rfft2(S, (PH, PW)); nS = np.linalg.norm(S)
    best = (-1, None)
    for sc in np.arange(0.86, 1.141, 0.01):
        K = _bords_plein(transformer(cle, sc, 0, 0, cx, cy))
        c = np.fft.irfft2(FS * np.conj(np.fft.rfft2(K, (PH, PW))), (PH, PW))
        # c[t] = somme_p S(p) K(p - t) : la clé décalée de t recouvre la source
        win = np.concatenate([c[:fenetre + 1], c[-fenetre:]], 0)
        win = np.concatenate([win[:, :fenetre + 1], win[:, -fenetre:]], 1)
        y, x = np.unravel_index(np.argmax(win), win.shape)
        y = y if y <= fenetre else y - (2 * fenetre + 1)
        x = x if x <= fenetre else x - (2 * fenetre + 1)
        v = win.max() / (nS * np.linalg.norm(K * np.roll(np.roll(m, -y, 0), -x, 1)) + 1e-6)
        if v > best[0]: best = (v, (round(float(sc), 2), int(2 * x), int(2 * y)))
    return best[1], (cx, cy)


def mesurer(k, im=None):
    pid = b002.plan_de(k)[0]; box = ZONES.get(pid, ZONE_DEFAUT)
    src = Image.open(b002.CLES / f'orig-{k:04d}.png'); cle = im or Image.open(b002.CLES / f'cle-{k:04d}.png')
    return estimer(src, cle, box)


def recaler(k):
    (s, dx, dy), (cx, cy) = mesurer(k)
    if abs(s - 1) < 0.015 and abs(dx) <= 4 and abs(dy) <= 4:
        return f'{k} : déjà calée (échelle {s}, dx {dx}, dy {dy})'
    cle = Image.open(b002.CLES / f'cle-{k:04d}.png')
    neuve = transformer(cle, s, dx, dy, cx, cy)
    apres, _ = mesurer(k, neuve)
    p = b002.CLES / f'cle-{k:04d}.png'; codex_cles.archiver(p); neuve.save(p)
    return f'{k} : avant échelle {s}, dx {dx}, dy {dy} -> après {apres}'


if __name__ == '__main__':
    cmd, ids = sys.argv[1], [int(x) for x in sys.argv[2:]]
    for k in ids:
        print(f'{k} : {mesurer(k)[0]}' if cmd == 'mesurer' else recaler(k), flush=True)
