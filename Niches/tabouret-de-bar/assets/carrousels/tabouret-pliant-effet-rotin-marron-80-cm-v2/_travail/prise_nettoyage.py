# Nettoie la prise de l'image 1 (2e essai) : la broche de terre est bien en haut (prise française), mais le moteur a laissé
# quatre petites marques sur la face ronde : un point entre les deux trous, un trait vertical sous les trous (à 6 h) et deux
# petites encoches sur les côtés. Elles rappellent une prise allemande : on les efface en les remplaçant par la teinte de la face
# voisine (moyenne, sur la même ligne, des pixels clairs à 2-6 px de la marque). Rien d'autre ne bouge dans l'image.
# Coordonnées mesurées sur 01-ilot-deux-tabourets.png (1254 px) le 18-11 : trous à x 1088-1091 et 1103-1106, y 138-141.
# Usage : python3 _travail/prise_nettoyage.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
im = Image.open(SRC).convert('RGB'); a = np.array(im).astype(float); L = a.mean(axis=2)
MARQUES = [
    (1096, 1099, 138, 141),   # point entre les trous
    (1082, 1085, 138, 141),   # encoche gauche
    (1111, 1113, 139, 141),   # encoche droite
    (1096, 1098, 151, 156),   # trait sous les trous (6 h)
]
for x0, x1, y0, y1 in MARQUES:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= 150]
        if not voisins:
            continue
        c = np.mean(voisins, axis=0)
        for x in range(x0, x1 + 1):
            a[y, x] = c
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
