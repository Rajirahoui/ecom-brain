"""B005 (16/11), Raji : « quand tu remplaces les choses par autre chose ça n'écrit pas […] les écritures bougent ».
Cause mesurée : chaque clé (une par seconde) avait SON dessin refait par Codex ; d'une clé à l'autre, lettres et dessins
changent de forme, et Grok ou le fondu passe d'une version à l'autre -> ça ondule. Dans la source, l'ardoise de ces plans est
déjà écrite et ne bouge pas (seule la caméra bouge).
Correctif choisi par Raji (« Mixte ») pour les ardoises posées (P07, P08, P09) : le nouveau texte ou dessin est fait UNE seule
fois (une clé Codex de référence), puis collé sur CHAQUE image de la vraie vidéo en suivant l'ardoise : homographie mesurée sur
les tracés lumineux d'origine (ils sont sur le plan de l'ardoise). Hors de la zone du texte, ce sont les vrais pixels de la
source. Les sous-titres de la source sont rebouchés avec la clé Codex la plus proche (déjà sans sous-titres), recalée.
  python coller.py P09 619     -> _travail/edit/colle-P09.npz (images du plan) + planche _travail/verif/colle-P09.jpg
Gratuit (aucun crédit).
"""
import sys
from pathlib import Path

import av
import cv2
import numpy as np
from PIL import Image, ImageDraw

import b005
from soustitres import masque_texte

SIFT = cv2.SIFT_create(nfeatures=4000)
# images de travail sur disque (hors vault) : mémoire du PC trop juste pour 129 images en RAM
TMP = Path(r'C:/Users/redle/AppData/Local/Temp/claude/0b7b92acb4967c66/ce84658e-d764-4a58-a84c-5fc880a1b7e0/scratchpad/coller')


def lire_source(a, b):
    out = []
    with av.open(str(b005.SOURCE)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if i >= a: out.append(f.to_ndarray(format='rgb24'))
            if i >= b: break
    return out


def gris(im):
    return cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)


def homographie(ref, mref, im, mim=None):
    """H qui envoie les points de ref sur im, mesurée seulement sur les points de ref dans mref (même plan)."""
    k1, d1 = SIFT.detectAndCompute(gris(ref), mref.astype(np.uint8) * 255)
    k2, d2 = SIFT.detectAndCompute(gris(im), None if mim is None else mim.astype(np.uint8) * 255)
    if d1 is None or d2 is None or len(k1) < 8 or len(k2) < 8: return None, 0, 0.0
    bons = [m for m, n in cv2.BFMatcher().knnMatch(d1, d2, k=2) if m.distance < 0.75 * n.distance]
    if len(bons) < 8: return None, len(bons), 0.0
    p1 = np.float32([k1[m.queryIdx].pt for m in bons]); p2 = np.float32([k2[m.trainIdx].pt for m in bons])
    Hm, inl = cv2.findHomography(p1, p2, cv2.RANSAC, 3.0)
    if Hm is None: return None, 0, 0.0
    inl = inl.ravel().astype(bool)
    err = np.linalg.norm(cv2.perspectiveTransform(p1[inl][None], Hm)[0] - p2[inl], axis=1).mean()
    return Hm, int(inl.sum()), float(err)


def deformer(im, Hm, interp=cv2.INTER_LINEAR):
    return cv2.warpPerspective(im, Hm, (im.shape[1], im.shape[0]), flags=interp, borderMode=cv2.BORDER_REPLICATE)


def doux(m, r=4):
    return np.clip(cv2.GaussianBlur(m.astype(np.float32), (0, 0), r) * 1.6, 0, 1)[..., None]


# Contour de l'ardoise sur l'image de référence (relevé à la grille, repère 720 x 1280) : haut-gauche, haut-droit, bas-droit,
# bas-gauche. Sert à trouver les REFLETS de l'ancien texte dans le décor au-dessus de l'ardoise (P09 : « Click the basket »
# se reflète dans la vitre de l'appareil derrière) : on les efface, sinon on lit encore « th… bu » en anglais.
QUAD = {'P09': (619, [(58, 455), (625, 320), (680, 668), (180, 815)]),
        'P07': (491, [(48, 337), (705, 335), (708, 780), (45, 787)]),     # relevés à la grille le 16/11
        'P08': (541, [(12, 333), (712, 330), (712, 777), (12, 780)])}
REFLETS = {'P09'}   # P07 et P08 (pièce sombre) : pas de reflet de l'ancien texte relevé


def masque_reflets(f, quad_t):
    """Lettres jaunes au-dessus du bord haut de l'ardoise (reflets de l'ancien texte), hors ardoise."""
    a_ = f.astype(np.int16); r, g, b = a_[..., 0], a_[..., 1], a_[..., 2]
    jaune = (r > 100) & (g > 70) & (r - b > 45) & (g - b > 25)
    tl, tr = quad_t[0], quad_t[1]
    ys, xs = np.mgrid[0:f.shape[0], 0:f.shape[1]]
    pente = (tr[1] - tl[1]) / max(1e-6, (tr[0] - tl[0]))
    haut = ys < (tl[1] + pente * (xs - tl[0]) - 14)          # au-dessus de la droite du bord haut, avec marge
    plateau = np.zeros(f.shape[:2], np.uint8); cv2.fillConvexPoly(plateau, np.int32(quad_t), 1)
    m = jaune & haut & ~cv2.dilate(plateau, np.ones((31, 31), np.uint8)).astype(bool)
    return cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0


