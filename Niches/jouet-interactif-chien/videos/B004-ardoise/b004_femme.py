"""Créa 4 — l'homme devient la femme A (19/11 nuit, Raji : « fais le reste des créas en remplaçant le mannequin homme par la
femme », « jusqu'à 500 crédits », « ne me demande rien »). Méthode de la créa 3 v2 (validée « parfait ») :
- clés Codex dans les VRAIES images de la source : femme A (`B003-ardoise/_travail/ziad-femme/v2/mannequin/mannequin-A.png`),
  lumière / grain / expression de chaque image, tenue de la dame d'origine (haut gris ardoise) ; bouche fermée (plans parlants) ;
- une ancre pour toute la créa (934, de face) que les autres clés recopient ; contrôle taille de tête clé / source ;
- Grok 1.5 (Kie) 720p, clé de début et de fin, son natif sur la phrase française ;
- seuls les plans de l'homme qui parle changent ; les plans de mains passent par `_outils/mains_femme.py` (sans IA).
  python b004_femme.py cles [k ...] | planche | grok [P11 ...] | dry | assembler
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI)); sys.path.insert(0, str(ICI.parent / 'B003-ardoise')); sys.path.insert(0, str(ICI.parent / 'B002-ardoise'))
_argv, sys.argv = sys.argv[1:], ['x']
import av, cv2, numpy as np
from PIL import Image, ImageDraw
import b004, codex_cles

F = b004.T / 'femme'
CLES, BRUTS, ORIG = F / 'cles', F / 'codex', F / 'orig'
b004.CLES, b004.CLIPS, b004.VERIF, b004.BRUTS = CLES, F / 'clips', F / 'verif', BRUTS
b004.REGISTRE, b004.PLAFOND, b004.PROJET = F / 'depenses.jsonl', 300.0, 'TDN-B004-femme'
A3 = ICI.parent / 'B003-ardoise' / '_travail' / 'ziad-femme' / 'v2'
MANNEQUIN_A, TETE_A = A3 / 'mannequin' / 'mannequin-A.png', A3 / 'mannequin' / 'tete-A.png'
MODELES = ICI.parent / 'B003-ardoise' / '_travail' / 'v4femme' / 'modeles'
BASE = ICI / 'B004-version-finale.mp4'
SORTIE = ICI / 'B004-version-finale-femme.mp4'
PLANS = ['P11', 'P13', 'P15', 'P18', 'P20', 'P22', 'P23', 'P26']
ANCRE = 934
ANCRE_TETE = F / 'ancre-tete.png'

FEMME_A = ("an ordinary woman about 42 years old, not a model, with a round soft face, light freckles, fine lines and little make-up, "
           "honey-blond hair in a casual, slightly messy high ponytail with flyaway strands, in a plain slate-grey long-sleeve top")


def _desc(d):
    return d.replace(b004.HOMME, FEMME_A).replace(' behind him', ' behind her').replace(' his ', ' her ').replace(' he ', ' she ')


b004.PLANS = [(p[0], p[1], p[2], {'femme'}, p[4], _desc(p[5])) if p[0] in PLANS else p for p in b004.PLANS]

IDENTITE = (
    "2) the woman in this frame becomes OUR WOMAN, exactly the woman of the reference images: the same ordinary face (about 42 years "
    "old, a round soft face with full cheeks, a slightly wide nose, light freckles, light grey-blue eyes, fine lines on the forehead and "
    "around the eyes, slight under-eye bags, natural uneven skin, untidy natural eyebrows, little or no make-up), the same honey-blond "
    "hair pulled back in a casual, slightly messy high ponytail with loose flyaway strands, small pearl stud earrings. Nothing of the "
    "original woman's face or dark hair remains. She keeps EXACTLY the original woman's position, size, pose, head angle, gaze "
    "direction, eyebrows, eye opening and expression, and the original's exact clothes (the same slate-grey long-sleeve top), the same "
    "hands and whatever she holds, exactly as in the first image. Her head is exactly as big as the original woman's head in the first "
    "image. Where only part of her is visible (from behind, from the side), only that part changes; ")
BOUCHE = ("3) MOUTH: her lips are closed and relaxed, as just before she starts talking or just after she has finished her sentence; "
          "same head angle, gaze and expression otherwise; ")
LUMIERE = (
    "LIGHT AND CAMERA, the most important point: her face and hair are lit EXACTLY like the original woman in THIS frame (the same "
    "colour of light, the same direction and hardness, the same shadows, the same highlights, the same white balance), and they have "
    "exactly the same phone-video look as the rest of this frame: the same slight softness, noise and compression. Her face is NEVER "
    "sharper, cleaner, smoother, brighter or more evenly lit than the room around her. She is a normal mum filmed at home, not a model: "
    "never waxy, plastic, airbrushed or doll-like. ")
REFS = (" The other attached images, in order after the first one, are: OUR WOMAN filmed in another video; a close crop of her face. "
        "Use them ONLY for her identity (face shape, features, skin, freckles, eyes, hair colour and ponytail, earrings); never copy "
        "their pose, head angle, expression, light, colours, clothes, framing or background: the first image decides all of that. ")
REF_ANCRE = (" The LAST attached image is a close crop of OUR WOMAN's head from another frame of this same video, already edited: her "
             "face, hair and ponytail must look EXACTLY the same here, only seen from this frame's angle, pose, expression and light. ")


def cles_voulues():
    return sorted({k for p in PLANS for k in b004.cles_plan(p)})


def plan_de(k):
    return b004.plan_de(k)[0]


def tete(p_img, sortie, marge=0.55):
    bgr = cv2.imread(str(p_img)); h, w = bgr.shape[:2]
    d = cv2.FaceDetectorYN.create(str(MODELES / 'yunet.onnx'), '', (w, h), 0.6); d.setInputSize((w, h)); _, f = d.detect(bgr)
    if f is None: return None
    x, y, ww, hh = [int(v) for v in max(f, key=lambda r: r[2] * r[3])[:4]]
    if sortie is not None:
        m = int(marge * max(ww, hh)); cv2.imwrite(str(sortie), bgr[max(0, y - m):y + hh + m, max(0, x - m):x + ww + m])
    return (x, y, ww, hh)


def prompt(k):
    return (codex_cles.ENTETE + b004.K_DEBUT + IDENTITE + BOUCHE + LUMIERE + REFS + (REF_ANCRE if k != ANCRE else '') + b004.K_FIN)


def refs(k):
    return [ORIG / f'orig-{k:04d}.png', MANNEQUIN_A, TETE_A] + ([ANCRE_TETE] if k != ANCRE else [])


def faire(k, n=1):
    brut = BRUTS / f'codex-{k:04d}-e{n}.png'
    r = b004.codex(brut, prompt(k), refs(k))
    if not brut.exists(): return f'{k} ({plan_de(k)}) essai {n} : {r}'
    im = Image.open(brut).convert('RGB').resize((720, 1280), Image.LANCZOS)
    cand = CLES / f'cle-{k:04d}-candidat{n}.png'; im.save(cand)
    return f'{k} ({plan_de(k)}) essai {n} : {r}'


def controle(k, cand):
    """(cadrage pire %, dessins, rapport taille de tête clé/source ou None)"""
    b004_cles = b004.CLES; b004.CLES = ORIG
    try:
        pire, fid, _ = b004.score(k, Image.open(cand).convert('RGB'))
    finally:
        b004.CLES = b004_cles
    ts, tc = tete(ORIG / f'orig-{k:04d}.png', None), tete(cand, None)
    ratio = None if not ts or not tc else round(tc[2] / ts[2], 2)
    return pire, fid, ratio


def choisir(k):
    cands = sorted(CLES.glob(f'cle-{k:04d}-candidat*.png'))
    notes = []
    for c in cands:
        pire, fid, ratio = controle(k, c)
        mauvais = (pire > 2) + (fid < 0.5) + (ratio is not None and abs(ratio - 1) > 0.12)
        notes.append((mauvais, pire, -fid, c, ratio))
    if not notes: return None
    best = min(notes, key=lambda t: t[:3])
    cible = CLES / f'cle-{k:04d}.png'; codex_cles.archiver(cible); cible.write_bytes(best[3].read_bytes())
    return best


def cles(choix):
    for d in (CLES, BRUTS, F / 'clips', F / 'verif'): d.mkdir(parents=True, exist_ok=True)
    ids = choix or cles_voulues()
    manq = [k for k in ids if not (ORIG / f'orig-{k:04d}.png').exists()]
    if manq:
        for k, im in b004.images_source(manq).items(): im.save(ORIG / f'orig-{k:04d}.png')
    if ANCRE in ids or not ANCRE_TETE.exists():
        print(faire(ANCRE), flush=True); choisir(ANCRE); tete(CLES / f'cle-{ANCRE:04d}.png', ANCRE_TETE)
    reste = [k for k in ids if k != ANCRE]
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(faire, reste): print(l, flush=True)
    for k in reste:
        b = choisir(k)
        if b and b[0]:   # mauvais : un 2e essai
            print(f'{k} : 2e essai (écart {b[1]:.1f}, dessins {-b[2]:.2f}, tête {b[4]})', flush=True)
    a_refaire = [k for k in reste if (lambda b: b and b[0])(choisir(k))]
    if a_refaire:
        with ThreadPoolExecutor(4) as ex:
            for l in ex.map(lambda k: faire(k, 2), a_refaire): print(l, flush=True)
        for k in a_refaire:
            b = choisir(k); print(f'{k} : gardé {b[3].name} écart {b[1]:.1f} dessins {-b[2]:.2f} tête {b[4]}', flush=True)


def planche():
    ks = cles_voulues(); TW, TH = 180, 320
    pl = Image.new('RGB', (TW * 8, TH * 4 + 20), 'white'); d = ImageDraw.Draw(pl)
    for j, k in enumerate(ks):
        x, y = (j % 8) * TW, (j // 8) * TH * 2
        pl.paste(Image.open(ORIG / f'orig-{k:04d}.png').convert('RGB').resize((TW, TH)), (x, y))
        c = CLES / f'cle-{k:04d}.png'
        if c.exists(): pl.paste(Image.open(c).convert('RGB').resize((TW, TH)), (x, y + TH))
        d.text((x + 3, y + 3), f'{plan_de(k)} {k}', fill='red')
    pl.save(F / 'planche.jpg', quality=85); print(F / 'planche.jpg')


# ---------------------------------------------------------------- Grok
PAROLE_F = (" The glowing drawings stay exactly unchanged. She speaks French with natural, clearly articulated lip movements that "
            "match every syllable of her words; when she has finished her sentence she closes her mouth and keeps looking at the camera.")
PERSONNE_F = (" Same ordinary woman in every frame: the same round soft face with light freckles and fine lines, the same honey-blond "
              "messy high ponytail with flyaway strands, small pearl stud earrings, the same slate-grey long-sleeve top; real skin with "
              "pores, never smooth, waxy or doll-like; her face and head keep their shape and size while she moves, no morphing. The "
              "light on her face stays exactly that of the reference frames, with the same phone-video softness and grain.")


def requete(pid):
    _, a, b, _, genre, desc = b004.plan(pid)
    prompt = desc + b004.INTRO + (PAROLE_F if genre == 'parole' else b004.GENRE[genre]) + PERSONNE_F + b004.FIN
    if pid in b004.REPLIQUES:
        prompt += (f' She says in French, in a warm, natural, conversational female voice, exactly these words and nothing else: '
                   f'"{b004.REPLIQUES[pid]}" Only her voice: no music, no other sound.')
    return b004.cles_plan(pid), b004.duree(pid), prompt + FIXE.get(pid, '')


# 19/11 nuit : P18, Grok reculait la caméra au milieu du plan puis revenait d'un coup (saut 20) -> caméra bloquée.
FIXE = {'P18': (" The camera does not move at all: exactly the framing of both reference frames the whole time, no zoom out, no pan, "
                "the table and the woman stay the same size."),
        'P20': (" The camera does not move at all: exactly the framing of both reference frames the whole time, no pan, no zoom; "
                "she stays on the right side of the frame the whole time, the board stays on the left.")}
b004.requete = requete


def assembler():
    neuf = {}
    for p in PLANS:
        if not (b004.CLIPS / f'{p}-plan.mp4').exists(): continue
        a, ims = b004.images_plan(p)
        with av.open(str(b004.CLIPS / f'{p}-plan.mp4')) as c:
            for f in c.decode(video=0): der = f
        ims[-1] = der.to_image().convert('RGB').resize((b004.W, b004.H), Image.LANCZOS)
        neuf.update({a + i: im for i, im in enumerate(ims)})
    for f in sorted((F / 'mains').glob('compo-*.npz')) if (F / 'mains').exists() else []:
        d = np.load(f); a0 = int(d['a0']); neuf.update({a0 + i: Image.fromarray(x) for i, x in enumerate(d['images'])})
    tmp = F / 'video.mp4'
    with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=b004.FPS); st.width, st.height, st.pix_fmt = b004.W, b004.H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((b004.W, b004.H), Image.LANCZOS)
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB'))): out.mux(q)
        for q in st.encode(): out.mux(q)
    codex_cles.archiver(SORTIE); tmp.replace(SORTIE)
    print('vidéo :', SORTIE, '| plans femme :', [p for p in PLANS if (b004.CLIPS / f'{p}-plan.mp4').exists()])


if __name__ == '__main__':
    cmd, reste = (_argv[0] if _argv else ''), _argv[1:]
    if cmd == 'cles': cles([int(x) for x in reste])
    elif cmd == 'planche': planche()
    elif cmd == 'prompt': print(prompt(int(reste[0]))); print(refs(int(reste[0])))
    elif cmd == 'grok':
        (F / 'clips').mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(4) as ex:
            for l in ex.map(b004.tirer, reste or PLANS): print(l, flush=True)
        print('dépense créa 4 femme :', b004.depense_cumulee(), '/', b004.PLAFOND)
    elif cmd == 'dry':
        for p in reste or PLANS: print(b004.tirer(p, True))
    elif cmd == 'assembler': assembler()
    else: print(__doc__)
