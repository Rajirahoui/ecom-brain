"""Créa 3 — femme (18/11 soir) : plans de MAINS SEULES remis en mains de femme, SANS IA.
Raji : « même les plans où on ne voit que ses mains, remets les mains de femme, t'as pas besoin de refaire de l'IA ».
Méthode de B008 (composer.py), sur la créa 3 :
- mode 'source' (S04, S05, S06) : la VRAIE image du concurrent (ses mains de femme), seuls les sous-titres sont bouchés avec
  notre version v3 recalée ;
- mode 'main' (S10, S11, S15) : la source montre le nu (S10-S11) et la fille (S15) que nous avons remplacés ; on garde donc
  notre v3 (dessin habillé, ado) et on n'y colle QUE la main de la dame : zones où source et v3 diffèrent, reliées au bord du
  cadre du côté où entre la main (ZONE_MAIN), hors sous-titres.
  python b003_mains_femme.py [S04 ...]   -> _travail/ziad-femme/mains/compo-<plan>.npz + planche de contrôle
"""
import sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_argv, sys.argv = sys.argv[1:], ['x']
import av, cv2, numpy as np
from PIL import Image, ImageDraw
import b003

SIFT = cv2.SIFT_create(nfeatures=3000)
BANDE = (430, 900)
V3 = ICI / 'B003-version-finale-v3.mp4'
OUT = b003.T / 'ziad-femme' / 'mains'
PLANS = {'S04': 'main_libre', 'S05': 'main_libre', 'S06': 'main_libre', 'S10': 'main', 'S11': 'main'}
# 'main' = filtre peau (protège le dessin nu de S10-S11) ; 'main_libre' = sans filtre (S04-S06, pas de nu : le filtre
# coupait les mains éclairées par l'ardoise et hachait la manche bleue de la main ajoutée par la v3).
# 18/11 : S04-S06 passés en 'main' : le sous-titre couvre TOUJOURS le bas de l'ardoise (même place sur tout le plan), aucune
# image voisine ne montre le dessous -> taches. On garde la v3 (sans sous-titres) et on n'y colle que la main de la dame.
# S15 retiré (18/11) : le rendu Grok de la v3 diffère trop de la source (cadrage, objets) -> collage en doubles images ;
# on garde la v3, dont la main a une manche bleu roi comme le pull de la femme.
# côté par lequel la main de la dame entre (x0, y0, x1, y1) en 720 x 1280 : la main collée ne sort jamais de cette zone
ZONE_MAIN = {'S10': (300, 0, 720, 900), 'S11': (0, 600, 720, 1280), 'S04': (330, 0, 720, 820),   # main qui dessine seulement ; en bas à gauche, la v3 (manche bleu roi = pull de la femme)
              'S05': (0, 0, 720, 1280), 'S06': (0, 0, 720, 1280)}


def lire(p, a, b):
    out = []
    with av.open(str(p)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if a <= i <= b: out.append(np.asarray(f.to_image().convert('RGB').resize((720, 1280))))
            if i > b: break
    return out


def masque_sous_titres(S):
    hsv = cv2.cvtColor(S, cv2.COLOR_RGB2HSV)
    blanc = (hsv[..., 2] > 200) & (hsv[..., 1] < 70)
    bleu = (hsv[..., 0] > 95) & (hsv[..., 0] < 135) & (hsv[..., 1] > 110) & (hsv[..., 2] > 110)
    noir = hsv[..., 2] < 45
    m = ((blanc | bleu).astype(np.uint8)) & cv2.dilate(noir.astype(np.uint8), np.ones((5, 5), np.uint8))
    m[:BANDE[0]] = 0; m[BANDE[1]:] = 0
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    g = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] > 40: g[lab == k] = 1
    if g.sum() == 0: return g
    ys, xs = np.nonzero(g)
    m2 = np.zeros_like(g); m2[max(0, ys.min() - 14):ys.max() + 15, max(0, xs.min() - 14):xs.max() + 15] = 1
    return m2


def recaler(S, G):
    gs = cv2.cvtColor(S, cv2.COLOR_RGB2GRAY); gg = cv2.cvtColor(G, cv2.COLOR_RGB2GRAY)
    m = np.full(gs.shape, 255, np.uint8); m[BANDE[0]:BANDE[1]] = 0
    k1, d1 = SIFT.detectAndCompute(gg, m); k2, d2 = SIFT.detectAndCompute(gs, m)
    if d1 is None or d2 is None or len(k1) < 20 or len(k2) < 20: return G
    bons = [p[0] for p in cv2.BFMatcher().knnMatch(d1, d2, k=2) if len(p) == 2 and p[0].distance < 0.75 * p[1].distance]
    if len(bons) < 20: return G
    Hm, inl = cv2.findHomography(np.float32([k1[x.queryIdx].pt for x in bons]), np.float32([k2[x.trainIdx].pt for x in bons]), cv2.RANSAC, 3.0)
    if Hm is None or inl.sum() < 20: return G
    return cv2.warpPerspective(G, Hm, (G.shape[1], G.shape[0]), borderMode=cv2.BORDER_REPLICATE)