def reboucher_st(ims, ks, cle, a, Hb, quads):
    """Sous-titres : rebouchés avec les VRAIES images voisines du plan, recalées sur la TABLE (homographie de départ = mouvement
    de l'ardoise, affinée par ECC sur le bois sous l'ardoise, sous-titres exclus), là où leurs mots ne couvrent pas la même
    place ; le reste avec la clé la plus proche, couleur égalisée. 16/11 : la clé seule laissait un rectangle visible (bois plus
    net et plus sombre que la vidéo) ; SIFT ne trouvait pas assez de points sur ce bois flou."""
    n = len(ims); Hh, Wd = ims[0].shape[:2]
    # 16/11 : +5 px autour du masque, sinon le contour noir des lettres laissait un pointillé sombre au bord
    # 16/11 : masques compactés (1 bit par pixel), images sur disque (mémoire du PC ≈ 250 Mo libres)
    masques = [np.packbits(cv2.dilate(masque_texte(f).astype(np.uint8), np.ones((11, 11), np.uint8)) > 0) for f in ims]

    def M(i):
        return np.unpackbits(masques[i], count=Hh * Wd).reshape(Hh, Wd).astype(bool)
    # 16/11 : mémoire du PC très limitée (≈ 250 Mo libres) -> petites images en uint8, tables calculées à la demande
    petits = [cv2.GaussianBlur(cv2.resize(gris(f), (Wd // 2, Hh // 2)), (0, 0), 1) for f in ims]
    ys_, xs_ = np.mgrid[0:Hh, 0:Wd].astype(np.float32)

    def table(i):
        bl, br = quads[i][3], quads[i][2]
        r = ys_ >= bl[1] + (br[1] - bl[1]) / max(1e-6, br[0] - bl[0]) * (xs_ - bl[0]) + 20
        return r & ~(cv2.dilate(M(i).astype(np.uint8), np.ones((21, 21), np.uint8)) > 0)
    tables_petites = [cv2.resize(table(i).astype(np.uint8) * 255, (Wd // 2, Hh // 2), interpolation=cv2.INTER_NEAREST)
                      for i in range(n)]
    S2, S2i = np.diag([2., 2., 1.]), np.diag([.5, .5, 1.])
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5)
    stats = {'ecc': 0, 'echec': 0, 'rejet': 0}

    def W_vers(u, t):   # coordonnées de t -> coordonnées de u, sur le plan de la table
        W0 = Hb[u] @ np.linalg.inv(Hb[t]); W0 = W0 / W0[2, 2]
        w = (S2i @ W0 @ S2).astype(np.float32)
        try:
            _, w = cv2.findTransformECC(petits[t].astype(np.float32), petits[u].astype(np.float32), w, cv2.MOTION_HOMOGRAPHY,
                                        crit, tables_petites[t], 5)
            stats['ecc'] += 1
            return S2 @ w.astype(np.float64) @ S2i
        except cv2.error:
            stats['echec'] += 1
            return W0

    def tirer(im, W, interp=cv2.INTER_LINEAR, bord=cv2.BORDER_REPLICATE, val=0):
        return cv2.warpPerspective(im, W, (Wd, Hh), flags=interp | cv2.WARP_INVERSE_MAP, borderMode=bord, borderValue=val)

    trous_tot = 0
    for t in range(n):
        m = M(t)
        if not m.any(): continue
        ys = np.where(m.any(axis=1))[0]; y0, y1 = max(0, ys.min() - 8), min(Hh, ys.max() + 9)
        anneau = cv2.dilate(m.astype(np.uint8), np.ones((31, 31), np.uint8)).astype(bool) & ~m & table(t)
        pile = []
        for d in (3, -3, 6, -6, 9, -9, 12, -12, 15, -15, 18, -18):
            u = t + d
            if not 0 <= u < n: continue
            W = W_vers(u, t)
            g = tirer(ims[u], W)
            if anneau.any() and np.abs(g[anneau].astype(np.float32) - ims[t][anneau]).mean() > 14:   # recalage raté : on n'utilise pas
                stats['rejet'] += 1; continue
            mm = tirer(M(u).astype(np.uint8) * 255, W, cv2.INTER_NEAREST) > 0
            ok = tirer(np.full((Hh, Wd), 255, np.uint8), W, cv2.INTER_NEAREST, cv2.BORDER_CONSTANT, 0) > 250
            g = g[y0:y1].astype(np.float32); g[~ok[y0:y1] | mm[y0:y1]] = np.nan
            pile.append(g)
        fond = np.full((y1 - y0, Wd, 3), np.nan, np.float32)
        if pile:
            with np.errstate(all='ignore'):
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore'); fond = np.nanmedian(np.stack(pile), axis=0)
        trous = np.isnan(fond).any(axis=-1) & m[y0:y1]
        trous_tot += int(trous.sum())
        im = ims[t].astype(np.float32)
        if trous.any():   # repli : clé la plus proche recalée, couleur égalisée sur l'anneau autour des trous
            k = min(ks, key=lambda x: abs(x - (a + t)))
            pk = tirer(cle[k], W_vers(k - a, t) if k - a != t else np.eye(3))[y0:y1].astype(np.float32)
            pk = cv2.GaussianBlur(pk, (0, 0), 1.2)
            an = anneau[y0:y1]
            if an.any(): pk += (im[y0:y1][an].mean(axis=0) - pk[an].mean(axis=0))
            fond = np.where(np.isnan(fond), pk, fond)
        h = doux(m, 2)[y0:y1]
        im[y0:y1] = im[y0:y1] * (1 - h) + np.nan_to_num(fond) * h
        ims[t] = np.clip(im, 0, 255).astype(np.uint8)   # sur place : les masques des voisines sont déjà calculés
    print(f'sous-titres : recalages {stats}, pixels rebouchés par la clé (repli) = {trous_tot}', flush=True)
    return ims


def coller(pid, ref):
    _, a, b, *_ = b005.plan(pid)
    src = lire_source(a, b)
    ks = [k for k in b005.cles_plan(pid) if a <= k <= b]
    cle = {k: np.asarray(Image.open(b005.CLES / f'cle-{k:04d}.png').convert('RGB')) for k in ks}
    S, K = src[ref - a], cle[ref]
    y0, y1 = 760, 1000   # bande des sous-titres (mesurée 790-960) + marge
    # zone du texte dans l'image de référence : ce que Codex a changé (ancien texte effacé + nouveau texte), hors sous-titres
    diff = np.abs(S.astype(np.int16) - K.astype(np.int16)).max(axis=-1) > 40
    diff[y0:] = 0
    diff = cv2.morphologyEx(diff.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    zone = cv2.dilate(cv2.morphologyEx(diff, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), np.ones((21, 21), np.uint8)) > 0
    if pid in QUAD:   # 16/11 (P07, image 469) : Codex avait aussi changé un objet hors de l'ardoise -> barre blanche collée à droite
        plateau = np.zeros(zone.shape, np.uint8); cv2.fillConvexPoly(plateau, np.int32(QUAD[pid][1]), 1)
        zone &= cv2.dilate(plateau, np.ones((25, 25), np.uint8)).astype(bool)
    # points de suivi : les tracés lumineux d'origine de la référence (sur le plan de l'ardoise)
    suivi = cv2.dilate(diff, np.ones((9, 9), np.uint8)) > 0
    journal, quads, Hb = [], [], []
    TMP.mkdir(parents=True, exist_ok=True)
    out = np.lib.format.open_memmap(TMP / f'colle-{pid}.npy', mode='w+', dtype=np.uint8, shape=(len(src),) + S.shape)
    for i, f in enumerate(src):
        t = a + i
        Hm, n, err = (np.eye(3), 999, 0.0) if t == ref else homographie(S, suivi, f)
        journal.append((t, n, round(err, 2))); Hb.append(Hm)
        if Hm is None: raise SystemExit(f'{pid} image {t} : suivi perdu ({n} points)')
        z = deformer(zone.astype(np.uint8) * 255, Hm, cv2.INTER_NEAREST) > 127
        g = doux(z)
        im = np.clip(f * (1 - g) + deformer(K, Hm) * g, 0, 255).astype(np.uint8)
        if pid in QUAD:
            qref, q = QUAD[pid]
            if qref != ref: raise SystemExit(f'QUAD[{pid}] relevé sur {qref}, référence {ref}')
            q_t = cv2.perspectiveTransform(np.float32([q]), Hm)[0]; quads.append(q_t)
            mr = masque_reflets(im, q_t) if pid in REFLETS else None
            if mr is not None and mr.any(): im = cv2.inpaint(im, mr.astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)
        out[i] = im
        src[i] = None   # mémoire du PC limitée
    print(pid, 'suivi (image, points, écart px) :', journal[::8], flush=True)
    pires = sorted(journal, key=lambda x: x[1])[:5]
    print('moins de points :', pires, flush=True)
    return a, reboucher_st(out, ks, cle, a, Hb, quads)


if __name__ == '__main__':
    pid, ref = sys.argv[1], int(sys.argv[2])
    a0, out = coller(pid, ref)
    cible = b005.T / 'edit' / f'colle-{pid}.npz'
    np.savez_compressed(cible, a0=a0, images=out)
    idx = np.linspace(0, len(out) - 1, 8).astype(int)
    pl = Image.new('RGB', (240 * len(idx), 427))
    for j, k in enumerate(idx):
        c = Image.fromarray(out[k]).resize((240, 427)); ImageDraw.Draw(c).text((4, 4), str(a0 + k), fill='yellow'); pl.paste(c, (j * 240, 0))
    pl.save(b005.T / 'verif' / f'colle-{pid}.jpg', quality=88)
    print('écrit', cible)
