"""Toutes les images : GIF au-dessus, résultat en dessous. Usage : python3 planche_tout.py sortie_prefixe a b"""
import sys
from PIL import Image, ImageDraw
pre=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3])
W,H=110,196; ids=list(range(a,b+1)); cols=14
rows=(len(ids)+cols-1)//cols
P=Image.new('RGB',(W*cols,(2*H+14)*rows),'black'); d=ImageDraw.Draw(P)
for i,k in enumerate(ids):
    x,y=(i%cols)*W,(i//cols)*(2*H+14)
    P.paste(Image.open(f'../_source/frames-gif/{k:05d}.jpg').convert('RGB').resize((W,H)),(x,y+14))
    P.paste(Image.open(f'assemble/{k:05d}.png').convert('RGB').resize((W,H)),(x,y+14+H))
    d.text((x+3,y+1),str(k),fill='yellow')
P.save(f'{pre}.jpg',quality=85)
