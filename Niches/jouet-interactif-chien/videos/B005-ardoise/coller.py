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

import av
import cv2
import numpy as np
from PIL import Image, ImageDraw

import b005
from soustitres import masque_texte

SIFT = cv2.SIFT_create(nfeatures=4000)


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
QUAD = {'P09': (619, [(58, 455), (625, 320), (680, 668), (180, 815)])}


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


def reboucher_st(ims, ks, cle, a, quads=None):
    """Sous-titres : rebouchés avec les VRAIES images voisines (même plan, recalées sur la table) là où leurs mots ne couvrent
    pas la même place ; le reste (rare) avec la clé la plus proche, couleur égalisée. 16/11 : la clé seule laissait un
    rectangle visible (grain du bois plus net et plus sombre que la vidéo)."""
    n = len(ims)
    masques = [masque_texte(f) for f in ims]
    feats = []
    for f, m in zip(ims, masques):
        r = np.zeros(m.shape, np.uint8); r[600:] = 255
        if quads is not None:   # 16/11 : points pris SEULEMENT sur la table, sous le bord bas de l'ardoise (sinon le recalage
            bl, br = quads[len(feats)][3], quads[len(feats)][2]   # suit l'ardoise et le bois se décale : couture visible)
            ys_, xs_ = np.mgrid[0:m.shape[0], 0:m.shape[1]]
            r[ys_ < (bl[1] + (br[1] - bl[1]) / max(1e-6, br[0] - bl[0]) * (xs_ - bl[0]) + 20)] = 0
        r[cv2.dilate(m.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0] = 0
        feats.append(SIFT.detectAndCompute(gris(f), r))
    bf = cv2.BFMatcher()

    def H_entre(i, j):
        (k1, d1), (k2, d2) = feats[i], feats[j]
        if d1 is None or d2 is None or len(k1) < 8 or len(k2) < 8: return None
        bons = [m for m, n_ in bf.knnMatch(d1, d2, k=2) if m.distance < 0.75 * n_.distance]
        if len(bons) < 12: return None
        p1 = np.float32([k1[m.queryIdx].pt for m in bons]); p2 = np.float32([k2[m.trainIdx].pt for m in bons])
        Hm, inl = cv2.findHomography(p1, p2, cv2.RANSAC, 1.5)
        return Hm if Hm is not None and inl.sum() >= 12 else None

    out, trous_tot = [], 0
    for t in range(n):
        m = masques[t]
        if not m.any(): out.append(ims[t]); continue
        ys = np.where(m.any(axis=1))[0]; y0, y1 = max(0, ys.min() - 8), min(m.shape[0], ys.max() + 9)
        pile = []
        for d in (3, -3, 6, -6, 9, -9, 12, -12, 15, -15, 18, -18):
            u = t + d
            if not 0 <= u < n: continue
            Hm = H_entre(u, t)
            if Hm is None: continue
            g = cv2.warpPerspective(ims[u], Hm, (m.shape[1], m.shape[0]), flags=cv2.INTER_LINEAR)[y0:y1].astype(np.float32)
            mm = cv2.warpPerspective(masques[u].astype(np.uint8) * 255, Hm, (m.shape[1], m.shape[0]), flags=cv2.INTER_NEAREST)[y0:y1] > 0
            ok = cv2.warpPerspective(np.full(m.shape, 255, np.uint8), Hm, (m.shape[1], m.shape[0]), flags=cv2.INTER_NEAREST,
                                     borderMode=cv2.BORDER_CONSTANT, borderValue=0)[y0:y1] > 250
            g[~ok | mm] = np.nan
            pile.append(g)
        fond = np.nanmedian(np.stack(pile), axis=0) if pile else np.full((y1 - y0, m.shape[1], 3), np.nan, np.float32)
        trous = np.isnan(fond).any(axis=-1) & m[y0:y1]
        trous_tot += int(trous.sum())
        im = ims[t].astype(np.float32)
        if trous.any():   # repli : clé la plus proche recalée, couleur égalisée sur l'anneau autour des trous
            k = min(ks, key=lambda x: abs(x - (a + t)))
            Hs = H_entre(k - a, t) if k - a != t else np.eye(3)
            pk = cv2.warpPerspective(cle[k], Hs if Hs is not None else np.eye(3), (m.shape[1], m.shape[0]))[y0:y1].astype(np.float32)
            pk = cv2.GaussianBlur(pk, (0, 0), 1.2)
            anneau = cv2.dilate(m[y0:y1].astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool) & ~m[y0:y1]
            pk += (im[y0:y1][anneau].mean(axis=0) - pk[anneau].mean(axis=0))
            fond = np.where(np.isnan(fond), pk, fond)
        h = doux(m, 2)[y0:y1]
        im[y0:y1] = im[y0:y1] * (1 - h) + np.nan_to_num(fond) * h
        out.append(np.clip(im, 0, 255).astype(np.uint8))
    print(f'sous-titres : pixels rebouchés par la clé (repli) = {trous_tot}', flush=True)
    return out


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
    # points de suivi : les tracés lumineux d'origine de la référence (sur le plan de l'ardoise)
    suivi = cv2.dilate(diff, np.ones((9, 9), np.uint8)) > 0
    out, journal, quads = [], [], []
    for i, f in enumerate(src):
        t = a + i
        Hm, n, err = (np.eye(3), 999, 0.0) if t == ref else homographie(S, suivi, f)
        journal.append((t, n, round(err, 2)))
        if Hm is None: raise SystemExit(f'{pid} image {t} : suivi perdu ({n} points)')
        z = deformer(zone.astype(np.uint8) * 255, Hm, cv2.INTER_NEAREST) > 127
        g = doux(z)
        im = np.clip(f * (1 - g) + deformer(K, Hm) * g, 0, 255).astype(np.uint8)
        if pid in QUAD:
            qref, q = QUAD[pid]
            if qref != ref: raise SystemExit(f'QUAD[{pid}] relevé sur {qref}, référence {ref}')
            q_t = cv2.perspectiveTransform(np.float32([q]), Hm)[0]; quads.append(q_t)
            mr = masque_reflets(im, q_t)
            if mr.any(): im = cv2.inpaint(im, mr.astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)
        out.append(im)
        src[i] = None   # mémoire du PC limitée
    print(pid, 'suivi (image, points, écart px) :', journal[::8], flush=True)
    pires = sorted(journal, key=lambda x: x[1])[:5]
    print('moins de points :', pires, flush=True)
    return a, reboucher_st(out, ks, cle, a, quads if len(quads) == len(out) else None)


if __name__ == '__main__':
    pid, ref = sys.argv[1], int(sys.argv[2])
    a0, out = coller(pid, ref)
    cible = b005.T / 'edit' / f'colle-{pid}.npz'
    np.savez_compressed(cible, a0=a0, images=np.stack(out))
    idx = np.linspace(0, len(out) - 1, 8).astype(int)
    pl = Image.new('RGB', (240 * len(idx), 427))
    for j, k in enumerate(idx):
        c = Image.fromarray(out[k]).resize((240, 427)); ImageDraw.Draw(c).text((4, 4), str(a0 + k), fill='yellow'); pl.paste(c, (j * 240, 0))
    pl.save(b005.T / 'verif' / f'colle-{pid}.jpg', quality=88)
    print('écrit', cible)
