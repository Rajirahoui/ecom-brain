"""Par segment : clé a | g0 | g(n/4) | g(n/2) | clé milieu | g(3n/4) | g(n-1) | clé b. python3 planche_clip_mid.py <sortie> <id>..."""
import sys, os, glob, subprocess, json
from PIL import Image, ImageDraw
segs = {s['id']: s for s in json.load(open('segments.json'))}
ids = sys.argv[2:]; W, H = 150, 267; cols = 8
S = Image.new('RGB', (W * cols, (H + 14) * len(ids)), 'black'); d = ImageDraw.Draw(S)
for r, c in enumerate(ids):
    s = segs[c]; dd = f'grok-frames/{c}'
    clip = s['clip']
    if not glob.glob(dd + '/*.png') or os.path.getmtime(clip) > os.path.getmtime(dd):
        os.makedirs(dd, exist_ok=True)
        for f in glob.glob(dd + '/*.png'): os.remove(f)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', clip, '-start_number', '0', f'{dd}/%05d.png'], check=True)
    fr = sorted(glob.glob(dd + '/*.png')); n = len(fr)
    m = int(s['refs'][1][-9:-4])
    tiles = [(f"cle {s['a']}", f"cles/cle-{s['a']:05d}.png")] + [(f'g{i}', fr[i]) for i in [0, n // 4, n // 2]] + \
            [(f'cle mil {m}', s['refs'][1])] + [(f'g{i}', fr[i]) for i in [3 * n // 4, n - 1]] + [(f"cle {s['b']}", f"cles/cle-{s['b']:05d}.png")]
    for k, (lab, p) in enumerate(tiles):
        S.paste(Image.open(p).convert('RGB').resize((W, H)), (k * W, r * (H + 14) + 14))
        d.text((k * W + 3, r * (H + 14) + 1), f'{c} {lab}', fill='yellow')
S.save(sys.argv[1], quality=85)
