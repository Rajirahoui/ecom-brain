"""Créa B001 (ardoise lumineuse, Tildane) refaite d'après la pub Lekverk 1092338343698191, avec Grok Imagine 1.5 (kie.ai).
Méthode des vidéos W2/W4/W6 de la balle : une image clé environ toutes les secondes, retouchée par Nano Banana Edit
(texte norvégien retiré, personnes changées), puis un tirage Grok d'1 s entre deux clés voisines, recalé exactement
sur la durée d'origine. Mêmes plans, mêmes cadrages, mêmes durées (645 images à 25 i/s, 25,8 s) : la voix off française,
ajoutée ensuite, tombe sur les mêmes plans que la voix d'origine (voir voix-off-FR.md). Vidéo sans son.
Clé Kie : ~/.kie.env (hors vault, jamais affichée). Travail dans _travail/ (ignoré par git).
  python b001.py cles [ids]     extrait et retouche les clés (PAYANT, ~4 crédits chacune) ; 'ancre' = la clé de référence seule
  python b001.py grok [segs]    un tirage Grok d'1 s par segment (PAYANT)
  python b001.py assembler      tdn-B001-ardoise.mp4 + planche de contrôle"""
import base64, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import av
from PIL import Image

ICI = Path(__file__).resolve().parent
T = ICI / '_travail'
SOURCE = T / 'source' / 'lekverk-1092338343698191.mp4'
CLES, CLIPS = T / 'cles', T / 'clips'
SORTIE = ICI / 'tdn-B001-ardoise.mp4'
W, H, FPS = 720, 1280, 25
ANCRE = 225   # enfant bien visible (pull, cheveux, mains) : référence d'apparence pour toutes les autres clés

# Plans d'origine (première et dernière image incluses), relevés par détection des coupes ; une phrase de voix off par plan.
PLANS = [
    ('P1', 0, 43, False, "Close-up of a glowing transparent acrylic LED drawing board covered with purple neon doodles; an adult hand holds a white power bank cable at the top right; handheld phone camera."),
    ('P2', 44, 175, True, "A glowing transparent LED drawing board with yellow, purple and blue neon doodles stands on a grey striped blanket; a toddler in a light blue sweater comes in from the right and touches the board; handheld phone camera."),
    ('P3', 176, 295, True, "A toddler in a light blue sweater draws with a marker on a glowing transparent LED drawing board on a striped blanket, colorful markers lying in front; handheld phone camera."),
    ('P4', 296, 387, True, "A toddler in a light blue sweater wipes the transparent LED board clean with a grey cloth, then starts drawing again with a blue marker; handheld phone camera."),
    ('P5', 388, 475, True, "A toddler in a light blue sweater draws a neon rainbow on a glowing transparent LED drawing board, many colorful markers lying in front; handheld phone camera."),
    ('P6', 476, 572, True, "The glowing transparent LED drawing board with neon doodles stands on a striped blanket near a large dark plant pot, warm light beam on the wall, a toddler in a light blue sweater at the right edge; slow handheld camera move."),
    ('P7', 573, 644, False, "On a wooden floor in front of a transparent LED drawing board, an adult hand places colorful markers in a neat row; handheld phone camera."),
]
# Consignes propres à un segment (14/11, après contrôle de la v1) : Grok faisait entrer l'enfant trop tôt dans P2
# et dessinait un bras géant à manche multicolore en fin de P2.
CONSIGNES_SEGMENT = {
    'P2s1': "Static shot of a glowing transparent LED drawing board with yellow, purple and blue neon doodles standing on a grey striped blanket. Nobody in the frame: no person, no hand, no arm. Only a very slight handheld camera movement.",
    'P2s2': "A glowing transparent LED drawing board with yellow, purple and blue neon doodles on a grey striped blanket. Nobody in the frame until the very last moment, when only a small toddler hand in a plain light blue sleeve appears at the bottom right edge. Slight handheld camera movement.",
    'P2s4': "A glowing transparent LED drawing board with neon doodles on a grey striped blanket; a toddler in plain light sky-blue pajamas stays at the right edge of the frame, only the head and one small hand visible, gently touching the board. Sleeves are plain light blue only. No other person, no extra arm.",
    'P2s5': "A glowing transparent LED drawing board with neon doodles on a grey striped blanket; a toddler in plain light sky-blue pajamas at the right edge of the frame, only one small hand visible near the board. Sleeves are plain light blue only. No other person, no extra arm, no large head in the foreground.",
}
FIN = ' Keep exactly the same camera framing as the first frame, natural realistic motion, realistic hands, no text, no captions, no logo, no watermark.'

