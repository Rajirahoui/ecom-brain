# Nettoie la prise de l'image 1 (1er essai, PC, 18-11) : la broche de terre est bien en haut, mais le moteur a laissé un point
# entre les deux trous, une marque sous les trous (à 6 h) et une petite encoche à droite : ensemble, une prise allemande (brief § 5).
# On efface ces trois marques en les remplaçant par la teinte de la face voisine (moyenne, sur la même ligne, des pixels clairs
# à 2-6 px de la marque). Rien d'autre ne bouge dans l'image. Copie de ../../tabouret-pliant-effet-rotin-marron-80-cm-v2/_travail/prise_nettoyage.py.
# Coordonnées mesurées sur 01-table-haute-deux-tabourets.png (1254 px) : trous à x 62-65 et 75-78, y 729-733 ; broche en haut x 71-73, y 720-721.
# Usage : python -I _travail/prise_nettoyage.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
im = Image.open(SRC).convert('RGB'); a = np.array(im).astype(float); L = a.mean(axis=2)
# (x0, x1, y0, y1, seuil) : seuil de clarté des voisins gardés ; 0 sous les trous, où la marque coupe l'ombre du creux
# (les voisins des deux côtés, ombre et face claire, donnent la teinte de transition).
MARQUES = [
    (68, 72, 729, 733, 150),   # point entre les trous
    (68, 73, 741, 747, 0),     # marque sous les trous (6 h)
    (86, 90, 729, 732, 175),   # encoche droite
]
for x0, x1, y0, y1, seuil in MARQUES:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= seuil]
        if not voisins:
            continue
        c = np.mean(voisins, axis=0)
        for x in range(x0, x1 + 1):
            a[y, x] = c
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
