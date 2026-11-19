"""Montage « femme » d'une créa sans plan parlé (créas 6 et 8, 19/11 nuit) : notre vidéo validée, où les plans de mains sont
remplacés par les compositions de `mains_femme.py` (vraies mains de la dame). Créa 8 : ses reprises de la créa 6 (R01, R06, R11)
sont prises dans `B006-version-finale-femme.mp4` (mêmes images de départ que la version validée).
  python assembler_femme.py B006 | B008
Sortie : B00N-ardoise/B00N-version-finale-femme.mp4 (+ -tel.mp4 540x960 pour le téléphone)
"""
import subprocess, sys
from pathlib import Path
import av, numpy as np
from PIL import Image

VID = Path(__file__).resolve().parents[1]
CREA = sys.argv[1]
D = VID / f'{CREA}-ardoise'
BASE = D / f'{CREA}-version-finale.mp4'
SORTIE = D / f'{CREA}-version-finale-femme.mp4'
# créa 8 : (première image dans B008, première image dans B006, nombre d'images) — b008.REPRISES
REPRISES = {'B008': [(0, 705, 59), (370, 315, 34), (779, 764, 48)]}


def lire(p, a, n):
    out = []
    with av.open(str(p)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if a <= i < a + n: out.append(f.to_image().convert('RGB').resize((720, 1280)))
            if i >= a + n: break
    return out


neuf = {}
for r0, s0, n in REPRISES.get(CREA, []):
    neuf.update({r0 + i: im for i, im in enumerate(lire(VID / 'B006-ardoise' / 'B006-version-finale-femme.mp4', s0, n))})
faits = []
for f in sorted((D / '_travail' / 'femme' / 'mains').glob('compo-*.npz')):
    d = np.load(f); a0 = int(d['a0'])
    neuf.update({a0 + i: Image.fromarray(x) for i, x in enumerate(d['images'])}); faits.append(f.stem[6:])
tmp = D / '_travail' / 'femme' / 'video.mp4'
with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
    st = out.add_stream('libx264', rate=30); st.width, st.height, st.pix_fmt = 720, 1280, 'yuv420p'; st.options = {'crf': '18'}
    for i, f in enumerate(c.decode(video=0)):
        im = neuf.get(i) or f.to_image().convert('RGB').resize((720, 1280))
        for q in st.encode(av.VideoFrame.from_image(im)): out.mux(q)
    for q in st.encode(): out.mux(q)
tmp.replace(SORTIE)
tel = D / '_travail' / 'femme' / f'{CREA}-femme-tel.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SORTIE), '-vf', 'scale=540:960', '-c:v', 'libx264', '-b:v', '1100k',
                '-maxrate', '1300k', '-bufsize', '2200k', '-an', '-movflags', '+faststart', str(tel)], check=True)
print('vidéo :', SORTIE, '| plans de mains :', faits, '| reprises :', len(REPRISES.get(CREA, [])), '| tel :', tel)
