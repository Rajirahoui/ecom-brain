# Nettoie la prise de l'image 1 (1er essai, PC, 18-11) : broche de terre en haut (x 696-701, y 186-189), deux trous côte à côte
# (x 687-693 et 704-709, y 199-204), mais un point entre les trous, une marque en bas (6 h) et une encoche à droite, qui en font
# une prise allemande (brief § 5). Point et marque du bas : teinte moyenne des voisins clairs de la même ligne. Encoche, dans
# l'ombre du creux : dégradé vertical. Méthode de ../../tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/prise_nettoyage.py.
# Usage : python -I _travail/prise_nettoyage.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float); L = a.mean(axis=2)
for x0, x1, y0, y1 in [(695, 702, 199, 205), (696, 701, 215, 219)]:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= 170]
        if voisins:
            c = np.mean(voisins, axis=0)
            for x in range(x0, x1 + 1):
                a[y, x] = c
for x0, x1, y0, y1 in [(713, 716, 200, 203)]:
    for x in range(x0, x1 + 1):
        haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
        for y in range(y0, y1 + 1):
            k = (y - y0 + 1) / (y1 - y0 + 2)
            a[y, x] = haut * (1 - k) + bas * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
