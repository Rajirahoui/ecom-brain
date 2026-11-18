# Efface les petites marques parasites dans l'alvéole de la prise française (images 1 et 12, décor D11).
# Les deux prises ont bien la broche de terre en haut et les deux trous côte à côte (prise française) ; Codex y a ajouté une petite
# marque sombre en bas de l'alvéole (et un point entre les trous, un point sur le bord droit pour l'image 12). Pour qu'on ne puisse
# pas la lire comme la griffe basse d'une prise allemande, chaque marque est remplacée, ligne par ligne, par le dégradé des pixels
# voisins (à gauche et à droite de la marque), puis adoucie. Rien d'autre n'est touché.
# Usage : prise_nettoyage.py <entrée.png> <sortie.png> x0,y0,x1,y1 [x0,y0,x1,y1 ...]   (boîtes incluses, en pixels)
import sys
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
boites = [tuple(int(v) for v in b.split(',')) for b in sys.argv[3:]]
im = Image.open(src).convert('RGB'); px = im.load()
for x0, y0, x1, y1 in boites:
    for y in range(y0, y1 + 1):
        g, d = px[x0 - 1, y], px[x1 + 1, y]
        n = x1 - x0 + 2
        for x in range(x0, x1 + 1):
            t = (x - x0 + 1) / n
            px[x, y] = tuple(round(g[i] * (1 - t) + d[i] * t) for i in range(3))
    zone = (x0 - 1, y0 - 1, x1 + 2, y1 + 2)
    im.paste(im.crop(zone).filter(ImageFilter.SMOOTH), zone[:2])
im.save(out)
print(out, len(boites), 'marque(s) effacée(s)')