def masque_main(S, G, zone):
    d = np.abs(S.astype(np.int16) - G.astype(np.int16)).sum(2)
    d = cv2.GaussianBlur(d.astype(np.float32), (7, 7), 0) > 70
    d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
    z = np.zeros_like(d); x0, y0, x1, y1 = zone; z[y0:y1, x0:x1] = 1; d &= z
    n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
    h, w = d.shape; g = np.zeros_like(d)
    for k in range(1, n):
        x, y, ww, hh, aire = st[k]
        if (x <= 3 or y <= 3 or x + ww >= w - 3 or y + hh >= h - 3) and aire > 1500: g[lab == k] = 1
    return cv2.dilate(g, np.ones((13, 13), np.uint8))


def lettres(S):
    """Sous-titre = dans son rectangle (masque_sous_titres), tout ce qui est blanc, bleu ou noir (lettres + cerne), dilaté."""
    R = masque_sous_titres(S)
    if R.sum() == 0: return R
    hsv = cv2.cvtColor(S, cv2.COLOR_RGB2HSV)
    blanc = (hsv[..., 2] > 170) & (hsv[..., 1] < 90)
    bleu = (hsv[..., 0] > 95) & (hsv[..., 0] < 140) & (hsv[..., 1] > 80) & (hsv[..., 2] > 80)
    noir = hsv[..., 2] < 60
    l = ((blanc | bleu | noir).astype(np.uint8)) & R
    return cv2.dilate(l, np.ones((7, 7), np.uint8)) & cv2.dilate(R, np.ones((5, 5), np.uint8))


def boucher(S, G, L):
    """Lettres remplacées par la v3 là où la v3 colle à la source autour ; sinon reconstruction (inpaint) depuis la source."""
    d = np.abs(S.astype(np.float32) - G.astype(np.float32)).sum(2) * (1 - L)
    w = cv2.GaussianBlur((1 - L).astype(np.float32), (0, 0), 9) + 1e-3
    dm = cv2.GaussianBlur(d, (0, 0), 9) / w
    fiable = (dm < 45).astype(np.uint8)
    inp = cv2.inpaint(S, L * 255, 5, cv2.INPAINT_TELEA)
    R = S.copy()
    use_g = (L == 1) & (fiable == 1); use_i = (L == 1) & (fiable == 0)
    R[use_g] = G[use_g]; R[use_i] = inp[use_i]
    Lf = cv2.GaussianBlur(L.astype(np.float32), (0, 0), 2)[..., None]
    return (S.astype(np.float32) * (1 - Lf) + R.astype(np.float32) * Lf).astype(np.uint8)


def peau(S, G2):
    """Pixels chauds de la source (peau de la main), jamais ce qui brille (tracés lumineux, dessin colorié)."""
    hsv = cv2.cvtColor(S, cv2.COLOR_RGB2HSV); hv = cv2.cvtColor(G2, cv2.COLOR_RGB2HSV)
    chaud = ((hsv[..., 0] <= 22) | (hsv[..., 0] >= 170)) & (hsv[..., 1] > 50) & (hsv[..., 2] > 60) & (hsv[..., 2] < 225)
    brille = (hsv[..., 2] >= 215) | (hv[..., 2] >= 215)
    m = (chaud & ~brille).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))


_feat = {}


def traits(i, S):
    if i not in _feat:
        g = cv2.cvtColor(S, cv2.COLOR_RGB2GRAY); m = np.full(g.shape, 255, np.uint8); m[BANDE[0]:BANDE[1]] = 0
        _feat[i] = SIFT.detectAndCompute(g, m)
    return _feat[i]


def homographie(i, Si, j, Sj):
    """Transformation qui amène l'image j sur l'image i (hors bande des sous-titres)."""
    k1, d1 = traits(j, Sj); k2, d2 = traits(i, Si)
    if d1 is None or d2 is None or len(k1) < 20 or len(k2) < 20: return None
    bons = [p[0] for p in cv2.BFMatcher().knnMatch(d1, d2, k=2) if len(p) == 2 and p[0].distance < 0.75 * p[1].distance]
    if len(bons) < 25: return None
    Hm, inl = cv2.findHomography(np.float32([k1[x.queryIdx].pt for x in bons]), np.float32([k2[x.trainIdx].pt for x in bons]), cv2.RANSAC, 3.0)
    return Hm if Hm is not None and inl.sum() >= 25 else None


