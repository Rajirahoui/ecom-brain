"""B008 (16/11 ~22h30) : chaque image = la VRAIE image du concurrent ; on n'y colle que ce qui doit changer.
Raji : « pourquoi tu ne copies pas les scènes à l'identique ? avant tu prenais toutes les images de la vidéo du concurrent ».
Méthode des créas 2 (fond_fixe, stabiliser) et 5 (coller.py), appliquée aux scènes de mains / d'ardoises :
1) notre rendu (Grok, main d'homme) est recalé sur la même image de la source (homographie SIFT + RANSAC, hors sous-titres) ;
2) masque = zones où les deux images diffèrent ET qui touchent le bord du cadre (la main et le bras entrent par un bord : la
   main d'homme du rendu ET la main de la dame dans la source) + les sous-titres de la source ;
3) image finale = image source partout, rendu recalé dans le masque (bords adoucis). L'ardoise, les dessins, le décor et la
   caméra restent exactement ceux de l'original ; seuls la main et les sous-titres changent. Gratuit, aucun appel réseau.
  python composer.py P12 P12b ...      -> _travail/edit/compo-<plan>.npz (+ planche _travail/verif/compo-<plan>.jpg)
  python composer.py P05 --sous-titres -> seulement les sous-titres retirés (plan sans personne)
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

sys.argv, _args = ['x'], sys.argv[1:]
import b008 as b

SIFT = cv2.SIFT_create(nfeatures=3000)
BANDE = (430, 860)   # lignes où peuvent se trouver les sous-titres (repère 720 x 1280)


def masque_sous_titres(S):
    """Lettres des sous-titres de la source (blanches ou bleues, cernées de noir) dans la bande, dilatées."""
    hsv = cv2.cvtColor(S, cv2.COLOR_RGB2HSV)
    blanc = (hsv[..., 2] > 200) & (hsv[..., 1] < 70)
    bleu = (hsv[..., 0] > 95) & (hsv[..., 0] < 135) & (hsv[..., 1] > 110) & (hsv[..., 2] > 110)
    noir = hsv[..., 2] < 45
    lettres = (blanc | bleu).astype(np.uint8)
    contour = cv2.dilate(noir.astype(np.uint8), np.ones((5, 5), np.uint8))
    m = lettres & contour                     # lettre ET cerne noir tout près = sous-titre (pas les tracés lumineux)
    m[:BANDE[0]] = 0; m[BANDE[1]:] = 0
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    garde = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] > 40: garde[lab == k] = 1
    if garde.sum() == 0: return garde
    ys, xs = np.nonzero(garde)                # une ligne de sous-titre : rectangle englobant, élargi
    m2 = np.zeros_like(garde); m2[max(0, ys.min() - 14):ys.max() + 15, max(0, xs.min() - 14):xs.max() + 15] = 1
    return m2


def recaler(S, G):
    gs = cv2.cvtColor(S, cv2.COLOR_RGB2GRAY); gg = cv2.cvtColor(G, cv2.COLOR_RGB2GRAY)
    m = np.full(gs.shape, 255, np.uint8); m[BANDE[0]:BANDE[1]] = 0
    k1, d1 = SIFT.detectAndCompute(gg, m); k2, d2 = SIFT.detectAndCompute(gs, m)
    if d1 is None or d2 is None or len(k1) < 20 or len(k2) < 20: return G, 0
    bf = cv2.BFMatcher(); bons = []
    for p in bf.knnMatch(d1, d2, k=2):
        if len(p) == 2 and p[0].distance < 0.75 * p[1].distance: bons.append(p[0])
    if len(bons) < 20: return G, 0
    a = np.float32([k1[x.queryIdx].pt for x in bons]); c = np.float32([k2[x.trainIdx].pt for x in bons])
    Hm, inl = cv2.findHomography(a, c, cv2.RANSAC, 3.0)
    if Hm is None or inl.sum() < 20: return G, 0
    return cv2.warpPerspective(G, Hm, (G.shape[1], G.shape[0]), borderMode=cv2.BORDER_REPLICATE), int(inl.sum())


def masque_mains(S, G2):
    d = np.abs(S.astype(np.int16) - G2.astype(np.int16)).sum(2)
    d = cv2.GaussianBlur(d.astype(np.float32), (7, 7), 0) > 70
    d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
    h, w = d.shape; garde = np.zeros_like(d)
    for k in range(1, n):
        x, y, ww, hh, aire = st[k]
        touche = x <= 3 or y <= 3 or x + ww >= w - 3 or y + hh >= h - 3
        if touche and aire > 1500: garde[lab == k] = 1      # bras et main entrent par un bord
    return cv2.dilate(garde, np.ones((17, 17), np.uint8))


def composer(pid, seulement_st=False):
    a, ours = getattr(b, '_images_plan_v4', b.images_plan)(pid)   # toujours notre rendu, jamais un collage déjà fait
    n = len(ours); src = b.images_source(range(a, a + n))
    out, stats = [], []
    for j in range(n):
        S = np.asarray(src[a + j].convert('RGB')); G = np.asarray(ours[j].convert('RGB'))
        G2, inl = recaler(S, G)
        M = masque_sous_titres(S)
        if not seulement_st: M = np.maximum(M, masque_mains(S, G2))
        Mf = cv2.GaussianBlur(M.astype(np.float32), (21, 21), 0)[..., None]
        R = (S.astype(np.float32) * (1 - Mf) + G2.astype(np.float32) * Mf).astype(np.uint8)
        out.append(R); stats.append((inl, float(M.mean())))
    cible = b.T / 'edit' / f'compo-{pid}.npz'
    np.savez_compressed(cible, a0=a, images=np.stack(out))
    idx = [round(k * (n - 1) / 5) for k in range(6)]
    TW, TH = 120, 213
    pl = Image.new('RGB', (TW * 6, TH * 3), 'white'); d = ImageDraw.Draw(pl)
    for c, k in enumerate(idx):
        pl.paste(src[a + k].resize((TW, TH)), (c * TW, 0)); pl.paste(ours[k].resize((TW, TH)), (c * TW, TH))
        pl.paste(Image.fromarray(out[k]).resize((TW, TH)), (c * TW, 2 * TH)); d.text((c * TW + 2, 2), str(a + k), fill='red')
    pl.save(b.VERIF / f'compo-{pid}.jpg', quality=85)
    print(f'{pid} : {n} images | recalage (points) min {min(s[0] for s in stats)} | masque moyen {np.mean([s[1] for s in stats]):.0%}'
          f' -> {cible.name}', flush=True)


if __name__ == '__main__':
    st = '--sous-titres' in _args
    for pid in [x for x in _args if not x.startswith('--')]: composer(pid, st)
