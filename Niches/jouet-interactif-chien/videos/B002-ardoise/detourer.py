"""Garçon détouré (rembg) posé sur un fond fixe (15/11), plan P12.
- Mouvements du garçon : version au décor d'origine (clips/P12-plan-e1.mp4), sans zoom (ardoise à 1,00 tout le plan).
- Fond : mur clair + tapis vides, fabriqués à partir de la version à mur uni (clips/P12-plan.mp4) : médiane des pixels où
  le garçon n'est pas, trous restants bouchés (inpaint). Ce fond ne bouge jamais : plus d'objet qui tombe derrière.
- Bande du bas (ardoise, doigt flou) : toujours celle de la version e1.
Gratuit (modèle u2net_human_seg en local)."""
import pickle
import numpy as np
import cv2
from PIL import Image
from rembg import new_session, remove
import b002, grok_plan, interp
import av

BAS = 880   # à partir de cette ligne : ardoise, tapis du premier plan, doigt flou -> image e1 telle quelle


def charger(p, n):
    with av.open(str(p)) as c:
        imgs = [np.asarray(f.to_image().convert('RGB').resize((b002.W, b002.H)), dtype=np.float32) for f in c.decode(video=0)]
    out = []
    for i in range(n):
        x = i * (len(imgs) - 1) / (n - 1); j = int(x); f = x - j
        im = imgs[j] if f == 0 or j + 1 >= len(imgs) else interp.intermediaire(imgs[j], imgs[j + 1], f)
        out.append(np.clip(im, 0, 255).astype(np.uint8))
    return out


def masques(ims, sess):
    return [np.asarray(remove(Image.fromarray(im), session=sess, only_mask=True), dtype=np.float32) / 255 for im in ims]


def main():
    n = 148
    sess = new_session('u2net_human_seg')
    gars = charger(b002.CLIPS / 'P12-plan-e1.mp4', n)
    neutre = charger(b002.CLIPS / 'P12-plan.mp4', n)
    mg, mn = masques(gars, sess), masques(neutre, sess)
    # fond vide : médiane des pixels « hors garçon » de la version neutre
    pile = np.stack(neutre, 0).astype(np.float32); libre = np.stack([(m < 0.1) for m in mn], 0)
    fond = np.zeros(pile.shape[1:], np.float32); trou = np.zeros(pile.shape[1:3], np.uint8)
    for y in range(0, b002.H, 64):
        blk = pile[:, y:y + 64]; ok = libre[:, y:y + 64]
        cnt = ok.sum(0)
        med = np.where(cnt[..., None] > 0, np.nanmedian(np.where(ok[..., None], blk, np.nan), axis=0), 0)
        fond[y:y + 64] = np.nan_to_num(med); trou[y:y + 64] = (cnt == 0).astype(np.uint8)
    fond = cv2.inpaint(fond.astype(np.uint8), trou * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
    out = []
    for im, m in zip(gars, mg):
        b = (m > 0.5).astype(np.uint8); b[BAS:] = 1          # le garçon touche le bas (tapis, ardoise)
        nlab, lab, stats, _ = cv2.connectedComponentsWithStats(b, 8)
        garde = set(np.unique(lab[BAS:])) - {0}              # seules les formes reliées au bas : plus de bouts d'armoire isolés
        b = np.isin(lab, list(garde)).astype(np.float32)
        mm = cv2.GaussianBlur(cv2.dilate(b, np.ones((5, 5), np.uint8)), (15, 15), 0)
        mm[BAS:] = 1.0
        mm[BAS - 30:BAS] = np.maximum(mm[BAS - 30:BAS], np.linspace(0, 1, 30)[:, None])   # raccord doux avec la bande du bas
        x = im.astype(np.float32)
        out.append(Image.fromarray(np.clip(mm[..., None] * x + (1 - mm[..., None]) * fond, 0, 255).astype(np.uint8)))
    Image.fromarray(fond.astype(np.uint8)).save(str(b002.T / 'verif' / 'P12-fond-vide.jpg'), quality=88)
    pickle.dump(out, open(str(b002.T / 'p12_detoure.pkl'), 'wb'))
    print('ok', len(out), 'images')


if __name__ == '__main__':
    main()
