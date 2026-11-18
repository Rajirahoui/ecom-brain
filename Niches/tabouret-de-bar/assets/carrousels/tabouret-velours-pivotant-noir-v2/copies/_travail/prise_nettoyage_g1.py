# Nettoie les petites marques d'une prise française générée (point entre les trous, encoche en bas à 6 h…), comme
# tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/prise_nettoyage.py : chaque marque prend, ligne par ligne, la teinte
# moyenne de ses voisins à gauche et à droite sur la même ligne (5 px de chaque côté). Rien d'autre ne bouge.
# Usage : python3 prise_nettoyage_g1.py <entrée.png> <sortie.png> x0,x1,y0,y1[,seuil] [...]   (bornes incluses)
# seuil : seuls les voisins assez clairs (moyenne RVB >= seuil) comptent, pour ne pas prendre le noir des trous (0 = tous).
import sys
import numpy as np
from PIL import Image
SRC, OUT = sys.argv[1:3]
a = np.array(Image.open(SRC).convert('RGB')).astype(float)
for zone in sys.argv[3:]:
    v = list(map(int, zone.split(','))); x0, x1, y0, y1 = v[:4]; seuil = v[4] if len(v) > 4 else 0
    L = a.mean(axis=2)
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 4, x0)) + list(range(x1 + 1, x1 + 5)) if L[y, x] >= seuil]
        if not voisins:
            continue
        c = np.mean(voisins, axis=0)
        for x in range(x0, x1 + 1):
            a[y, x] = c
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
print(OUT)