_DEBUT = (
    "Minimal local edit of this video frame (the first image). The composition must not change at all: every person, arm and hand "
    "keeps exactly the same position, size, pose and cropping as in the original, including people cut off at the edge of the frame. "
    "Do not add, remove or move any person, arm, hand or object. "
    "Change ONLY these things: "
    "1) remove every text overlay completely (subtitle words, captions, white label boxes) and fill that area with the background "
    "that is around it (blanket, floor or wall), never with a hand, arm or person; ")
_FIN_PROMPT = (
    "Everything else stays pixel-identical: same framing and camera angle, same transparent LED drawing board, the glowing neon "
    "drawings exactly as they are (same strokes, same colors), same markers, same striped blanket, same floor, furniture and light. "
    "No text, no logo.")
PROMPT_ENFANT = _DEBUT + (
    "2) ONLY IF a toddler (or part of a toddler) is visible: the toddler gets warm medium-brown skin and dark brown curly hair, same head shape and same hair length; "
    "3) the toddler's yellow patterned pajamas (top AND pants) become plain light sky-blue pajamas, same folds and fit. If no toddler is visible, do not add one. ") + _FIN_PROMPT
PROMPT_ADULTE = _DEBUT + (
    "2) ONLY IF an adult hand is already visible: that hand gets medium-dark brown skin with short natural nails, same pose and same fingers. If no hand is visible, do not add one. ") + _FIN_PROMPT
PROMPT_REF = (" The second image is the reference for the toddler's new look: match exactly its skin tone, dark curly hair and light blue pajamas. Use it ONLY for colors, never for position, size or pose.")


def cle_kie():
    return dict(l.split('=', 1) for l in open(os.path.expanduser('~/.kie.env')).read().split('\n') if '=' in l)['KIE_API_KEY'].strip()


def api(url, corps=None, essais=4):
    for n in range(essais):   # relance sur coupure réseau
        try:
            r = urllib.request.Request(url, data=json.dumps(corps).encode() if corps is not None else None,
                                       headers={'Authorization': f'Bearer {cle_kie()}', 'Content-Type': 'application/json'})
            return json.load(urllib.request.urlopen(r, timeout=300))
        except OSError:
            if n == essais - 1: raise
            time.sleep(4 * (n + 1))


def televerser(p):
    b64 = 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode()
    return api('https://kieai.redpandaai.co/api/file-base64-upload', {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': p.name})['data']['downloadUrl']


def attendre(t, cible, conv):
    for _ in range(120):
        time.sleep(5)
        d = api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], cible); conv(); return f"OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail': return f"ÉCHEC {d.get('failMsg')}"
    return 'délai dépassé'


def segments():
    """Clés de chaque plan : début, fin, et une clé environ toutes les 25 images entre les deux."""
    out = []
    for pid, a, b, enfant, prompt in PLANS:
        n = max(1, round((b - a) / 25))
        ks = [a + round(k * (b - a) / n) for k in range(n + 1)]
        for k in range(n):
            sid = f'{pid}s{k + 1}'
            out.append({'id': sid, 'plan': pid, 'ka': ks[k], 'kb': ks[k + 1], 'fin_plan': k == n - 1, 'enfant': enfant,
                        'prompt': CONSIGNES_SEGMENT.get(sid, prompt)})
    return out


def toutes_cles():
    return sorted({s['ka'] for s in segments()} | {s['kb'] for s in segments()})


def images_source():
    with av.open(str(SOURCE)) as c:
        return [f.to_image().convert('RGB') for f in c.decode(video=0)]


def retoucher(i):
    sortie, brut, orig = CLES / f'cle-{i:03d}.png', CLES / f'kie-{i:03d}.png', CLES / f'orig-{i:03d}.png'
    if sortie.exists(): return f'{i} : déjà là'
    enfant = any(a <= i <= b and e for _, a, b, e, _ in PLANS)
    urls, prompt = [televerser(orig)], (PROMPT_ENFANT if enfant else PROMPT_ADULTE)
    if False and enfant and i != ANCRE:   # 14/11 : la référence faisait recopier la POSE de l'enfant (clés 176, 247, 271, 295) -> description seule
        urls.append(televerser(CLES / f'cle-{ANCRE:03d}.png')); prompt += PROMPT_REF
    rep = api('https://api.kie.ai/api/v1/jobs/createTask', {'model': 'google/nano-banana-edit', 'input': {
        'prompt': prompt, 'image_urls': urls, 'output_format': 'png', 'image_size': '9:16'}})
    if rep.get('code') != 200: return f'{i} : REFUS {rep}'
    r = attendre(rep['data']['taskId'], brut, lambda: Image.open(brut).convert('RGB').resize((W, H), Image.LANCZOS).save(sortie))
    return f'{i} : {r}'


