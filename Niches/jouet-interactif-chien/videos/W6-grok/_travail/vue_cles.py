"""Planche GIF | clé recolorée pour une liste d'images. Usage : python3 vue_cles.py sortie.jpg 0 29 ..."""
import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; ids=[int(x) for x in sys.argv[2:]]
W,H=300,533
P=Image.new('RGB',(W*2*len(ids),H+16),'black'); d=ImageDraw.Draw(P)
for i,k in enumerate(ids):
    P.paste(Image.open(f'../_source/frames-gif/{k:05d}.jpg').convert('RGB').resize((W,H)),(i*2*W,16))
    P.paste(Image.open(f'cles/cle-{k:05d}.png').convert('RGB').resize((W,H)),(i*2*W+W,16))
    d.text((i*2*W+4,2),f'{k} GIF | cle',fill='yellow')
P.save(out,quality=92)
