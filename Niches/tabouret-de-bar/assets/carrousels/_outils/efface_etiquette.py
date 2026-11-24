"""Efface une petite étiquette (marque, logo) collée par le moteur sur un tabouret : retouche OpenCV (Telea) dans une boîte. PC, 24-11.

Usage :
  python -I efface_etiquette.py <image.png> x0,y0,x1,y1 [x0,y0,x1,y1 ...] [--seuil N] [--marge M]
  Dans chaque boîte, les pixels sombres (max des canaux < seuil, 90 par défaut) forment le masque, dilaté de M px (3 par défaut),
  puis retouchés à partir du velours voisin. L'image est réécrite ; garder une copie « avant » dans _travail/ AVANT de lancer.
Ne sert qu'aux étiquettes et marques inventées ou recopiées des photos fournisseur, jamais à modifier le produit.
"""
import sys
import cv2
import numpy as np


def main(argv: list[str]) -> None:
    f = argv[0]
    seuil = int(argv[argv.index('--seuil') + 1]) if '--seuil' in argv else 90
    marge = int(argv[argv.index('--marge') + 1]) if '--marge' in argv else 3
    boites = [tuple(int(v) for v in a.split(',')) for a in argv[1:] if a.count(',') == 3]
    im = cv2.imdecode(np.fromfile(f, dtype=np.uint8), cv2.IMREAD_COLOR)
    masque = np.zeros(im.shape[:2], np.uint8)
    for x0, y0, x1, y1 in boites:
        zone = im[y0:y1, x0:x1]
        masque[y0:y1, x0:x1] = (zone.max(axis=2) < seuil).astype(np.uint8) * 255
    masque = cv2.dilate(masque, np.ones((2 * marge + 1, 2 * marge + 1), np.uint8))
    out = cv2.inpaint(im, masque, 5, cv2.INPAINT_TELEA)
    ok, buf = cv2.imencode('.png', out)
    buf.tofile(f)
    print(f, int((masque > 0).sum()), 'px retouchés')


if __name__ == '__main__':
    main(sys.argv[1:])
