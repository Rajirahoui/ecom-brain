# Nettoie la prise de l'image 1 (1er essai, PC, 18-11) : broche de terre en haut (x 832-834, y 123-126), deux trous
# (x 822-827 et 838-843, y 136-141), mais un point entre les trous, une marque en bas (6 h) et une encoche à droite : prise allemande
# (brief § 5). Le point : teinte moyenne des voisins clairs de la même ligne ; marque du bas et encoche, dans l'ombre du creux : dégradé
# vertical. Méthode de ../../tabouret-velours-bleu-canard-reglable-v2/_travail/prise_nettoyage.py (PC). La prise de l'image 12 n'a que
# deux trous, sans aucune marque : laissée telle quelle.
# Usage : python -I _travail/prise_nettoyage.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float); L = a.mean(axis=2)
for x0, x1, y0, y1 in [(831, 835, 135, 141)]:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= 170]
        if voisins:
            c = np.mean(voisins, axis=0)
            for x in range(x0, x1 + 1):
                a[y, x] = c
for x0, x1, y0, y1 in [(830, 836, 151, 156), (845, 849, 137, 140)]:
    for x in range(x0, x1 + 1):
        haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
        for y in range(y0, y1 + 1):
            k = (y - y0 + 1) / (y1 - y0 + 2)
            a[y, x] = haut * (1 - k) + bas * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
