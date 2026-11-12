"""Planches de contrôle pour omar : GIF | résultat aux mêmes instants, zoom jouet, raccords."""
import numpy as np, json
from PIL import Image, ImageDraw
SRC='../_source/frames-gif'; AS='assemble'
def im(p): return Image.open(p).convert('RGB')
# 1. côte à côte, 13 instants
ids=[0,5,12,20,30,40,50,62,75,85,98,106,108]
W,H=200,356
P=Image.new('RGB',(W*len(ids),H*2+18),'black'); d=ImageDraw.Draw(P)
for k,i in enumerate(ids):
    P.paste(im(f'{SRC}/{i:05d}.jpg').resize((W,H)),(k*W,18)); P.paste(im(f'{AS}/{i:05d}.png').resize((W,H)),(k*W,18+H))
    d.text((k*W+4,3),f'img {i}  t={sum(json.load(open("../_source/durees.json"))[:i])/1000:.2f}s',fill='yellow')
P.save('omar-1-cote-a-cote.jpg',quality=90)
# 2. zoom jouet bleu, 4 instants : fenêtre centrée sur le bleu du GIF
Z=[8,30,46,98]; T=240
Q=Image.new('RGB',(T*4,T*2+18),'black'); d=ImageDraw.Draw(Q)
for k,i in enumerate(Z):
    s=np.array(im(f'{SRC}/{i:05d}.jpg')).astype(int)
    bleu=(s[...,2]-s[...,0]>60)&(s[...,2]>150)
    ys,xs=np.where(bleu); cy,cx=int(np.median(ys)),int(np.median(xs)); r=40
    box=(max(0,cx-r),max(0,cy-r),max(0,cx-r)+2*r,max(0,cy-r)+2*r)
    Q.paste(im(f'{SRC}/{i:05d}.jpg').crop(box).resize((T,T),Image.LANCZOS),(k*T,18))
    Q.paste(im(f'{AS}/{i:05d}.png').crop(box).resize((T,T),Image.LANCZOS),(k*T,18+T))
    d.text((k*T+4,3),f'img {i} jouet (haut GIF, bas nous)',fill='yellow')
Q.save('omar-2-zoom-jouet.jpg',quality=90)
# 3. raccords entre segments : images b-1 | b | b+1
R=[8,26,36,46,56,66,74,90,98]
W2,H2=150,267
Rr=Image.new('RGB',(W2*3*3,(H2+16)*3),'black'); d=ImageDraw.Draw(Rr)
for k,b in enumerate(R):
    x0=(k%3)*W2*3; y0=(k//3)*(H2+16)
    for j,i in enumerate([b-1,b,b+1]):
        Rr.paste(im(f'{AS}/{i:05d}.png').resize((W2,H2)),(x0+j*W2,y0+16))
    d.text((x0+4,y0+2),f'raccord {b}: img {b-1} | {b} | {b+1}',fill='yellow')
Rr.save('omar-3-raccords.jpg',quality=90)
# 4. mesure : écart moyen entre images consécutives (raccords vs reste), GIF et nous
A=[np.array(im(f'{AS}/{i:05d}.png')).astype(float) for i in range(110)]
G=[np.array(im(f'{SRC}/{i:05d}.jpg')).astype(float) for i in range(110)]
cuts={16,82,108}
lig=[]
for i in range(1,110):
    if i in cuts: continue
    lig.append((i,np.abs(A[i]-A[i-1]).mean(),np.abs(G[i]-G[i-1]).mean()))
rac=[l for l in lig if l[0] in R]; aut=[l for l in lig if l[0] not in R]
print('ecart image->image (moyenne) hors raccords : nous %.1f / GIF %.1f'%(np.mean([l[1] for l in aut]),np.mean([l[2] for l in aut])))
for l in rac: print('raccord %d : nous %.1f / GIF %.1f'%l)
