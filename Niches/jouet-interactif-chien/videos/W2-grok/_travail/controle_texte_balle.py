"""Contrôle sans texte (110 images) + balle bleue (forme) image par image, GIF contre nous."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
N=110
G=[np.array(Image.open(f'../_source/frames-gif/{i:05d}.jpg').convert('RGB')).astype(int) for i in range(N)]
A=[np.array(Image.open(f'assemble/{i:05d}.png').convert('RGB')).astype(int) for i in range(N)]
# 1. texte : lettres d'origine (blanc fixe) cherchées dans nos images
groupes={(0,0):None,(4,59):None,(60,104):None,(105,109):None}
for (a,b) in groupes:
    groupes[(a,b)]=np.all([G[k].min(axis=2)>(215 if a==b else 200) for k in range(a,b+1)],axis=0)
    if a==b:
        m=groupes[(a,b)]; band=np.zeros_like(m); band[338:372,100:300]=True; groupes[(a,b)]=m&band
pire=[]
for k in range(N):
    for (a,b),m in groupes.items():
        ring=ndi.binary_dilation(m,iterations=3)&~ndi.binary_dilation(m,iterations=1)
        fm=(A[k].min(axis=2)[m]>200).mean(); fr=(A[k].min(axis=2)[ring]>200).mean()
        pire.append((fm-fr,k,(a,b),fm,fr))
pire.sort(reverse=True)
print('TEXTE : 5 pires (blanc sur les lettres - blanc autour) :')
for p in pire[:5]: print('  img %d zone %s : lettres %.2f / autour %.2f -> %.2f'%(p[1],p[2],p[3],p[4],p[0]))
print('  (dans le GIF, avec texte : environ %.2f)'%np.mean([(G[k].min(axis=2)[groupes[(4,59)]]>200).mean() for k in range(4,60)]))
# planche des zones de légende, toutes les images
W=200; rows=[]
for k in range(N):
    box=(80,320,320,380) if k in (0,105,106,107,108,109) else ((80,125,320,215) if 1<=k<=59 else (80,405,320,475))
    rows.append((k,Image.fromarray(A[k].astype(np.uint8)).crop(box).resize((W,int(W*(box[3]-box[1])/240)))))
cols=10; h=max(r[1].size[1] for r in rows)+12
S=Image.new('RGB',(W*cols,h*((N+cols-1)//cols)),'black'); d=ImageDraw.Draw(S)
for i,(k,t) in enumerate(rows):
    x,y=(i%cols)*W,(i//cols)*h; S.paste(t,(x,y+12)); d.text((x+2,y),str(k),fill='yellow')
S.save('controle-zones-texte-110.jpg',quality=85)
# 2. balle : bleu vif, ouverture pour séparer la sphère de la corde fine
def balle(im):
    bleu=(im[...,2]-im[...,0]>55)&(im[...,2]>140)
    if bleu.sum()<6: return None
    op=ndi.binary_opening(bleu,structure=np.ones((3,3)),iterations=1)
    lab,n=ndi.label(op)
    if n==0: return (0,0,bleu.sum())
    tailles=ndi.sum(op,lab,range(1,n+1)); j=int(np.argmax(tailles))+1
    ys,xs=np.where(lab==j)
    c=np.cov(np.vstack([xs,ys])) if len(xs)>2 else np.eye(2)
    ev=np.sort(np.linalg.eigvalsh(c)); allong=float(np.sqrt(ev[1]/max(ev[0],1e-3)))
    return (int(tailles[j-1]),allong,int(bleu.sum()),int(xs.mean()),int(ys.mean()))
alerte=[]
lignes=[]
for k in range(N):
    g,a=balle(G[k]),balle(A[k])
    lignes.append((k,g,a))
    ga=g[0] if g else 0; aa=a[0] if a else 0
    gl=g[1] if g and g[0] else 0; al=a[1] if a and a[0] else 0
    raison=[]
    if ga>=8 and aa<0.35*ga: raison.append('balle absente/trop petite (%d vs GIF %d px)'%(aa,ga))
    if aa>=8 and al>2.2 and al>1.6*max(gl,1): raison.append('balle étirée (allongement %.1f vs GIF %.1f)'%(al,gl))
    if aa>=8 and ga>=8 and len(g)>3 and len(a)>3:
        dist=np.hypot(a[3]-g[3],a[4]-g[4])
        if dist>60: raison.append('balle déplacée de %d px'%dist)
    if raison: alerte.append((k,'; '.join(raison)))
print('BALLE : %d images signalées'%len(alerte))
for k,r in alerte: print('  img %d : %s'%(k,r))
# planche zoom des images signalées (GIF | nous)
if alerte:
    T=150; Z=Image.new('RGB',(T*2*min(len(alerte),8),(T+14)*((len(alerte)+7)//8)),'black'); d=ImageDraw.Draw(Z)
    for i,(k,r) in enumerate(alerte):
        g=lignes[k][1]; a=lignes[k][2]
        cx,cy=(g[3],g[4]) if g and len(g)>3 else ((a[3],a[4]) if a and len(a)>3 else (200,355))
        box=(max(0,cx-45),max(0,cy-45),max(0,cx-45)+90,max(0,cy-45)+90)
        x,y=(i%8)*T*2,(i//8)*(T+14)
        Z.paste(Image.fromarray(G[k].astype(np.uint8)).crop(box).resize((T,T)),(x,y+14)); Z.paste(Image.fromarray(A[k].astype(np.uint8)).crop(box).resize((T,T)),(x+T,y+14))
        d.text((x+2,y+1),f'img {k} GIF | nous',fill='yellow')
    Z.save('controle-balle-signalees.jpg',quality=88)