def boucher_temporel(i, src, Ls, G2):
    """Pixels des lettres de l'image i pris dans les images voisines de la VRAIE vidéo (recalées), là où elles n'ont pas de
    lettres et où elles collent à l'image i autour du trou ; reste -> v3 si elle colle, sinon inpaint."""
    S = src[i]; L = Ls[i].astype(bool); R = S.copy(); reste = L.copy()
    if not L.any(): return S
    anneau = cv2.dilate(L.astype(np.uint8), np.ones((31, 31), np.uint8)).astype(bool) & ~L
    for dt in [d for k in range(1, 25) for d in (k, -k)]:
        j = i + dt
        if j < 0 or j >= len(src): continue
        Hm = homographie(i, S, j, src[j])
        if Hm is None: continue
        W = cv2.warpPerspective(src[j], Hm, (720, 1280), borderMode=cv2.BORDER_CONSTANT)
        Lw = cv2.warpPerspective(Ls[j].astype(np.uint8), Hm, (720, 1280), borderValue=1).astype(bool)
        dif = np.abs(W.astype(np.float32) - S.astype(np.float32)).sum(2)
        if dif[anneau & ~Lw].size and np.median(dif[anneau & ~Lw]) > 45: continue      # la scène a trop bougé
        loc = cv2.GaussianBlur(np.where(anneau & ~Lw, dif, 0), (0, 0), 7) / (cv2.GaussianBlur((anneau & ~Lw).astype(np.float32), (0, 0), 7) + 1e-3)
        ok = reste & ~Lw & (loc < 50) & (W.sum(2) > 0)
        R[ok] = W[ok]; reste &= ~ok
        if not reste.any(): break
    if reste.any():
        inp = cv2.inpaint(R, reste.astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA); R[reste] = inp[reste]
    Lf = cv2.GaussianBlur(L.astype(np.float32), (0, 0), 1.5)[..., None]
    return (S.astype(np.float32) * (1 - Lf) + R.astype(np.float32) * Lf).astype(np.uint8)


def composer(pid):
    _, a, b, *_ = b003.plan(pid)
    src, v3 = lire(b003.SOURCE, a, b), lire(V3, a, b)
    out = []
    for S, G in zip(src, v3):
        G2 = recaler(S, G)
        if PLANS[pid] == 'source':
            out.append(None)                            # rempli plus bas : lettres bouchées par les images voisines
        else:
            st = masque_sous_titres(S)
            M = masque_main(S, G2, ZONE_MAIN[pid]) * (peau(S, G2) if PLANS[pid] == 'main' else 1) * (1 - st)   # main de la dame seulement
            Mf = cv2.GaussianBlur(M.astype(np.float32), (0, 0), 3)[..., None]
            R = (G2.astype(np.float32) * (1 - Mf) + S.astype(np.float32) * Mf).astype(np.uint8)
            if False and PLANS[pid] == 'main_libre' and st.any():   # abandonné (18/11) : traînées sur le bord lumineux
                # zone du sous-titre : la vraie image, seules les lettres bouchées (v3 si elle colle, sinon reconstruction)
                Rf = cv2.GaussianBlur(st.astype(np.float32), (0, 0), 4)[..., None]
                R = (R.astype(np.float32) * (1 - Rf) + boucher(S, G2, lettres(S)).astype(np.float32) * Rf).astype(np.uint8)
            out.append(R)
    if PLANS[pid] == 'source':
        _feat.clear(); Ls = [lettres(S) for S in src]
        out = [boucher_temporel(i, src, Ls, None) for i in range(len(src))]
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / f'compo-{pid}.npz', a0=a, images=np.stack(out))
    idx = [round(k * (len(out) - 1) / 5) for k in range(6)]; TW, TH = 180, 320
    pl = Image.new('RGB', (TW * 6, TH * 3), 'white'); d = ImageDraw.Draw(pl)
    for c, k in enumerate(idx):
        for r, im in enumerate((src[k], v3[k], out[k])): pl.paste(Image.fromarray(im).resize((TW, TH)), (c * TW, r * TH))
        d.text((c * TW + 3, 3), str(a + k), fill='red')
    pl.save(OUT / f'controle-{pid}.jpg', quality=85)
    print(f'{pid} ({PLANS[pid]}) : {len(out)} images -> {OUT / f"compo-{pid}.npz"}', flush=True)


if __name__ == '__main__':
    for p in (_argv or list(PLANS)): composer(p)
