"""Créa 3 — femme v2 (18/11, 23h50). Raji sur la v1 : « la femme n'est pas du tout réaliste ». Causes mesurées : planche
personnage faite en studio (lumière égale, peau parfaite, visage de mannequin) -> visage collé, plus net que la vidéo.
v2 : mannequin A validé par Raji (« la A parfait »), créé DIRECTEMENT dans la vraie image 1131 (lumière, grain, expression de
la vidéo) : `_travail/ziad-femme/v2/mannequin/mannequin-A.png`. Toutes les clés le prennent pour référence d'identité, avec la
consigne de reprendre la lumière et le rendu téléphone de CHAQUE image. Codex (gratuit). « refais juste les scènes de la femme ».
  python b003_femme_v2.py cles [k ...] | planche
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_argv, sys.argv = sys.argv[1:], ['x']
import cv2, numpy as np
from PIL import Image, ImageDraw
import b003, codex_cles

V2 = b003.T / 'ziad-femme' / 'v2'
CLES, BRUTS = V2 / 'cles', V2 / 'codex'
ORIG = b003.T / 'v4femme' / 'cles'
MANNEQUIN_A = V2 / 'mannequin' / 'mannequin-A.png'
TETE_A = V2 / 'mannequin' / 'tete-A.png'
MODELES = b003.T / 'v4femme' / 'modeles'
PLANS = {'S01': [0, 120], 'S03': [187, 201, 215, 229, 243], 'S20': [1131, 1254]}
PAROLE = {0, 120, 1131, 1254}
ANCRE = {'S01': 120, 'S03': 215, 'S20': 1131}   # S03 : 187 sortait la tête tournée vers la caméra -> ancre = 215 (profil juste)

IDENTITE = (
    "2) the woman in this frame becomes OUR WOMAN, exactly the woman of the reference images: the same ordinary face (about 42 years "
    "old, a round soft face with full cheeks, a slightly wide nose, light freckles, light grey-blue eyes, fine lines on the forehead and "
    "around the eyes, slight under-eye bags, natural uneven skin, untidy natural eyebrows, little or no make-up), the same honey-blond "
    "hair pulled back in a casual, slightly messy high ponytail with loose flyaway strands, small pearl stud earrings. Nothing of the "
    "original woman's face remains. She keeps EXACTLY the original woman's position, size, pose, head angle, gaze direction, eyebrows, "
    "eye opening and expression, and the original's clothes (the same blue long-sleeve top), the same hands, watch, ring and whatever "
    "she holds, exactly as in the first image. Where the original's long dark hair covered the background, the furniture or her top, "
    "show what is naturally behind it. Where only part of her is visible, only that part changes; ")
BOUCHE = ("3) MOUTH: her lips are closed and relaxed, as just before she starts talking or just after she has finished her sentence; "
          "same head angle, gaze and expression otherwise; ")
LUMIERE = (
    "LIGHT AND CAMERA, the most important point: her face and hair are lit EXACTLY like the original woman in THIS frame (the same "
    "colour of light, the same direction and hardness, the same shadows, the same highlights, the same white balance and colour cast), "
    "and they have exactly the same phone-video look as the rest of this frame: the same slight softness, noise and compression. Her "
    "face is NEVER sharper, cleaner, smoother, brighter or more evenly lit than the room around her. She is a normal mum filmed at home "
    "by a friend, not a model: never waxy, plastic, airbrushed or doll-like. ")
REFS = (" The other attached images, in order after the first one, are: OUR WOMAN filmed in another shot of this same video; a close "
        "crop of her face. Use them ONLY for her identity (face shape, features, skin, freckles, eyes, hair colour and ponytail, "
        "earrings); never copy their pose, head angle, expression, light, colours, framing or background: the first image decides all "
        "of that. ")
REF_ANCRE = (" The LAST attached image is a close crop of OUR WOMAN's head from another frame of this same shot, already edited: her "
             "face, hair and ponytail must look EXACTLY the same here, only seen from this frame's angle, pose, expression and light. ")
# 19/11 : la clé 187 a été refusée par Codex (« sexual ») à cause du tableau noir et blanc (silhouette nue). Comme ziad : on
# envoie l'image avec le tableau masqué (`entrees/entree-XXXX.png`), puis le vrai tableau de la source est recollé (masque de ziad).
ENTREES = b003.T / 'ziad-femme' / 'entrees'
CADRE_S03 = (" The framed picture on the right shows a plain blank light card inside its mat: leave the frame and that blank card "
             "exactly as they are, add nothing in it. ")


def plan_de(k):
    return next(p for p, ks in PLANS.items() if k in ks)


def tete(p_img, sortie, marge=0.55):
    bgr = cv2.imread(str(p_img)); h, w = bgr.shape[:2]
    d = cv2.FaceDetectorYN.create(str(MODELES / 'yunet.onnx'), '', (w, h), 0.6); d.setInputSize((w, h)); _, f = d.detect(bgr)
    if f is None: return False
    x, y, ww, hh = [int(v) for v in max(f, key=lambda r: r[2] * r[3])[:4]]; m = int(marge * max(ww, hh))
    cv2.imwrite(str(sortie), bgr[max(0, y - m):y + hh + m, max(0, x - m):x + ww + m]); return True


POSE_S03 = (" POSE, very important: exactly like the original woman in the first image, she is seen in PROFILE from her left side, "
            "her head bowed, her eyes looking DOWN at the tip of her marker on the board, her mouth closed, concentrating on her "
            "drawing; she never looks up, never turns towards the camera, never opens her mouth. The glowing drawing on the board "
            "stays exactly the white lines of the first image: nothing coloured, nothing added. ")


def prompt(k):
    pid = plan_de(k)
    if k == 1131:   # l'ancre de S20 = le mannequin A validé, seule la bouche se ferme
        return (codex_cles.ENTETE + "Minimal local edit of this photo: change ONLY her mouth: her lips are closed and relaxed, as just "
                "before she starts talking; her face, eyes, eyebrows, hair, skin, light, colours, grain, framing and everything else stay "
                "pixel-identical. Never waxy or plastic. No added text.")
    return (codex_cles.ENTETE + b003.K_DEBUT + IDENTITE + (BOUCHE if k in PAROLE else '') + LUMIERE + REFS
            + (REF_ANCRE if k != ANCRE[pid] else '') + (CADRE_S03 + POSE_S03 if pid == 'S03' else '') + b003.K_FIN)


def refs(k):
    pid = plan_de(k)
    if k == 1131: return [MANNEQUIN_A]
    r = [(ENTREES / f'entree-{k:04d}.png') if pid == 'S03' else (ORIG / f'orig-{k:04d}.png'), MANNEQUIN_A, TETE_A]
    if k != ANCRE[pid]: r.append(V2 / f'ancre-tete-{pid}.png')
    return r


def faire(k):
    pid = plan_de(k); brut = BRUTS / f'codex-{k:04d}.png'
    r = b003.codex(brut, prompt(k), refs(k))
    if not brut.exists(): return f'{k} ({pid}) : {r}'
    cible = CLES / f'cle-{k:04d}.png'; codex_cles.archiver(cible)
    im = Image.open(brut).convert('RGB').resize((720, 1280), Image.LANCZOS)
    if pid == 'S03':   # le vrai tableau de la source, recollé
        m = (np.asarray(Image.open(ENTREES / f'masque-tableau-{k:04d}.png')) > 0).astype(np.uint8)
        m = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]
        src = np.asarray(Image.open(ORIG / f'orig-{k:04d}.png').convert('RGB'), dtype=np.float32)
        im = Image.fromarray((np.asarray(im, dtype=np.float32) * (1 - m) + src * m).astype(np.uint8))
    im.save(cible)
    if k == ANCRE[pid] and not tete(cible, V2 / f'ancre-tete-{pid}.png'):   # profil non détecté : l'image entière sert d'ancre
        Image.open(cible).save(V2 / f'ancre-tete-{pid}.png')
    return f'{k} ({pid}) : {r}'


def cles(choix):
    for d in (CLES, BRUTS): d.mkdir(parents=True, exist_ok=True)
    if not TETE_A.exists(): tete(MANNEQUIN_A, TETE_A)
    ids = sorted(set(choix or [k for ks in PLANS.values() for k in ks]))
    manq = [k for k in ids if not (ORIG / f'orig-{k:04d}.png').exists()]
    if manq:
        for k, im in b003.images_source(manq).items(): im.save(ORIG / f'orig-{k:04d}.png')
    ancres = [k for k in ids if k in ANCRE.values()]
    for lot in (ancres, [k for k in ids if k not in ancres]):
        with ThreadPoolExecutor(4) as ex:
            for l in ex.map(faire, lot): print(l, flush=True)


def planche():
    TW, TH = 270, 480; ks = [k for v in PLANS.values() for k in v]
    pl = Image.new('RGB', (TW * len(ks), TH * 2 + 30), 'white'); d = ImageDraw.Draw(pl)
    for j, k in enumerate(ks):
        pl.paste(Image.open(ORIG / f'orig-{k:04d}.png').convert('RGB').resize((TW, TH)), (j * TW, 30))
        c = CLES / f'cle-{k:04d}.png'
        if c.exists(): pl.paste(Image.open(c).convert('RGB').resize((TW, TH)), (j * TW, 30 + TH))
        d.text((j * TW + 5, 8), f'{plan_de(k)} image {k}', fill='black')
    pl.save(V2 / 'planche-v2.jpg', quality=88); print(V2 / 'planche-v2.jpg')


if __name__ == '__main__':
    cmd, reste = (_argv[0] if _argv else ''), _argv[1:]
    if cmd == 'cles': cles([int(x) for x in reste])
    elif cmd == 'planche': planche()
    elif cmd == 'prompt': print(prompt(int(reste[0]))); print(refs(int(reste[0])))
    else: print(__doc__)