def cles(choix):
    CLES.mkdir(parents=True, exist_ok=True)
    src = images_source(); assert len(src) == 645, len(src)
    ids = [ANCRE] if choix == {'ancre'} else ([int(x) for x in choix] if choix else toutes_cles())
    for i in set(ids) | {ANCRE}:
        if not (CLES / f'orig-{i:03d}.png').exists(): src[i].save(CLES / f'orig-{i:03d}.png')
    if ANCRE in ids: print(retoucher(ANCRE), flush=True); ids = [i for i in ids if i != ANCRE]
    if not (CLES / f'cle-{ANCRE:03d}.png').exists(): sys.exit("clé d'ancrage absente : lancer d'abord 'cles ancre'")
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(retoucher, ids): print(l, flush=True)


def tirer(s):
    sortie = CLIPS / f"{s['id']}.mp4"
    if sortie.exists(): return f"{s['id']} : déjà là"
    u1, u2 = televerser(CLES / f"cle-{s['ka']:03d}.png"), televerser(CLES / f"cle-{s['kb']:03d}.png")
    rep = api('https://api.kie.ai/api/v1/jobs/createTask', {'model': 'grok-imagine-video-1-5-preview', 'input': {
        'prompt': s['prompt'] + FIN, 'image_urls': [u1], 'first_frame_url': u1, 'last_frame_url': u2,
        'aspect_ratio': '9:16', 'resolution': '720p', 'duration': 1, 'enable_audio': False}})
    if rep.get('code') != 200: return f"{s['id']} : REFUS {rep}"
    return f"{s['id']} : " + attendre(rep['data']['taskId'], sortie, lambda: None)


def grok(choix):
    CLIPS.mkdir(parents=True, exist_ok=True)
    print('solde avant :', api('https://api.kie.ai/api/v1/chat/credit').get('data'), flush=True)
    segs = [s for s in segments() if not choix or s['id'] in choix or s['plan'] in choix]
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(tirer, segs): print(l, flush=True)
    print('solde après :', api('https://api.kie.ai/api/v1/chat/credit').get('data'), flush=True)


def assembler():
    """Chaque segment = sa clé de début + les images intérieures de Grok, ramenées au nombre d'images d'origine ;
    la dernière image d'un plan est sa clé de fin. Total : 645 images, coupes aux mêmes images que l'original."""
    finales = []
    for s in segments():
        with av.open(str(CLIPS / f"{s['id']}.mp4")) as c:
            imgs = [f.to_image().convert('RGB') for f in c.decode(video=0)]
        n = s['kb'] - s['ka'] - 1   # images intérieures à fournir
        inter = imgs[1:-1] or imgs
        milieu = [inter[round(k * (len(inter) - 1) / max(1, n - 1))] for k in range(n)] if n > 0 else []
        finales += [Image.open(CLES / f"cle-{s['ka']:03d}.png")] + milieu
        if s['fin_plan']: finales.append(Image.open(CLES / f"cle-{s['kb']:03d}.png"))
    assert len(finales) == 645, len(finales)
    with av.open(str(SORTIE), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H, 'yuv420p'; st.options = {'crf': '18'}
        for im in finales:
            for p in st.encode(av.VideoFrame.from_image(im.convert('RGB').resize((W, H), Image.LANCZOS))): out.mux(p)
        for p in st.encode(): out.mux(p)
    src = images_source(); TW, TH = 120, 213; pas = list(range(0, 645, 25)) + [644]
    planche = Image.new('RGB', (TW * len(pas), TH * 2), 'white')
    for j, i in enumerate(pas):
        planche.paste(src[i].resize((TW, TH)), (j * TW, 0)); planche.paste(finales[i].resize((TW, TH)), (j * TW, TH))
    planche.save(T / 'controle-original-vs-B001.jpg', quality=82)
    print('vidéo :', SORTIE, SORTIE.stat().st_size // 1024, 'Ko, 645 images à 25 i/s, sans son')


if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == 'cles': cles(set(sys.argv[2:]))
    elif a == 'grok': grok(set(sys.argv[2:]))
    elif a == 'assembler': assembler()
    elif a == 'plan':
        for s in segments(): print(s['id'], s['ka'], s['kb'], s['fin_plan'])
        print(len(segments()), 'segments,', len(toutes_cles()), 'clés')
    else: print(__doc__)
