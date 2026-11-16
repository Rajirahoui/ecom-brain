"""B005 (16/11 nuit) : la retouche Wan de P05 (7,7 s d'un seul tenant) a gardé les sous-titres norvégiens, comme le long
morceau P01-P10 de B004. Correctif gratuit, en local : la caméra bouge à peine dans ce plan (ardoise posée au sol), donc le fond
sous les mots (plancher, bord lumineux, câble, main gauche posée) se voit dans d'autres images, quand le sous-titre affiche
d'autres mots. On recale chaque image sur la première (décalage mesuré sous la bande), on fabrique un fond propre par médiane
des pixels non couverts, puis on rebouche les lettres et leur contour noir avec ce fond, bords adoucis.
  python soustitres.py P05        -> _travail/edit/sans-st-P05.npz (images corrigées) + planche de contrôle
"""
import sys
from pathlib import Path

import cv2
import numpy as np

import b005_edit

ICI = Path(__file__).resolve().parent
BANDE = (790, 960)          # lignes où tombent les sous-titres (repère 720 x 1280), mesurées sur la source
REF_Y = (980, 1270)         # zone sous la bande, sans main, pour mesurer le tremblé de la caméra


def masque_texte(im):
    """Lettres blanches ou bleu-violet + leur contour noir épais, seulement dans la bande."""
    a = im.astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    blanc = (r > 205) & (g > 205) & (b > 205)
    bleu = (b > 150) & (b > r + 40) & (b > g + 30)
    m = np.zeros(im.shape[:2], np.uint8)
    y0, y1 = BANDE
    m[y0:y1] = (blanc | bleu)[y0:y1].astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    m = cv2.dilate(m, np.ones((15, 15), np.uint8))   # couvre le contour noir des lettres
    m[:y0] = 0; m[y1:] = 0
    return m > 0


def decalage(ref, im):
    y0, y1 = REF_Y
    a = cv2.cvtColor(ref[y0:y1], cv2.COLOR_RGB2GRAY).astype(np.float32)
    b = cv2.cvtColor(im[y0:y1], cv2.COLOR_RGB2GRAY).astype(np.float32)
    (dx, dy), _ = cv2.phaseCorrelate(a, b)
    return dx, dy


def deplacer(im, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(im, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def corriger(nom):
    a0, ims = b005_edit.images_morceau(nom)
    fr = [np.asarray(im.convert('RGB')) for im in ims]
    ref = fr[0]
    dec = [decalage(ref, f) for f in fr]
    # fond propre dans le repère de la 1re image : médiane des pixels non couverts
    y0, y1 = BANDE
    # mémoire du PC limitée (16/11 : 2 Go libres) : une image sur trois, médiane calculée par bandes de 120 colonnes
    pile, pmask = [], []
    for f, (dx, dy) in list(zip(fr, dec))[::3]:
        g = deplacer(f, -dx, -dy)
        m = deplacer(masque_texte(f).astype(np.uint8) * 255, -dx, -dy) > 127
        pile.append(g[y0 - 20:y1 + 20]); pmask.append(m[y0 - 20:y1 + 20])
    pile = np.stack(pile); pmask = np.stack(pmask)
    fond = np.zeros(pile.shape[1:], np.float32)
    for x in range(0, pile.shape[2], 120):
        bloc = pile[:, :, x:x + 120].astype(np.float32); bloc[pmask[:, :, x:x + 120]] = np.nan
        fond[:, x:x + 120] = np.nanmedian(bloc, axis=0)
    del pile
    trous = np.isnan(fond).any(axis=-1)
    print(f'{nom} : {len(fr)} images, tremblé max {max(abs(d[0]) for d in dec):.1f} / {max(abs(d[1]) for d in dec):.1f} px, '
          f'pixels jamais visibles : {int(trous.sum())}', flush=True)
    fond = np.nan_to_num(fond, nan=0).astype(np.uint8)
    if trous.any():
        fond = cv2.inpaint(fond, trous.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA)
    plaque = np.zeros_like(ref); plaque[y0 - 20:y1 + 20] = fond
    # 16/11 : au centre, les mots couvrent TOUJOURS la même zone (12 757 pixels jamais visibles) -> bande floue. Si Codex a
    # nettoyé une image du plan (_travail/cles/p05-plaque.png, recalée 1.0/0/0), c'est elle qui sert de fond (tremblé <= 0,3 px).
    propre = ICI / '_travail' / 'cles' / f'{nom.lower()}-plaque.png'
    if propre.exists():
        from PIL import Image
        plaque = np.asarray(Image.open(propre).convert('RGB').resize((ref.shape[1], ref.shape[0])))
        dec = [(dx - dec[-1][0], dy - dec[-1][1]) for dx, dy in dec]   # la plaque vient de la dernière image
        print('fond : plaque nettoyée par Codex', propre.name, flush=True)
    sortie = []
    for f, (dx, dy) in zip(fr, dec):
        m = masque_texte(f)
        p = deplacer(plaque, dx, dy)
        doux = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)[..., None]
        doux = np.clip(doux * 1.5, 0, 1)
        sortie.append((f * (1 - doux) + p * doux).astype(np.uint8))
    return a0, sortie


if __name__ == '__main__':
    nom = sys.argv[1]
    a0, out = corriger(nom)
    cible = b005_edit.E / f'sans-st-{nom}.npz'
    np.savez_compressed(cible, a0=a0, images=np.stack(out))
    from PIL import Image, ImageDraw
    pl = Image.new('RGB', (240 * 5, 427))
    for j, k in enumerate(np.linspace(0, len(out) - 1, 5).astype(int)):
        c = Image.fromarray(out[k]).resize((240, 427)); ImageDraw.Draw(c).text((4, 4), str(a0 + k), fill='yellow'); pl.paste(c, (j * 240, 0))
    pl.save(ICI / '_travail' / 'verif' / f'sans-st-{nom}.jpg', quality=85)
    print('écrit', cible)
