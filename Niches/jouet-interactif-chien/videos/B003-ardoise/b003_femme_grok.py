"""Créa 3 — femme (18/11 soir) : vidéo Grok (Kie, 720p) des plans S01, S03, S20 à partir des images de départ faites par Codex
selon la méthode ziad (`_travail/ziad-femme/cles/`, planche personnage `refs/planche-personnage.png`). Raji : « oui direct » (720p
sans test 480p, 54 cr). Consignes Grok et registre de dépense = ceux de b003v4_femme.py (plafond 150, `_travail/v4femme/`).
  python b003_femme_grok.py grok [S01 S03 S20] | dry | assembler | comparaison
Sortie : B003-version-finale-femme.mp4 (base = B003-version-finale-v3.mp4, seuls S01, S03, S20 changent).
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_argv, sys.argv = sys.argv[1:], ['x']
import b003v4_femme as v4
import b003

ZF = b003.T / 'ziad-femme'
# v2 (18/11 23h50) : mannequin A, femme ordinaire créée dans la vraie scène (Raji : « la A parfait »)
V2 = ZF / 'v2'
b003.CLES, b003.CLIPS = V2 / 'cles', V2 / 'clips'
v4.SORTIE = ICI / 'B003-version-finale-femme-v2.mp4'
FEMME_A = ("an ordinary woman about 42 years old, not a model, with a round soft face, light freckles, fine lines and little make-up, "
           "honey-blond hair in a casual, slightly messy high ponytail with flyaway strands, in a blue long-sleeve top")
b003.PLANS = [(p[0], p[1], p[2], p[3], p[4], p[5].replace(v4.FEMME, FEMME_A).replace(v4.FEMME[0].upper() + v4.FEMME[1:], FEMME_A[0].upper() + FEMME_A[1:])) if p[0] in PLANS_F else p
              for PLANS_F in [('S01', 'S03', 'S20')] for p in b003.PLANS]
v4.PERSONNE_F = (" Same ordinary woman in every frame: the same round soft face with light freckles and fine lines, the same "
                 "honey-blond messy high ponytail with flyaway strands, small pearl stud earrings, the same blue long-sleeve top, watch "
                 "and ring; real skin with pores, never smooth, waxy or doll-like; her face keeps its shape while she moves, no morphing. "
                 "The light on her face stays exactly that of the reference frames, with the same phone-video softness and grain.")
PLANS = ['S01', 'S03', 'S20']
# 19/11, Raji : « la tête ne bouge pas et le corps bouge » (5 clés avec la MÊME tête recollée -> tête figée). S03 : clé de début et
# de fin seulement (même femme), 2 s (durée réelle du plan, 1,9 s), Grok libre de bouger la tête naturellement. +9 cr :
# plafond 150 -> 160 sur « corrige » de Raji.
b003.PLAFOND = 170.0   # 19/11 : +9 cr pour la version caméra fixe (« corrige »)
_cles_plan, _duree = b003.cles_plan, b003.duree
# 19/11 (2e correction) : la source est quasi immobile en S03 (caméra fixe, flux du décor = 0) ; début ET fin = la clé 215
# (copiée en 187 et 243 dans `cles-fixe/`), la femme ne peut pas dériver ; seule la main dessine.
b003.cles_plan = lambda pid: [187, 243] if pid == 'S03' else _cles_plan(pid)
b003.duree = lambda pid: 2 if pid == 'S03' else _duree(pid)
b003.CONSIGNES_GROK['S03'] = (" The camera is on a tripod: completely static, no movement, no sway, no zoom. She sits still and "
                              "concentrates: only her drawing hand makes small, slow strokes with the marker on the board; her head "
                              "and her body move only very slightly and naturally TOGETHER (a tiny breathing movement), never one "
                              "without the other. Her face stays exactly the same woman. Nothing in the room moves.")
_reperes, _requete = b003.reperes, b003.requete
b003.reperes = lambda pid: [] if pid == 'S03' else _reperes(pid)          # début et fin seulement


def _requete_f(pid):
    ks, D, prompt = _requete(pid)
    return ks, D, prompt + b003.CONSIGNES_GROK.get(pid, '') if pid == 'S03' else prompt


b003.requete = _requete_f
ETAGERE = False   # v2 : pas d'étagère inventée par Grok dans S01 (vérifié à l'œil), correctif coupé
MAINS = ['S04', 'S05', 'S06', 'S10', 'S11']   # b003_mains_femme.py : vraies mains de la dame, sans IA


def sans_etagere(ims):
    """S01 (18/11) : au milieu du plan, Grok fait apparaître une étagère à figurines en haut à droite (absente de la pièce).
    Quand elle est là, on remet le mur de la dernière image (mur violet uni) dans ce coin ; la tête est alors plus bas."""
    import numpy as np, cv2
    from PIL import Image
    ref = np.asarray(ims[-1], dtype=np.float32)
    m = np.zeros((1280, 720), np.float32); m[0:200, 455:720] = 1; m = cv2.GaussianBlur(m, (0, 0), 8)[..., None]
    out = []
    for im in ims:
        a = np.asarray(im, dtype=np.float32)
        if np.abs(a[0:120, 480:710] - ref[0:120, 480:710]).mean() > 12:
            a = a * (1 - m) + ref * m
        out.append(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    return out


def assembler():
    import av, numpy as np
    from PIL import Image
    neuf = {}
    for p in PLANS:
        a, ims = b003.images_plan(p)
        with av.open(str(b003.CLIPS / f'{p}-plan.mp4')) as c:   # dernière image = celle de Grok (leçon B008)
            for f in c.decode(video=0): der = f
        ims[-1] = der.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
        if p == 'S01' and ETAGERE: ims = sans_etagere(ims)
        neuf.update({a + i: im for i, im in enumerate(ims)})
    faits = []
    for p in MAINS:
        f = ZF / 'mains' / f'compo-{p}.npz'
        if f.exists():
            d = np.load(f); a0 = int(d['a0'])
            neuf.update({a0 + i: Image.fromarray(x) for i, x in enumerate(d['images'])}); faits.append(p)
    tmp = ZF / 'video.mp4'
    with av.open(str(v4.BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=b003.FPS); st.width, st.height, st.pix_fmt = b003.W, b003.H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB'))): out.mux(q)
        for q in st.encode(): out.mux(q)
    v4.codex_cles.archiver(v4.SORTIE); tmp.replace(v4.SORTIE)
    print('vidéo :', v4.SORTIE, '| plans femme :', PLANS, '| mains de la dame :', faits)


if __name__ == '__main__':
    b003.CLIPS.mkdir(parents=True, exist_ok=True)
    cmd, reste = (_argv[0] if _argv else ''), _argv[1:]
    if cmd == 'grok':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(b003.tirer, reste or PLANS): print(l, flush=True)
        print('dépense v4 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    elif cmd == 'dry':
        for p in reste or PLANS: print(b003.tirer(p, True))
    elif cmd == 'assembler': assembler()
    elif cmd == 'comparaison':
        v4.SORTIE = ICI / 'B003-version-finale-femme.mp4'; v4.comparaison()
    else: print(__doc__)
