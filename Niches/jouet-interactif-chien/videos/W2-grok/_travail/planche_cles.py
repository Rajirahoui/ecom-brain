import sys
from PIL import Image, ImageDraw
ids=[int(x) for x in sys.argv[2:]]
W,H=200,356
S=Image.new('RGB',(W*len(ids),H*2+16),'black'); d=ImageDraw.Draw(S)
for k,i in enumerate(ids):
    S.paste(Image.open(f'../_source/frames-gif/{i:05d}.jpg').convert('RGB').resize((W,H)),(k*W,16))
    try: S.paste(Image.open(f'cles/cle-{i:05d}.png').convert('RGB').resize((W,H)),(k*W,16+H))
    except Exception as e: pass
    d.text((k*W+4,2),str(i),fill='yellow')
S.save(sys.argv[1],quality=88)
