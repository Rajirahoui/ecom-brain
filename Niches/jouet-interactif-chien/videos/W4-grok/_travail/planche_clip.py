import sys, os, glob, subprocess, json
from PIL import Image, ImageDraw
segs={s['id']:s for s in json.load(open('segments.json'))}
ids=sys.argv[2:]
W,H=150,267
cols=7
S=Image.new('RGB',(W*cols,(H+14)*len(ids)),'black'); d=ImageDraw.Draw(S)
for r,c in enumerate(ids):
    s=segs[c]; dd=f'grok-frames/{c}'
    if not glob.glob(dd+'/*.png'):
        os.makedirs(dd,exist_ok=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'clips/{c}.mp4','-start_number','0',f'{dd}/%05d.png'],check=True)
    fr=sorted(glob.glob(dd+'/*.png')); n=len(fr)
    tiles=[('cle %d'%s['a'],f"cles/cle-{s['a']:05d}.png")]+[(f'g{i}',fr[i]) for i in [0,n//4,n//2,3*n//4,n-1]]+[('cle %d'%s['b'],f"cles/cle-{s['b']:05d}.png")]
    for k,(lab,p) in enumerate(tiles):
        S.paste(Image.open(p).convert('RGB').resize((W,H)),(k*W,r*(H+14)+14))
        d.text((k*W+3,r*(H+14)+1),f'{c} {lab}',fill='yellow')
S.save(sys.argv[1],quality=85)
