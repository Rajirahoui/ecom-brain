# Nettoie les prises des images 1 et 12 (18-11). Les deux sont françaises : broche de terre bien en haut, deux trous côte à côte. Le
# moteur a laissé une vis entre les trous et de petites marques sur le bord de l'alvéole (3 h, 6 h, 9 h), qui pourraient rappeler les
# griffes d'une prise allemande (brief § 5). Chaque marque prend la teinte de ses voisins ; rien d'autre ne bouge.
# Image 1, essai 2 (_travail/01-ilot-deux-tabourets-essai2.png) : broche x 1099-1104, y 453-462 ; trous x 1089-1094 et 1110-1115, y 471-476.
# Image 12, fond (_travail/12-fond-avis-brut.png) : broche x 1196-1197, y 537-541 ; trous x 1187-1189 et 1202-1205, y 548-552.
# Copie de ../../tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/prise_nettoyage.py (même méthode), coordonnées relevées sur une
# grille de luminance de chaque image.
# Usage (depuis le dossier v2) :
#   python3 _travail/prise_nettoyage.py 01 _travail/01-ilot-deux-tabourets-essai2.png 01-ilot-deux-tabourets.png
#   python3 _travail/prise_nettoyage.py 12 _travail/12-fond-avis-brut.png _travail/12-fond-avis.png
import sys
from PIL import Image
import numpy as np
CLE, SRC, OUT = sys.argv[1:4]
# MARQUES (x0, x1, y0, y1, seuil) : moyenne des voisins de la même ligne (3 px de chaque côté, au-delà d'un px de marge), assez clairs.
# VERTICALES (x0, x1, y0, y1) : dégradé vertical entre le pixel au-dessus et celui au-dessous (sur le bord ombré de l'alvéole).
CONFIG = {
    '01': {
        'MARQUES': [(1099, 1105, 471, 477, 170),    # vis entre les deux trous
                    (1100, 1104, 489, 495, 170)],   # marque à 6 h
        'VERTICALES': [(1119, 1124, 472, 476),      # marque à 3 h
                       (1081, 1083, 472, 475)],     # marque à 9 h
    },
    '12': {
        'MARQUES': [],
        'VERTICALES': [(1193, 1199, 547, 553),      # vis entre les deux trous (moyenne de ligne trop claire ici : dégradé vertical)
                       (1210, 1214, 548, 552),      # marque à 3 h
                       (1195, 1198, 567, 569)],     # marque à 6 h
    },
}
a = np.array(Image.open(SRC).convert('RGB')).astype(float); L = a.mean(axis=2)
for x0, x1, y0, y1, seuil in CONFIG[CLE]['MARQUES']:
    for y in range(y0, y1 + 1):
        voisins = [a[y, x] for x in list(range(x0 - 4, x0 - 1)) + list(range(x1 + 2, x1 + 5)) if L[y, x] >= seuil]
        if voisins:
            c = np.mean(voisins, axis=0)
            for x in range(x0, x1 + 1):
                a[y, x] = c
for x0, x1, y0, y1 in CONFIG[CLE]['VERTICALES']:
    for x in range(x0, x1 + 1):
        haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
        for y in range(y0, y1 + 1):
            k = (y - y0 + 1) / (y1 - y0 + 2)
            a[y, x] = haut * (1 - k) + bas * k
Image.fromarray(a.clip(0, 255).astype('uint8')).save(OUT)
print('nettoyé', OUT)
