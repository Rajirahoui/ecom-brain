"""Plans de MAINS SEULES : l'homme -> les vraies mains de la dame du concurrent, SANS IA (Raji 18/11 : « même les plans où on ne voit
que ses mains, remets les mains de femme, t'as pas besoin de refaire de l'IA »). Version générique de B003-ardoise/b003_mains_femme.py.
Base = notre vidéo validée (sans sous-titres) ; on y colle la main de la dame prise dans la source : zones où source et base
diffèrent, reliées au bord du cadre, hors sous-titres. Mode 'main' = + filtre peau (protège un dessin nu habillé chez nous) ;
'main_libre' = sans filtre (mains éclairées par l'ardoise).
  python mains_femme.py B004 P02 P04 ... [--peau P21 ...]   -> B00N-ardoise/_travail/femme/mains/compo-<plan>.npz + controle-<plan>.jpg
"""
import sys
from pathlib import Path
VID = Path(__file__).resolve().parents[1]
_argv, sys.argv = sys.argv[1:], ['x']
CREA = _argv[0]
sys.path.insert(0, str(VID / f'{CREA}-ardoise')); sys.path.insert(0, str(VID / 'B003-ardoise')); sys.path.insert(0, str(VID / 'B002-ardoise'))
import importlib, av, cv2, numpy as np
from PIL import Image, ImageDraw
M = importlib.import_module(CREA.lower())
BASE = VID / f'{CREA}-ardoise' / f'{CREA}-version-finale.mp4'
OUT = M.T / 'femme' / 'mains'
BANDE = (430, 1150)   # 19/11 : créa 6, sous-titres jusque vers y 1090 (P14)
ZONE_TOUT = (0, 0, 720, 1280)


