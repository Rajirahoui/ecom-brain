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


def nettoyer_decor(ims, haut=620, seuil=30):
    """Caméra fixe (vérifiée) : on efface du décor ce qui apparaît sans toucher le sujet (15/11 nuit, plan P12 décor sobre).
    fond = médiane temporelle ; zone traitée = le haut de l'image (y < haut, le décor) ; une tache qui diffère du fond et ne
    touche pas le bas de la zone (où le garçon est relié à son corps) est remplacée par le fond, bords adoucis.
    Le garçon n'est jamais découpé : ses pixels restent ceux de l'image."""
    fond = fond_propre(ims)
    out = []
    for im in ims:
        x = np.asarray(im, dtype=np.float32)
        d = (np.abs(x - fond).sum(2) > seuil).astype(np.uint8)
        d[haut:] = 0
        d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        n, lab, stats, _ = cv2.connectedComponentsWithStats(d, 8)
        sujet = set(np.unique(lab[haut - 6:haut])) - {0}            # taches reliées au bas de la zone = le garçon
        parasite = np.isin(lab, [i for i in range(1, n) if i not in sujet]).astype(np.float32)
        parasite = cv2.GaussianBlur(cv2.dilate(parasite, np.ones((15, 15), np.uint8)), (31, 31), 0)[..., None]
        out.append(Image.fromarray(np.clip(parasite * fond + (1 - parasite) * x, 0, 255).astype(np.uint8)))
    return out, fond


def nettoyer_decor_v2(ims, plaque, haut=640, seuil=34, marge=31):
    """v2 (15/11 nuit) : fond de remplacement = une clé propre (plaque) ; le garçon est repéré par rembg (u2net_human_seg)
    et JAMAIS modifié (ses pixels + une marge restent ceux de l'image) ; dans le haut de l'image, tout ce qui diffère de la
    plaque hors du garçon est remplacé par la plaque, bords adoucis."""
    from rembg import new_session, remove
    sess = new_session('u2net_human_seg')
    P = np.asarray(plaque, dtype=np.float32)
    out = []
    for im in ims:
        x = np.asarray(im, dtype=np.float32)
        gars = (np.asarray(remove(im, session=sess, only_mask=True), dtype=np.float32) > 40).astype(np.uint8)
        gars = cv2.dilate(gars, np.ones((marge, marge), np.uint8))
        d = (np.abs(x - P).sum(2) > seuil).astype(np.uint8)
        d[haut:] = 0; d[gars > 0] = 0
        d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        d = cv2.dilate(d, np.ones((11, 11), np.uint8)); d[gars > 0] = 0
        m = cv2.GaussianBlur(d.astype(np.float32), (25, 25), 0)[..., None]
        out.append(Image.fromarray(np.clip(m * P + (1 - m) * x, 0, 255).astype(np.uint8)))
    return out


def nettoyer_decor_v3(ims, haut=640, seuil=34, marge=31):
    """v3 (15/11 nuit) : la plaque de la v2 contenait le garçon (doubles têtes). Ici la plaque est SANS garçon : médiane, sur
    toutes les images, des seuls pixels où rembg ne voit pas le garçon (trous bouchés par inpaint). Puis comme la v2 : le
    garçon (repéré par rembg + marge) n'est jamais modifié ; dans le haut, ce qui diffère de la plaque hors garçon est remplacé."""
    from rembg import new_session, remove
    sess = new_session('u2net_human_seg')
    X = [np.asarray(im, dtype=np.float32) for im in ims]
    G = [(np.asarray(remove(im, session=sess, only_mask=True), dtype=np.float32) > 40).astype(np.uint8) for im in ims]
    Gd = [cv2.dilate(g, np.ones((marge, marge), np.uint8)) for g in G]
    pile = np.stack(X, 0); libre = np.stack([g == 0 for g in Gd], 0)
    H, W = X[0].shape[:2]
    P = np.zeros((H, W, 3), np.float32); trou = np.zeros((H, W), np.uint8)
    for y in range(0, H, 64):
        blk, ok = pile[:, y:y + 64], libre[:, y:y + 64]
        med = np.nanmedian(np.where(ok[..., None], blk, np.nan), axis=0)
        trou[y:y + 64] = np.isnan(med[..., 0]).astype(np.uint8); P[y:y + 64] = np.nan_to_num(med)
    P = cv2.inpaint(P.astype(np.uint8), trou * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
    out = []
    for x, gd in zip(X, Gd):
        d = (np.abs(x - P).sum(2) > seuil).astype(np.uint8)
        d[haut:] = 0; d[gd > 0] = 0
        d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        d = cv2.dilate(d, np.ones((11, 11), np.uint8)); d[gd > 0] = 0
        m = cv2.GaussianBlur(d.astype(np.float32), (25, 25), 0)[..., None]
        out.append(Image.fromarray(np.clip(m * P + (1 - m) * x, 0, 255).astype(np.uint8)))
    return out, Image.fromarray(P.astype(np.uint8))


def nettoyer_decor_v4(ims, plaque, haut=640, seuil=34, marge=31):
    """v4 (15/11 nuit) : plaque = clé modèle propre, mais on n'y prend JAMAIS la zone où le garçon figure sur la plaque
    (sinon double tête, v2). Zone corrigée = haut de l'image, hors garçon de l'image courante, hors garçon de la plaque."""
    from rembg import new_session, remove
    sess = new_session('u2net_human_seg')
    P = np.asarray(plaque, dtype=np.float32)
    gp = cv2.dilate((np.asarray(remove(plaque, session=sess, only_mask=True)) > 40).astype(np.uint8), np.ones((61, 61), np.uint8))
    out = []
    for im in ims:
        x = np.asarray(im, dtype=np.float32)
        g = cv2.dilate((np.asarray(remove(im, session=sess, only_mask=True)) > 40).astype(np.uint8), np.ones((marge, marge), np.uint8))
        d = (np.abs(x - P).sum(2) > seuil).astype(np.uint8)
        d[haut:] = 0; d[(g > 0) | (gp > 0)] = 0
        d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        d = cv2.dilate(d, np.ones((11, 11), np.uint8)); d[(g > 0) | (gp > 0)] = 0
        m = cv2.GaussianBlur(d.astype(np.float32), (25, 25), 0)[..., None]
        out.append(Image.fromarray(np.clip(m * P + (1 - m) * x, 0, 255).astype(np.uint8)))
    return out
