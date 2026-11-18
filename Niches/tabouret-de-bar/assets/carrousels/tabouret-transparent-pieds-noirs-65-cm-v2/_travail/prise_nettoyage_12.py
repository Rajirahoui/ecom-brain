# Nettoie la prise de l'image 12 (PC, 18-11) : broche de terre en haut (x 56-59, y 474-476), deux trous (x 50-53 et 61-64, y 482-486),
# mais une marque sous les trous (x 56-60, y 494-497), façon prise allemande (brief § 5). Même méthode que _travail/prise_nettoyage.py :
# chaque colonne de la marque est refaite en dégradé vertical entre le pixel au-dessus et celui au-dessous (la moyenne des voisins
# de la même ligne, essayée d'abord, laissait une encoche claire dans l'ombre du creux). Rien d'autre ne bouge.
# Usage : python -I _travail/prise_nettoyage_12.py <entrée.png> <sortie.png>
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float)
x0, x1, y0, y1 = 54, 62, 492, 499
for x in range(x0, x1 + 1):
    haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
    for y in range(y0, y1 + 1):
        k = (y - y0 + 1) / (y1 - y0 + 2)
        a[y, x] = haut * (1 - k) + bas * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
