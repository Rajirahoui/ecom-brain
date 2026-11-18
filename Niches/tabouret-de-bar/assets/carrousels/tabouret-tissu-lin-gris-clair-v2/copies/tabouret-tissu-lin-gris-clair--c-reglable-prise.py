# Copie 12 (tabouret-tissu-lin-gris-clair--c-reglable), image 1, essai 2 : la prise a la broche de terre en haut et deux trous
# côte à côte (x 121-124 et 134-138, y 433-438), mais un TROISIÈME trou en bas (x 128-131, y 444-448). Deux essais ratés sur la
# prise (essai 1 : prise allemande à griffes) : brief § 5, retouche PIL. Méthode de prise_nettoyage.py (tabouret-pliant-noir-80-cm-v2) :
# le trou du bas est repeint, ligne par ligne, par un dégradé horizontal entre la face claire à gauche et à droite. Rien d'autre ne bouge.
# Usage : python3 prise_nettoyage_12.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float)
x0, x1, y0, y1 = 127, 132, 443, 449
for y in range(y0, y1 + 1):
    g = a[y, x0 - 3:x0].mean(axis=0)
    d = a[y, x1 + 1:x1 + 4].mean(axis=0)
    for x in range(x0, x1 + 1):
        k = (x - x0 + 1) / (x1 - x0 + 2)
        a[y, x] = g * (1 - k) + d * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
