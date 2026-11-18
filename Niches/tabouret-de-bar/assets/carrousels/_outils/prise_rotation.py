"""Efface une marque d'une prise générée (encoche en bas, tiret ou clip sur le côté) en la recouvrant par un autre secteur de la
même face ronde, tourné autour du centre de la prise. Le bord rond et l'ombrage du creux restent continus. Mac et PC.

PC, 18-11 (groupe 9 des copies) : prise_nettoyage.py laissait le contour des encoches et cassait le bord quand la zone le touchait.

Usage : python -I prise_rotation.py <entrée.png> <sortie.png> cx,cy angle x0,x1,y0,y1 [x0,x1,y0,y1 ...]
  cx,cy : centre de la face (milieu des deux trous) ; angle : degrés (45 conseillé : secteur sans trou, sans broche, sans côté) ;
  chaque zone (bornes incluses) reçoit les pixels de l'image tournée de cet angle autour du centre, avec un fondu de 1 px.
"""
import sys
from PIL import Image, ImageDraw, ImageFilter

src, out = sys.argv[1:3]
cx, cy = map(float, sys.argv[3].split(','))
ang = float(sys.argv[4])
img = Image.open(src).convert('RGB')
tour = img.rotate(ang, resample=Image.BICUBIC, center=(cx, cy))
masque = Image.new('L', img.size, 0); d = ImageDraw.Draw(masque)
for z in sys.argv[5:]:
    x0, x1, y0, y1 = map(int, z.split(','))
    d.rectangle([x0, y0, x1, y1], fill=255)
masque = masque.filter(ImageFilter.GaussianBlur(0.8))
img.paste(tour, (0, 0), masque)
img.save(out)
print(out, len(sys.argv) - 5, 'zone(s)')
