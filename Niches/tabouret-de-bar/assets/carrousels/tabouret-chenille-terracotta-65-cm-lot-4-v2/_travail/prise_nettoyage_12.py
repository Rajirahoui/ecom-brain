# Nettoie la prise de l'image 12 (PC, 18-11) : broche de terre en haut (x 226-230, y 453-459), deux trous (x 217-221 et 234-238,
# y 469-476), mais un point entre les trous, une marque en bas (6 h) et une encoche à droite (prise allemande, brief § 5).
# Point et marque du bas : teinte moyenne des voisins clairs de la même ligne. Encoche, prise dans l'ombre du creux : dégradé vertical.
# Même méthode que _travail/prise_nettoyage.py (image 1). Rien d'autre ne bouge.
# Usage : python -I _travail/prise_nettoyage_12.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float); L = a.mean(axis=2)
for x0, x1, y0, y1 in [(225, 230, 469, 476), (225, 230, 487, 494)]:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= 170]
        if voisins:
            c = np.mean(voisins, axis=0)
            for x in range(x0, x1 + 1):
                a[y, x] = c
for x0, x1, y0, y1 in [(241, 246, 469, 474)]:
    for x in range(x0, x1 + 1):
        haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
        for y in range(y0, y1 + 1):
            k = (y - y0 + 1) / (y1 - y0 + 2)
            a[y, x] = haut * (1 - k) + bas * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
