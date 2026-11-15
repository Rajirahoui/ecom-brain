"""Un plan B002 en UN SEUL tirage Grok continu (15/11) au lieu de tirages d'1 s collés bout à bout.
Raison : Raji trouve que « le fond bouge » dans certaines scènes ; avec des tirages d'1 s, le fond « respire » à chaque raccord.
Ici : image de début + image de fin du plan, et les clés intermédiaires passées en `keyframes` (horodatage entier en secondes,
champ de Grok Imagine 1.5 sur kie). Durée = nombre entier de secondes ; le rendu est ensuite étiré sur le nombre d'images
d'origine du plan (première et dernière image = clés). Même garde-fou de budget que b002.py (lancer()).
  python grok_plan.py tirer P08 [P12 ...] [--dry-run] [--motif "..."]
  python grok_plan.py appliquer              remplace dans tdn-B002-ardoise.mp4 chaque plan qui a un clips/<plan>-plan.mp4
"""
import math, sys
from pathlib import Path
import av
import numpy as np
from PIL import Image

import b002
import interp

CLIPS = b002.CLIPS
INTRO = (" This is one continuous shot. The extra reference images are exact checkpoints of this same shot at their timestamps: "
         "the video passes through each of them exactly. The background, the room, the furniture and the camera framing stay "
         "perfectly stable and consistent the whole time: no warping, no breathing, no wobble, no drift of the background.")


def plan(pid):
    return next(p for p in b002.PLANS if p[0] == pid)


def requete(pid):
    _, a, b, genre, desc = plan(pid)
    ks = sorted({s['ka'] for s in b002.segments() if s['plan'] == pid} | {s['kb'] for s in b002.segments() if s['plan'] == pid})
    duree_plan = (b - a) / b002.FPS
    D = max(1, min(15, math.ceil(duree_plan - 1e-6)))
    inter, vus = [], set()
    for k in ks[1:-1]:
        t = round((k - a) / b002.FPS * D / duree_plan)
        if 0 < t < D and t not in vus:
            vus.add(t); inter.append((k, t))
    consignes = ' '.join(c for c in (b002.CONSIGNES_SEGMENT.get(f'{pid}s{j}') for j in range(1, 10)) if c)
    prompt = desc + ((' ' + consignes) if consignes else '') + INTRO + b002.GROK_GENRE[genre].replace('during this second', 'during the shot') + b002.fin_grok(pid)
    return a, b, ks[0], ks[-1], inter, D, prompt


def tirer(pid, dry=False, motif=None):
    a, b, k0, k1, inter, D, prompt = requete(pid)
    cout = D * b002.PRIX_GROK_S
    if dry:
        return f"{pid} : {D} s, {cout:g} cr, début {k0}, fin {k1}, repères {inter}\n    {prompt[:300]}…"
    sortie = CLIPS / f'{pid}-plan.mp4'
    n = 1
    while sortie.exists():
        cand = sortie.with_name(f'{pid}-plan-e{n}.mp4')
        if not cand.exists(): sortie.rename(cand); break
        n += 1
    u0, u1 = b002.televerser(b002.CLES / f'cle-{k0:04d}.png'), b002.televerser(b002.CLES / f'cle-{k1:04d}.png')
    kf = [{'url': b002.televerser(b002.CLES / f'cle-{k:04d}.png'), 'timestamp_s': t} for k, t in inter]
    entree = {'prompt': prompt[:4096], 'image_urls': [u0], 'first_frame_url': u0, 'last_frame_url': u1,
              'aspect_ratio': '9:16', 'resolution': '720p', 'duration': D, 'enable_audio': False}
    if kf: entree['keyframes'] = kf
    t, err = b002.lancer('grok-imagine-video-1-5-preview', entree, cout, f'{pid}-plan', pid, n, motif)
    if err: return f'{pid} : {err}'
    return f'{pid} : ' + b002.attendre(t, sortie, lambda: None)


def images_plan(pid):
    a, b, k0, k1, *_ = requete(pid)
    with av.open(str(CLIPS / f'{pid}-plan.mp4')) as c:
        imgs = [np.asarray(f.to_image().convert('RGB').resize((b002.W, b002.H), Image.LANCZOS), dtype=np.float32) for f in c.decode(video=0)]
    n = b - a + 1
    out = []
    for i in range(n):   # étirement linéaire du rendu sur les images d'origine, fondu entre les deux images voisines
        x = i * (len(imgs) - 1) / (n - 1); j = int(x); f = x - j
        im = imgs[j] if f == 0 or j + 1 >= len(imgs) else interp.intermediaire(imgs[j], imgs[j + 1], f)   # 15/11 : flux optique, plus de fondu 50/50
        out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    out[0] = Image.open(b002.CLES / f'cle-{k0:04d}.png').convert('RGB')
    out[-1] = Image.open(b002.CLES / f'cle-{k1:04d}.png').convert('RGB')
    return a, out


def appliquer():
    remplace = {}
    for p in b002.PLANS:
        if (CLIPS / f'{p[0]}-plan.mp4').exists():
            a, ims = images_plan(p[0]); remplace.update({a + i: im for i, im in enumerate(ims)})
    if not remplace: print('aucun plan continu'); return
    src, tmp = b002.SORTIE, b002.SORTIE.with_name('tdn-B002-ardoise-tmp.mp4')
    with av.open(str(src)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=b002.FPS); st.width, st.height, st.pix_fmt = b002.W, b002.H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = remplace.get(i, f.to_image().convert('RGB'))
            for pk in st.encode(av.VideoFrame.from_image(im)): out.mux(pk)
        for pk in st.encode(): out.mux(pk)
    garde = b002.T / 'tdn-B002-ardoise-avant-plans-continus.mp4'
    if not garde.exists(): src.replace(garde)
    tmp.replace(src)
    print('plans continus appliqués :', sorted({p[0] for p in b002.PLANS if (CLIPS / f'{p[0]}-plan.mp4').exists()}), '->', src)


if __name__ == '__main__':
    args = sys.argv[1:]
    motif = None
    if '--motif' in args:
        j = args.index('--motif'); motif = args[j + 1]; del args[j:j + 2]
    dry = '--dry-run' in args; args = [x for x in args if x != '--dry-run']
    if args[:1] == ['tirer']:
        for pid in args[1:]: print(tirer(pid, dry, motif), flush=True)
        print('dépense cumulée de la créa :', b002.depense_cumulee(), '/', b002.PLAFOND)
    elif args[:1] == ['appliquer']: appliquer()
    else: print(__doc__)