def lire(p, a, b):
    out = []
    with av.open(str(p)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if a <= i <= b: out.append(np.asarray(f.to_image().convert('RGB').resize((720, 1280))))
            if i > b: break
    return out


SIFT = cv2.SIFT_create(nfeatures=3000)


def masque_sous_titres(S):
    """19/11 : ligne de sous-titre = bande horizontale où lettres claires (blanc, jaune, bleu) et cerne noir alternent très
    souvent (le texte), jamais les bords lumineux de l'ardoise ni la bande LED. Rend un rectangle (la ligne), ou vide."""
    hsv = cv2.cvtColor(S, cv2.COLOR_RGB2HSV); H_, Sa, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    clair = (V > 160) & ((Sa < 90) | ((H_ >= 18) & (H_ <= 38) & (Sa > 60)) | ((H_ > 95) & (H_ < 140) & (Sa > 80)))
    noir = V < 80
    c, n = clair.astype(np.int8), noir.astype(np.int8)
    trans = np.zeros(S.shape[:2], np.uint8)
    for d in (1, 2, 3):   # clair puis noir (ou l'inverse) à 1-3 px : un bord de lettre cernée
        trans[:, :-d] |= ((c[:, :-d] & n[:, d:]) | (n[:, :-d] & c[:, d:])).astype(np.uint8)
    trans[:BANDE[0]] = 0; trans[BANDE[1]:] = 0
    lignes = trans.sum(1).astype(np.float32)
    lignes = np.convolve(lignes, np.ones(9) / 9, mode='same')
    if lignes.max() < 12: return np.zeros(S.shape[:2], np.uint8)
    y = int(lignes.argmax()); seuil = 0.35 * lignes.max()
    y0 = y
    while y0 > BANDE[0] and lignes[y0 - 1] > seuil: y0 -= 1
    y1 = y
    while y1 < BANDE[1] - 1 and lignes[y1 + 1] > seuil: y1 += 1
    if not 14 <= y1 - y0 <= 110: return np.zeros(S.shape[:2], np.uint8)
    cols = trans[y0:y1 + 1].sum(0)
    xs = np.nonzero(cols > 0)[0]
    if len(xs) < 20: return np.zeros(S.shape[:2], np.uint8)
    # colonnes : on garde le bloc continu principal (trous de moins de 40 px = espaces entre mots)
    groupes, debut, prec = [], xs[0], xs[0]
    for x in xs[1:]:
        if x - prec > 40: groupes.append((debut, prec)); debut = x
        prec = x
    groupes.append((debut, prec))
    x0, x1 = max(groupes, key=lambda g: cols[g[0]:g[1] + 1].sum())
    m = np.zeros(S.shape[:2], np.uint8)
    m[max(0, y0 - 10):y1 + 11, max(0, x0 - 12):x1 + 13] = 1
    return m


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
    jaune = (hsv[..., 0] >= 18) & (hsv[..., 0] <= 38) & (hsv[..., 1] > 90) & (hsv[..., 2] > 170)
    noir = hsv[..., 2] < 60
    l = ((blanc | bleu | jaune | noir).astype(np.uint8)) & R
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


def boucher_bande(S, G2, st):
    """Dans la bande du sous-titre : lettres = clair / noir / tout ce qui tranche sur le fond local (lettres + cerne + ombre),
    dilatées ; remplies par notre version là où elle colle à la source autour, sinon reconstruites (petits trous)."""
    hsv = cv2.cvtColor(S, cv2.COLOR_RGB2HSV); V, Sa, H_ = hsv[..., 2], hsv[..., 1], hsv[..., 0]
    clair = (V > 150) & ((Sa < 100) | ((H_ >= 15) & (H_ <= 40)) | ((H_ > 95) & (H_ < 140) & (Sa > 80)))
    noir = V < 85
    fond = cv2.medianBlur(S, 31)
    tranche = np.abs(S.astype(np.int16) - fond.astype(np.int16)).sum(2) > 90
    L = ((clair | noir | tranche) & (st > 0)).astype(np.uint8)
    L = cv2.dilate(L, np.ones((7, 7), np.uint8)) & cv2.dilate(st, np.ones((9, 9), np.uint8))
    R = boucher(S, G2, L)
    # restes sombres des cernes (points noirs) : sombres ici mais pas dans notre version -> reconstruits
    vr = cv2.cvtColor(R, cv2.COLOR_RGB2HSV)[..., 2]; vg = cv2.cvtColor(G2, cv2.COLOR_RGB2HSV)[..., 2]
    reste = ((vr < 75) & (vg > 95) & (cv2.dilate(st, np.ones((15, 15), np.uint8)) > 0)).astype(np.uint8)
    if reste.any():
        reste = cv2.dilate(reste, np.ones((5, 5), np.uint8))
        inp = cv2.inpaint(R, reste * 255, 5, cv2.INPAINT_TELEA); R[reste > 0] = inp[reste > 0]
    return R


def composer(pid, mode):
    _, a, b, *_ = M.plan(pid)
    src, base = lire(M.SOURCE, a, b), lire(BASE, a, b)
    out = []
    for S, G in zip(src, base):
        G2 = recaler(S, G); st = masque_sous_titres(S)
        if mode == 'source':   # 19/11 : vraie image partout (main de femme entière) ; dans la bande, seules les lettres bouchées
            out.append(boucher_bande(S, G2, st) if st.any() else S); continue
        Mk = masque_main(S, G2, ZONE_TOUT) * (peau(S, G2) if mode == 'main' else 1) * (1 - st)
        Mf = cv2.GaussianBlur(Mk.astype(np.float32), (0, 0), 3)[..., None]
        out.append((G2.astype(np.float32) * (1 - Mf) + S.astype(np.float32) * Mf).astype(np.uint8))
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / f'compo-{pid}.npz', a0=a, images=np.stack(out))
    idx = [round(k * (len(out) - 1) / 5) for k in range(6)]; TW, TH = 180, 320
    pl = Image.new('RGB', (TW * 6, TH * 3), 'white'); d = ImageDraw.Draw(pl)
    for c, k in enumerate(idx):
        for r, im in enumerate((src[k], base[k], out[k])): pl.paste(Image.fromarray(im).resize((TW, TH)), (c * TW, r * TH))
        d.text((c * TW + 3, 3), str(a + k), fill='red')
    pl.save(OUT / f'controle-{pid}.jpg', quality=85)
    print(f'{CREA} {pid} ({mode}) : {len(out)} images', flush=True)


if __name__ == '__main__':
    args = _argv[1:]
    mode_defaut = 'source' if '--source' in args else 'main_libre'
    args = [a for a in args if a != '--source']
    peau_plans = set(args[args.index('--peau') + 1:]) if '--peau' in args else set()
    plans = [x for x in (args[:args.index('--peau')] if '--peau' in args else args)] + sorted(peau_plans)
    for p in plans: composer(p, 'main' if p in peau_plans else mode_defaut)
