from PIL import Image, ImageDraw
segs=[('B2',26,36),('B3',36,46),('B4',46,56),('C2',90,98)]
W,H=130,231
for c,a,b in segs:
    ids=list(range(a-1,b+2))
    S=Image.new('RGB',(W*len(ids),H*2+16),'black'); d=ImageDraw.Draw(S)
    for k,i in enumerate(ids):
        S.paste(Image.open(f'../_source/frames-gif/{i:05d}.jpg').convert('RGB').resize((W,H)),(k*W,16))
        S.paste(Image.open(f'assemble/{i:05d}.png').convert('RGB').resize((W,H)),(k*W,16+H))
        lab=f'{i}'+(' R' if i in (a,b) else '')
        d.text((k*W+3,2),lab,fill='cyan' if i in (a,b) else 'yellow')
    S.save(f'omar-essai2-{c}.jpg',quality=88)
