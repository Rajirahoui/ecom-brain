# Nettoie la prise de l'image 1 (1er essai, PC, 18-11) : la broche de terre est bien en haut (x 160-162, y 497-501) et les deux trous
# sont côte à côte (x 151-155 et 167-172, y 509-513), mais le moteur a laissé un point entre les trous, une petite marque en bas (6 h)
# et une encoche à droite, qui rappellent une prise allemande (brief § 5). Chaque marque prend la teinte moyenne de ses voisins sur la
# même ligne (seuil de clarté : seuls les voisins assez clairs comptent, 0 = tous). Rien d'autre ne bouge.
# Méthode de ../../tabouret-pliant-effet-rotin-marron-80-cm-v2/_travail/prise_nettoyage.py (Mac).
# Usage : python -I _travail/prise_nettoyage.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float); L = a.mean(axis=2)
MARQUES = [
    (159, 163, 509, 513, 170),   # point entre les trous
]
# Dans l'ombre du creux, la moyenne de la ligne laissait une tache claire : dégradé vertical entre le pixel au-dessus et celui
# au-dessous, comme sur l'image 12 du transparent à pieds noirs.
VERTICALES = [
    (159, 166, 522, 528),   # marque en bas (6 h)
    (177, 181, 508, 513),   # encoche droite
]
for x0, x1, y0, y1, seuil in MARQUES:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= seuil]
        if voisins:
            c = np.mean(voisins, axis=0)
            for x in range(x0, x1 + 1):
                a[y, x] = c
for x0, x1, y0, y1 in VERTICALES:
    for x in range(x0, x1 + 1):
        haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
        for y in range(y0, y1 + 1):
            k = (y - y0 + 1) / (y1 - y0 + 2)
            a[y, x] = haut * (1 - k) + bas * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
