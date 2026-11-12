"""Planches et mesures de contrôle pour omar (W6). Usage : python3 planches_omar.py [suffixe]"""
import numpy as np, json, sys
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
suf=sys.argv[1] if len(sys.argv)>1 else ''
SRC='../_source/frames-gif'; AS='assemble'; N=83
DUR=json.load(open('../_source/durees.json')); T=np.concatenate([[0],np.cumsum(DUR)[:-1]])/1000
im=lambda p: Image.open(p).convert('RGB')
G=[np.array(im(f'{SRC}/{i:05d}.jpg')).astype(float) for i in range(N)]
A=[np.array(im(f'{AS}/{i:05d}.png')).astype(float) for i in range(N)]
# 1. côte à côte, 12 instants
ids=[0,6,14,22,28,29,33,40,46,50,54,62,72,79,82]
W,H=160,284
P=Image.new('RGB',(W*len(ids),H*2+18),'black'); d=ImageDraw.Draw(P)
for k,i in enumerate(ids):
    P.paste(im(f'{SRC}/{i:05d}.jpg').resize((W,H)),(k*W,18)); P.paste(im(f'{AS}/{i:05d}.png').resize((W,H)),(k*W,18+H))
    d.text((k*W+4,3),f'img {i} t={T[i]:.2f}s',fill='yellow')
P.save(f'omar-1-cote-a-cote{suf}.jpg',quality=90)
# 2. zoom balle rouge, 4 instants (fenêtre centrée sur la balle de NOTRE image)
def rouge(a):
    return (a[...,0]>140)&(a[...,0]-a[...,1]>70)&(a[...,0]-a[...,2]>55)
Z=[(9,(10,170,130,290)),(36,(170,180,290,300)),(46,(260,190,380,310)),(80,(280,150,400,270))]
Tz=260
Q=Image.new('RGB',(Tz*4,Tz*2+18),'black'); d=ImageDraw.Draw(Q)
for k,(i,box) in enumerate(Z):
    Q.paste(im(f'{SRC}/{i:05d}.jpg').crop(box).resize((Tz,Tz),Image.LANCZOS),(k*Tz,18))
    Q.paste(im(f'{AS}/{i:05d}.png').crop(box).resize((Tz,Tz),Image.LANCZOS),(k*Tz,18+Tz))
    d.text((k*Tz+4,3),f'img {i} balle (haut GIF, bas nous)',fill='yellow')
Q.save(f'omar-2-zoom-balle{suf}.jpg',quality=90)
# 3. raccords entre segments : b-1 | b | b+1
SEG=json.load(open('segments.json'))
R=sorted({s['b'] for s in SEG if s['b']<N-1} | {57,77,78})
R=[r for r in R if r not in (28,49)]
W2,H2=130,231
Rr=Image.new('RGB',(W2*3*3,(H2+16)*((len(R)+2)//3)),'black'); d=ImageDraw.Draw(Rr)
for k,b in enumerate(R):
    x0=(k%3)*W2*3; y0=(k//3)*(H2+16)
    for j,i in enumerate([b-1,b,b+1]):
        Rr.paste(im(f'{AS}/{i:05d}.png').resize((W2,H2)),(x0+j*W2,y0+16))
    d.text((x0+4,y0+2),f'raccord {b}: img {b-1} | {b} | {b+1}',fill='yellow')
Rr.save(f'omar-3-raccords{suf}.jpg',quality=90)
cuts={29,50}
lig=[(i,np.abs(A[i]-A[i-1]).mean(),np.abs(G[i]-G[i-1]).mean()) for i in range(1,N) if i not in cuts]
rac=[l for l in lig if l[0] in R]; aut=[l for l in lig if l[0] not in R]
print('SAUTS image->image hors raccords (moyenne / max) : nous %.1f / %.1f ; GIF %.1f / %.1f'%(
    np.mean([l[1] for l in aut]),max(l[1] for l in aut),np.mean([l[2] for l in aut]),max(l[2] for l in aut)))
for l in rac: print('  raccord %d : nous %.1f / GIF %.1f'%l)
# 4. texte : pastille blanche du GIF (y 480-590)
box=(slice(470,600),slice(30,370))
ws=[(G[i][box].min(axis=2)>225).mean() for i in range(N)]; wn=[(A[i][box].min(axis=2)>225).mean() for i in range(N)]
print('TEXTE zone pastille, part de blanc pur : GIF min %.2f ; nous max %.3f (img %d)'%(min(ws),max(wn),int(np.argmax(wn))))
# 5. pelage : pixels noirs (max canal < 45) sous la ligne 120 (hors roues du fauteuil), GIF vs nous
def noir(a): m=a.max(axis=2)<45; m[:120]=False; return int(m.sum())
gn=[noir(G[i]) for i in range(N)]; an=[noir(A[i]) for i in range(N)]
print('PELAGE noir (px < 45, sous y=120) : GIF moyenne %d ; nous moyenne %d, max %d (img %d)'%(np.mean(gn),np.mean(an),max(an),int(np.argmax(an))))
def roux(a): return int(((a[...,0]>110)&(a[...,0]-a[...,2]>55)&(a[...,1]<a[...,0]*0.75)).sum())
print('PELAGE roux (px) par image, nous :',[roux(A[i]) for i in range(0,N,6)])
