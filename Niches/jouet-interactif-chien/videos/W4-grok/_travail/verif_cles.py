"""Planche de contrôle des clés : par clé, image source | clé entière, zoom chien source | clé, bande de la pastille.
Mesures : % de blanc pur restant dans la pastille, pixels sombres type lettres.
Usage : python3 verif_cles.py <sortie.jpg> <id> <id> ..."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

out = sys.argv[1]; ids = [int(x) for x in sys.argv[2:]]
RH = 300  # hauteur d'une ligne
lignes = []
for i in ids:
    S = np.array(Image.open(f'../_source/frames-gif/{i:05d}.jpg').convert('RGB')).astype(float)
    K = np.array(Image.open(f'cles/cle-{i:05d}.png').convert('RGB')).astype(float)
    d = np.abs(S - K).mean(axis=2)
    m = ndi.binary_opening(d > 45, iterations=2); m[150:230, :] = False
    lab, n = ndi.label(m)
    if n:
        t = ndi.sum(m, lab, range(1, n + 1)); chien = lab == (int(np.argmax(t)) + 1)
        ys, xs = np.where(chien)
        cx, cy = (xs.min() + xs.max()) // 2, (ys.min() + ys.max()) // 2
        r = max(xs.max() - xs.min(), ys.max() - ys.min()) // 2 + 30
    else:
        cx, cy, r = 200, 400, 120
    box = (max(0, cx - r), max(0, cy - r), min(400, cx + r), min(711, cy + r))
    bande = K[150:232, 50:350]
    blanc = float(((bande.min(axis=2) > 235)).mean() * 100)
    lettres = int((bande.max(axis=2) < 50).sum())
    imS, imK = Image.fromarray(S.astype(np.uint8)), Image.fromarray(K.astype(np.uint8))
    L = Image.new('RGB', (169 * 2 + RH * 2 + 300 + 20, RH + 16), 'black'); dr = ImageDraw.Draw(L)
    L.paste(imS.resize((169, RH)), (0, 16)); L.paste(imK.resize((169, RH)), (169, 16))
    L.paste(imS.crop(box).resize((RH, RH)), (338, 16)); L.paste(imK.crop(box).resize((RH, RH)), (338 + RH, 16))
    L.paste(Image.fromarray(bande.astype(np.uint8)).resize((300, 82)), (338 + 2 * RH + 10, 16))
    dr.text((3, 1), f'{i}  blanc pastille {blanc:.1f}%  sombres {lettres}', fill='yellow')
    lignes.append(L)
P = Image.new('RGB', (lignes[0].width, sum(l.height for l in lignes)), 'black')
y = 0
for l in lignes:
    P.paste(l, (0, y)); y += l.height
P.save(out, quality=88)
