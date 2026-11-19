"""Créa 5 — l'homme devient la femme A (19/11 nuit, ordre de Raji, voir b004_femme.py). Un seul plan avec l'homme : P06
(412-468, assis par terre avec notre petit garçon). Clés Codex prises dans NOTRE version validée (le petit garçon est déjà le
nôtre) : seul l'homme devient la femme A, même lumière / grain ; clés aux secondes entières (412, 440, 468), ancre 440 ; Grok 720p.
Plans de mains : `_outils/mains_femme.py B005 ...` (sans IA).
  python b005_femme.py cles | grok | dry | assembler
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI)); sys.path.insert(0, str(ICI.parent / 'B003-ardoise')); sys.path.insert(0, str(ICI.parent / 'B002-ardoise'))
_argv, sys.argv = sys.argv[1:], ['x']
import av, cv2, numpy as np
from PIL import Image, ImageDraw
import b005, codex_cles

F = b005.T / 'femme'
CLES, BRUTS, ORIG = F / 'cles', F / 'codex', F / 'orig'
b005.CLES, b005.CLIPS, b005.VERIF, b005.BRUTS = CLES, F / 'clips', F / 'verif', BRUTS
b005.REGISTRE, b005.PLAFOND, b005.PROJET = F / 'depenses.jsonl', 60.0, 'TDN-B005-femme'
A3 = ICI.parent / 'B003-ardoise' / '_travail' / 'ziad-femme' / 'v2'
MANNEQUIN_A, TETE_A = A3 / 'mannequin' / 'mannequin-A.png', A3 / 'mannequin' / 'tete-A.png'
MODELES = ICI.parent / 'B003-ardoise' / '_travail' / 'v4femme' / 'modeles'
BASE = ICI / 'B005-version-finale.mp4'
SORTIE = ICI / 'B005-version-finale-femme.mp4'
PLAN = 'P06'
ANCRE = 440
ANCRE_TETE = F / 'ancre-tete.png'
FEMME_A = ("an ordinary woman about 42 years old, not a model, with a round soft face, light freckles, fine lines and little make-up, "
           "honey-blond hair in a casual, slightly messy high ponytail with flyaway strands, in a navy-blue long-sleeve top")
b005.PLANS = [(p[0], p[1], p[2], {'femme', 'enfant'}, p[4], "On a blue towel on the floor by a window: " + FEMME_A + " sits next to "
               "a little boy in a light-blue outfit, a glowing transparent LED board with colourful neon drawings between them; she "
               "leans towards him and the board; handheld, exactly as the reference frames show.") if p[0] == PLAN else p for p in b005.PLANS]

PROMPT = (codex_cles.ENTETE + "Minimal local edit of this video frame (the first image). The composition must not change at all: "
          "same framing, every person, limb, hand, object and the little boy keep exactly the same position, size and pose. Change "
          "ONLY this: the adult man becomes OUR WOMAN, exactly the woman of the reference images: the same ordinary face (about 42, a "
          "round soft face with full cheeks, a slightly wide nose, light freckles, light grey-blue eyes, fine lines, slight under-eye "
          "bags, natural uneven skin, little or no make-up), the same honey-blond hair pulled back in a casual, slightly messy high "
          "ponytail with loose flyaway strands, small pearl stud earrings. She keeps EXACTLY the man's position, size, pose, head "
          "angle, gaze, expression, arms and hands, and the same navy-blue long-sleeve top; her bare legs are a woman's smooth legs in "
          "the same pose. Nothing of the man remains (no beard, no stubble, no short hair). The little boy, the board, its drawings, "
          "the towel and the room stay pixel-identical. LIGHT AND CAMERA: she is lit exactly like the man in THIS frame (same "
          "daylight from the window, same shadows, same white balance) with the same phone-video softness and grain; never sharper, "
          "cleaner or smoother than the rest of the frame; a normal mum, not a model, never waxy or doll-like. The other attached "
          "images, after the first one, are: OUR WOMAN filmed in another video; a close crop of her face. Use them ONLY for her "
          "identity, never for pose, light, clothes or framing. No added text, no logo, no watermark.")
P_ANCRE = (" The LAST attached image is a close crop of OUR WOMAN's head from another frame of this same shot, already edited: her "
           "face and hair must look EXACTLY the same here, only seen from this frame's angle.")


def tete(p_img, sortie, marge=0.55):
    bgr = cv2.imread(str(p_img)); h, w = bgr.shape[:2]
    d = cv2.FaceDetectorYN.create(str(MODELES / 'yunet.onnx'), '', (w, h), 0.6); d.setInputSize((w, h)); _, f = d.detect(bgr)
    if f is None: return False
    x, y, ww, hh = [int(v) for v in max(f, key=lambda r: r[2] * r[3])[:4]]; m = int(marge * max(ww, hh))
    cv2.imwrite(str(sortie), bgr[max(0, y - m):y + hh + m, max(0, x - m):x + ww + m]); return True


def images_base(ids):
    out, s = {}, set(ids)
    with av.open(str(BASE)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if i in s: out[i] = f.to_image().convert('RGB').resize((720, 1280))
            if i >= max(ids): break
    return out


def faire(k):
    brut = BRUTS / f'codex-{k:04d}.png'
    refs = [ORIG / f'base-{k:04d}.png', MANNEQUIN_A, TETE_A] + ([ANCRE_TETE] if k != ANCRE else [])
    r = b005.codex(brut, PROMPT + (P_ANCRE if k != ANCRE else ''), refs)
    if brut.exists():
        cible = CLES / f'cle-{k:04d}.png'; codex_cles.archiver(cible)
        Image.open(brut).convert('RGB').resize((720, 1280), Image.LANCZOS).save(cible)
        if k == ANCRE and not tete(cible, ANCRE_TETE): Image.open(cible).save(ANCRE_TETE)
    return f'{k} : {r}'


def cles():
    for d in (CLES, BRUTS, ORIG, F / 'clips', F / 'verif'): d.mkdir(parents=True, exist_ok=True)
    ks = b005.cles_plan(PLAN)
    for k, im in images_base(ks).items(): im.save(ORIG / f'base-{k:04d}.png')
    print(faire(ANCRE), flush=True)
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(faire, [k for k in ks if k != ANCRE]): print(l, flush=True)
    TW, TH = 240, 427; pl = Image.new('RGB', (TW * len(ks), TH * 2)); d = ImageDraw.Draw(pl)
    for j, k in enumerate(ks):
        pl.paste(Image.open(ORIG / f'base-{k:04d}.png').resize((TW, TH)), (j * TW, 0))
        if (CLES / f'cle-{k:04d}.png').exists(): pl.paste(Image.open(CLES / f'cle-{k:04d}.png').resize((TW, TH)), (j * TW, TH))
        d.text((j * TW + 3, 3), str(k), fill='red')
    pl.save(F / 'planche.jpg', quality=85); print(F / 'planche.jpg', ks)


PERSONNE_F = (" The same ordinary woman in every frame: the same round soft face with light freckles, the same honey-blond messy high "
              "ponytail, the same navy-blue top; real skin, never waxy or doll-like; her face keeps its shape, no morphing. The same "
              "little boy in every frame. The light stays that of the reference frames.")


def requete(pid):
    _, a, b, _, genre, desc = b005.plan(pid)
    return b005.cles_plan(pid), b005.duree(pid), desc + b005.INTRO + b005.GENRE[genre] + PERSONNE_F + FIXE + b005.FIN


# 19/11 nuit : 1er tirage, Grok zoomait sur la femme au milieu du plan puis revenait (mouvement médian 5,2 contre 2,8) -> bloqué.
FIXE = (" The camera barely moves: the framing stays that of the reference frames the whole time, no zoom in, no pan; the woman "
        "and the boy stay the same size and in the same place in the frame, only their natural small movements.")


b005.requete = requete


def assembler():
    neuf = {}
    if (b005.CLIPS / f'{PLAN}-plan.mp4').exists():
        a, ims = b005.images_plan(PLAN)
        with av.open(str(b005.CLIPS / f'{PLAN}-plan.mp4')) as c:
            for f in c.decode(video=0): der = f
        ims[-1] = der.to_image().convert('RGB').resize((b005.W, b005.H), Image.LANCZOS)
        neuf.update({a + i: im for i, im in enumerate(ims)})
    for f in sorted((F / 'mains').glob('compo-*.npz')) if (F / 'mains').exists() else []:
        d = np.load(f); a0 = int(d['a0']); neuf.update({a0 + i: Image.fromarray(x) for i, x in enumerate(d['images'])})
    tmp = F / 'video.mp4'
    with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=b005.FPS); st.width, st.height, st.pix_fmt = b005.W, b005.H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((b005.W, b005.H), Image.LANCZOS)
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB'))): out.mux(q)
        for q in st.encode(): out.mux(q)
    codex_cles.archiver(SORTIE); tmp.replace(SORTIE); print('vidéo :', SORTIE)


if __name__ == '__main__':
    cmd = _argv[0] if _argv else ''
    if cmd == 'cles': cles()
    elif cmd == 'grok':
        (F / 'clips').mkdir(parents=True, exist_ok=True); print(b005.tirer(PLAN)); print('dépense :', b005.depense_cumulee(), '/', b005.PLAFOND)
    elif cmd == 'dry': print(b005.tirer(PLAN, True))
    elif cmd == 'assembler': assembler()
    else: print(__doc__)
