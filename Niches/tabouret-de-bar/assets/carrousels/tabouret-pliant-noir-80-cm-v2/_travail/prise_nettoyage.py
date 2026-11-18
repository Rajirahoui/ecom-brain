# Nettoie la prise de l'image 1 (1er essai, PC, 18-11) : broche de terre en haut (x 1151-1156, y 893-896), deux trous
# (x 1143-1147 et 1159-1164, y 904-910), rien en bas, mais un point entre les trous et une petite encoche à droite (façon allemande,
# brief § 5). Le point : teinte moyenne des voisins clairs de la même ligne ; l'encoche : dégradé vertical. Rien d'autre ne bouge.
# Méthode de ../../tabouret-velours-bleu-canard-reglable-v2/_travail/prise_nettoyage.py (PC).
# Usage : python -I _travail/prise_nettoyage.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float); L = a.mean(axis=2)
for x0, x1, y0, y1 in [(1151, 1156, 905, 910)]:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= 165]
        if voisins:
            c = np.mean(voisins, axis=0)
            for x in range(x0, x1 + 1):
                a[y, x] = c
for x0, x1, y0, y1 in [(1166, 1170, 909, 911)]:
    for x in range(x0, x1 + 1):
        haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
        for y in range(y0, y1 + 1):
            k = (y - y0 + 1) / (y1 - y0 + 2)
            a[y, x] = haut * (1 - k) + bas * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
