"""Zoom GIF | clé sur une boîte. Usage : python3 zoom_cles.py sortie.jpg x0 y0 x1 y1 k1 k2 ..."""
import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; box=tuple(int(v) for v in sys.argv[2:6]); ids=[int(x) for x in sys.argv[6:]]
s=2; w,h=(box[2]-box[0])*s,(box[3]-box[1])*s
P=Image.new('RGB',(w*2,(h+14)*len(ids)),'black'); d=ImageDraw.Draw(P)
for i,k in enumerate(ids):
    y=i*(h+14)
    P.paste(Image.open(f'../_source/frames-gif/{k:05d}.jpg').convert('RGB').crop(box).resize((w,h),Image.LANCZOS),(0,y+14))
    P.paste(Image.open(f'cles/cle-{k:05d}.png').convert('RGB').crop(box).resize((w,h),Image.LANCZOS),(w,y+14))
    d.text((4,y+1),f'{k} GIF | cle',fill='yellow')
P.save(out,quality=92)
