"""Planche des clips Grok : par ligne, clé début | images 0,3,...,24 du clip | clé fin. Usage : python3 planche_clips.py sortie.jpg A1 A2 ..."""
import sys, json, glob, os, subprocess
from PIL import Image, ImageDraw
out=sys.argv[1]; ids=sys.argv[2:]
SEG={s['id']:s for s in json.load(open('segments.json'))}
W,H=150,267
rows=[]
for sid in ids:
    s=SEG[sid]; d=f'grok-frames/{sid}'
    clip=f'clips/{sid}.mp4'
    if not glob.glob(f'{d}/*.png') or os.path.getmtime(clip)>os.path.getmtime(d):
        os.makedirs(d,exist_ok=True); [os.remove(f) for f in glob.glob(f'{d}/*.png')]
        subprocess.run(['ffmpeg','-v','error','-y','-i',clip,'-start_number','0',f'{d}/%05d.png'],check=True)
    fr=sorted(glob.glob(f'{d}/*.png'))
    pics=[('cle %d'%s['ka'],f"cles/cle-{s['ka']:05d}.png")]+[(f'g{i}',fr[i]) for i in range(0,len(fr),3)]+[('cle %d'%s['kb'],f"cles/cle-{s['kb']:05d}.png")]
    rows.append((sid,pics))
cols=max(len(p) for _,p in rows)
P=Image.new('RGB',(W*cols,(H+14)*len(rows)),'black'); dr=ImageDraw.Draw(P)
for r,(sid,pics) in enumerate(rows):
    for c,(lab,p) in enumerate(pics):
        P.paste(Image.open(p).convert('RGB').resize((W,H)),(c*W,r*(H+14)+14)); dr.text((c*W+3,r*(H+14)+1),f'{sid} {lab}',fill='yellow')
P.save(out,quality=88)
