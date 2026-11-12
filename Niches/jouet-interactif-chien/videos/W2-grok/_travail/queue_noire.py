"""Images 82-88 : bout de queue crème (clés Codex 82/86) repeint en noir, comme à partir de 89.
Pixels clairs peu saturés, au-dessus de la ligne du tapis, collés au corps noir du chien."""
import sys, numpy as np, os
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
DOSSIER = sys.argv[1]; SORTIE = sys.argv[2]; os.makedirs(SORTIE, exist_ok=True)
planche = []
for k in range(82, 89):
    im = np.array(Image.open(f'{DOSSIER}/{k:05d}.png').convert('RGB')).astype(float)
    lum = im.mean(axis=2); sat = im.max(axis=2) - im.min(axis=2)
    zone = np.zeros(lum.shape, bool); zone[150:300, 60:340] = True
    noir = (lum < 50) & zone
    lab, n = ndi.label(noir); 
    if n == 0: continue
    t = ndi.sum(noir, lab, range(1, n + 1)); chien = lab == (int(np.argmax(t)) + 1)
    ys, xs = np.where(chien)
    # ligne du tapis : 1re ligne sous le chien où la colonne devient claire en majorité
    pres = ndi.binary_dilation(chien, iterations=7) & ~chien
    clair = (lum > 115) & (sat < 45) & pres
    # au-dessus du dos seulement (la queue dépasse vers le haut), jamais sur le tapis
    haut = np.zeros_like(clair); haut[:int(np.percentile(ys, 45)), :] = True
    m = clair & haut
    lab2, n2 = ndi.label(m)
    garde = np.zeros_like(m)
    for j in range(1, n2 + 1):
        c = lab2 == j
        if 2 <= c.sum() <= 60: garde |= c
    alpha = np.clip(ndi.gaussian_filter(ndi.binary_dilation(garde, iterations=1).astype(float), 0.7) * 1.6, 0, 1)
    cible = np.array([30, 27, 30], float)
    out = im * (1 - alpha[..., None]) + cible * alpha[..., None]
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(f'{SORTIE}/{k:05d}.png')
    print(k, 'pixels repeints', int(garde.sum()))
    cx, cy = int(xs.mean()), int(ys.mean())
    box = (cx - 50, cy - 50, cx + 50, cy + 50)
    planche.append((k, Image.fromarray(im.astype(np.uint8)).crop(box), Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).crop(box)))
T = 200
S = Image.new('RGB', (T * len(planche), 2 * T + 14), 'black'); d = ImageDraw.Draw(S)
for i, (k, a, b) in enumerate(planche):
    S.paste(a.resize((T, T), Image.NEAREST), (i * T, 14)); S.paste(b.resize((T, T), Image.NEAREST), (i * T, 14 + T)); d.text((i * T + 3, 1), f'{k} avant / apres', fill='yellow')
S.save(f'{SORTIE}/planche-queue.jpg', quality=92)
