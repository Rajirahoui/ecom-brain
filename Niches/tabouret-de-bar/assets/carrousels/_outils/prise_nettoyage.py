"""Efface les petites marques « allemandes » d'une prise murale générée (brief § 5), sans rien toucher d'autre. Mac et PC.

Version commune (PC, 18-11) des `_travail/prise_nettoyage.py` écrits modèle par modèle (méthode du pliant marron, Mac).
Une prise française : deux trous côte à côte et UNE broche de terre en haut. On efface ce qui en fait une prise allemande :
point entre les trous, marque en bas (6 h), encoches sur les côtés.

Usage : python -I prise_nettoyage.py <entrée.png> <sortie.png> [--ligne x0,x1,y0,y1[,seuil]] ... [--vertical x0,x1,y0,y1] ...
  --ligne    : chaque pixel de la zone prend la teinte moyenne de ses voisins de la même ligne (2 à 6 px de chaque côté), en ne
               gardant que les voisins dont la clarté est >= seuil (170 par défaut). Pour une marque posée sur la face claire.
  --vertical : chaque colonne de la zone devient un dégradé entre le pixel juste au-dessus et celui juste au-dessous.
               Pour une marque prise dans l'ombre du creux (la moyenne de la ligne y laisserait une tache claire).
Coordonnées en pixels de l'image, bornes incluses. Repérer les marques d'abord (carte en caractères des pixels sombres).
"""
import sys
from PIL import Image
import numpy as np


def main(argv):
    src, out = argv[0], argv[1]
    a = np.array(Image.open(src).convert('RGB')).astype(float)
    L = a.mean(axis=2)
    i = 2
    while i < len(argv):
        mode, vals = argv[i], [int(v) for v in argv[i + 1].split(',')]
        i += 2
        if mode == '--ligne':
            x0, x1, y0, y1 = vals[:4]
            seuil = vals[4] if len(vals) > 4 else 170
            for y in range(y0, y1 + 1):
                vois = [a[y, x] for x in list(range(x0 - 6, x0 - 1)) + list(range(x1 + 2, x1 + 7)) if L[y, x] >= seuil]
                if vois:
                    c = np.mean(vois, axis=0)
                    for x in range(x0, x1 + 1):
                        a[y, x] = c
        elif mode == '--vertical':
            x0, x1, y0, y1 = vals
            for x in range(x0, x1 + 1):
                haut, bas = a[y0 - 1, x].copy(), a[y1 + 1, x].copy()
                for y in range(y0, y1 + 1):
                    k = (y - y0 + 1) / (y1 - y0 + 2)
                    a[y, x] = haut * (1 - k) + bas * k
        else:
            raise SystemExit(f'option inconnue : {mode}')
    Image.fromarray(a.clip(0, 255).astype('uint8')).save(out)


if __name__ == '__main__':
    main(sys.argv[1:])
