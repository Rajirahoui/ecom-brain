# Pose une broche de terre française (en haut, à 12 h) prise sur une autre image où elle est bien dessinée, dans une prise
# dont le moteur n'a laissé qu'une marque floue en haut. Même méthode que prise_francaise.py (velours noir 60 cm) mais
# pour la broche seule : on découpe un petit carré autour de la broche du donneur, on ramène sa teinte à celle du fond de
# la prise cible (gain par canal mesuré sur le bord du carré), puis on le colle avec un masque rond adouci.
# Usage : python3 prise_broche_g1.py <entrée.png> <sortie.png> <donneur.png> x0,y0,x1,y1 cx,cy [échelle]
#   échelle : rapport de taille entre la prise cible et celle du donneur (1 par défaut).
#   x0,y0,x1,y1 : carré autour de la broche dans le donneur ; cx,cy : centre de la broche dans la cible.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT, DON = sys.argv[1:4]
x0, y0, x1, y1 = map(int, sys.argv[4].split(',')); cx, cy = map(int, sys.argv[5].split(','))
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
ech = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
patch = don.crop((x0, y0, x1, y1))
if ech != 1.0:
    patch = patch.resize((max(3, round(patch.width * ech)), max(3, round(patch.height * ech))), Image.LANCZOS)
p = np.array(patch).astype(float)
h, w = p.shape[:2]
tx, ty = cx - w // 2, cy - h // 2
t = np.array(img.crop((tx, ty, tx + w, ty + h))).astype(float)
def bord(a):
    return np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]).mean(axis=0)
p = (p * (bord(t) / np.maximum(bord(p), 1))).clip(0, 255)
m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).ellipse((1, 1, w - 2, h - 2), fill=255)
m = m.filter(ImageFilter.GaussianBlur(1))
img.paste(Image.fromarray(p.astype('uint8')), (tx, ty), m)
img.save(OUT)
print(OUT)
