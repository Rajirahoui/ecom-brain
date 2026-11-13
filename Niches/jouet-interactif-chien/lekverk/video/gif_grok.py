"""Refait le GIF de la fiche lekverk (main qui dessine sur l'ardoise) avec Grok Imagine 1.5 (kie.ai),
méthode du W2 : clés recolorées par Codex (seule la peau des mains change), un tirage Grok par plan
entre sa clé de début et sa clé de fin, puis remise au format d'origine (WebP 599 × 599, 50 images de 100 ms, en boucle).
Clé Kie : ~/.kie.env (hors vault, jamais affichée).
  python gif_grok.py cles        extrait les clés et les recolore par Codex (4 en parallèle)
  python gif_grok.py grok [id]   un tirage Grok par plan (PAYANT, ~1 s chacun), clips/<id>.mp4
  python gif_grok.py assembler   tdn-dessin-anime.webp + controle-original-vs-grok.jpg"""
import base64, json, os, shutil, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import av
from PIL import Image

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
SOURCE = RACINE / 'raw/concurrents/lekverk-2026-11-13/fiche/images/20_ezgif-1-ca7fbc4885.webp'
CLES, CLIPS = ICI / 'cles', ICI / 'clips'
WEBP = ICI / 'tdn-dessin-anime.webp'
CODEX = str(Path.home() / 'AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe')
FIN = ' Keep the same camera framing as the first frame, smooth natural hand motion, realistic hands, no text, no logo, no watermark.'

# Plans continus du GIF source (images incluses), relevés sur la planche des 50 images.
PLANS = [
    ('P1a', 0, 5, "Close-up of two hands plugging a white USB cable into a small grey power bank in front of a transparent acrylic LED drawing board with neon doodles (butterfly, flower, sun) on a white stand; at the end the LED strip lights up and the doodles glow brightly."),
    ('P1b', 6, 11, "The transparent LED drawing board glows with neon doodles (butterfly, flower, sun); the two hands slide down and leave the frame at the bottom, the camera stays still."),
    ('P2', 12, 13, "Wide angle: a hand holding a white marker starts a green neon line on a transparent LED board lying flat on a grey marble table."),
    ('P3', 14, 19, "Top-down close-up: a hand draws green neon leaves with a white marker on a glowing transparent LED board on grey marble."),
    ('P4', 20, 27, "A hand draws a small peach neon circle above the green leaves, then lifts the white marker away out of frame."),
    ('P5', 28, 32, "A hand draws the first purple neon petal around the peach center with a white marker."),
    ('P6', 33, 35, "A hand keeps drawing purple neon petals of a flower with a white marker."),
    ('P7', 36, 41, "A hand finishes a purple neon flower with a peach center and green leaves."),
    ('P8', 42, 46, "A hand draws an orange and yellow neon spiral sun above a purple flower with peach-filled petals."),
    ('P9', 47, 49, "A hand draws orange and yellow neon sun rays around the spiral sun."),
]
SANS_MAINS = {11, 27, 49}   # aucune main visible : l'image d'origine est gardée telle quelle (49 : Nano Banana inventait des mains)

def images_source():
    im = Image.open(SOURCE); out = []
    for i in range(im.n_frames):
        im.seek(i); out.append(im.convert('RGB'))
    return out

def cle_kie():
    return dict(l.split('=', 1) for l in open(os.path.expanduser('~/.kie.env')).read().split('\n') if '=' in l)['KIE_API_KEY'].strip()

def api(url, corps=None, essais=4):
    for n in range(essais):   # relance sur coupure réseau (SSL EOF vu le 13/11 avec 8 envois en parallèle)
        try:
            r = urllib.request.Request(url, data=json.dumps(corps).encode() if corps is not None else None,
                                       headers={'Authorization': f'Bearer {cle_kie()}', 'Content-Type': 'application/json'})
            return json.load(urllib.request.urlopen(r, timeout=300))
        except OSError:
            if n == essais - 1: raise
            time.sleep(4 * (n + 1))

def recolorer(i):
    sortie, brut = CLES / f'kie-{i:02d}.png', CLES / f'codex-{i:02d}.png'
    if sortie.exists(): return f'{i} : déjà là'
    orig = CLES / f'orig-{i:02d}.png'
    if i in SANS_MAINS:
        Image.open(orig).resize((720, 720), Image.LANCZOS).save(sortie); return f'{i} : sans mains, original gardé'
    # 13/11 23h : quota Codex épuisé jusqu'au 14/11 2h28 -> retouche par Kie (Nano Banana Edit, ~4 crédits, ~25 s).
    u = televerser(orig)
    rep = api('https://api.kie.ai/api/v1/jobs/createTask', {'model': 'google/nano-banana-edit', 'input': {
        'prompt': ("Edit this photo: change ONLY the skin color of the hands to medium-dark brown skin with short natural nails, same hand pose "
                   "and fingers. Keep every other pixel identical: same framing, same white markers, same glowing neon drawings exactly as they are, "
                   "same board, same table, same light. No text, no logo."),
        'image_urls': [u], 'output_format': 'png', 'image_size': '1:1'}})
    t = rep['data']['taskId']
    for _ in range(90):
        time.sleep(5)
        d = api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], brut)
            Image.open(brut).convert('RGB').resize((720, 720), Image.LANCZOS).save(sortie); return f'{i} : OK (Kie)'
        if d.get('state') == 'fail': return f"{i} : ÉCHEC Kie {d.get('failMsg')}"
    return f'{i} : délai dépassé'
    brief = CLES / f'brief-{i:02d}.txt'
    brief.write_text("Recreate this exact video frame as faithfully as possible: same square framing, same camera angle, same light, "
                     "same transparent acrylic LED board, same glowing neon drawings exactly as they are (same strokes, same colors, nothing added "
                     "or removed), same white markers, same table, same plants and objects in the same places. Only change: the hands now have very "
                     "fair, light pink skin with short natural nails, same hand pose and same fingers. Photorealistic, no text, no logo.", encoding='utf-8')
    r = subprocess.run(['bash', str(RACINE / '_Scripts/codex_image_cli.sh'), str(brut), str(brief), str(orig)],
                       env=dict(os.environ, CODEX_BIN=CODEX), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if not brut.exists(): return f'{i} : ÉCHEC {(r.stdout + r.stderr).strip()[-200:]}'
    Image.open(brut).convert('RGB').resize((720, 720), Image.LANCZOS).save(sortie)
    return f'{i} : OK'

def cles():
    CLES.mkdir(exist_ok=True); src = images_source()
    ids = sorted({a for _, a, _, _ in PLANS} | {b for _, _, b, _ in PLANS})
    for i in ids: src[i].save(CLES / f'orig-{i:02d}.png')
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(recolorer, ids): print(l, flush=True)

def televerser(p):
    b64 = 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode()
    return api('https://kieai.redpandaai.co/api/file-base64-upload', {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': p.name})['data']['downloadUrl']

def grok(choix):
    CLIPS.mkdir(exist_ok=True)
    print('solde avant :', api('https://api.kie.ai/api/v1/chat/credit').get('data'))
    taches = {}
    for pid, a, b, prompt in PLANS:
        if choix and pid not in choix: continue
        if (CLIPS / f'{pid}.mp4').exists() and not choix: continue
        u1, u2 = televerser(CLES / f'kie-{a:02d}.png'), televerser(CLES / f'kie-{b:02d}.png')
        corps = {'model': 'grok-imagine-video-1-5-preview', 'input': {
            'prompt': prompt + FIN, 'image_urls': [u1], 'first_frame_url': u1, 'last_frame_url': u2,
            'aspect_ratio': '1:1', 'resolution': '720p', 'duration': 1, 'enable_audio': False}}
        rep = api('https://api.kie.ai/api/v1/jobs/createTask', corps)
        if rep.get('code') != 200: print(pid, 'REFUS', rep); continue
        taches[pid] = rep['data']['taskId']; print(pid, 'lancé', taches[pid], flush=True)
    while taches:
        time.sleep(8)
        for pid, t in list(taches.items()):
            d = api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
            if d.get('state') == 'success':
                urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], CLIPS / f'{pid}.mp4')
                print(pid, 'RÉUSSI', d.get('creditsConsumed'), 'crédits', flush=True); del taches[pid]
            elif d.get('state') == 'fail':
                print(pid, 'ÉCHEC', d.get('failMsg'), flush=True); del taches[pid]
    print('solde après :', api('https://api.kie.ai/api/v1/chat/credit').get('data'))

def assembler():
    """Chaque plan Grok est ramené à son nombre d'images d'origine (échantillonnage régulier, début et fin compris)."""
    finales = []
    for pid, a, b, _ in PLANS:
        with av.open(str(CLIPS / f'{pid}.mp4')) as c:
            imgs = [f.to_image() for f in c.decode(video=0)]
        # Grok ne respecte pas toujours l'image de fin : le plan commence et finit exactement sur ses clés,
        # Grok ne fournit que les images intermédiaires (prises à l'intérieur du clip).
        n = b - a + 1
        milieu = [imgs[1 + round(k * (len(imgs) - 3) / max(1, n - 3))] for k in range(n - 2)] if n > 2 else []
        plan = [Image.open(CLES / f'kie-{a:02d}.png')] + milieu + [Image.open(CLES / f'kie-{b:02d}.png')]
        finales += [x.convert('RGB').resize((599, 599), Image.LANCZOS) for x in plan]
    assert len(finales) == 50, len(finales)
    finales[0].save(WEBP, save_all=True, append_images=finales[1:], duration=100, loop=0, quality=82, method=6)
    src = images_source(); T = 180
    planche = Image.new('RGB', (T * 10, T * 10), 'white')
    for i in range(50):
        x, y = (i % 10) * T, (i // 10) * 2 * T
        planche.paste(src[i].resize((T, T)), (x, y)); planche.paste(finales[i].resize((T, T)), (x, y + T))
    planche.save(ICI / 'controle-original-vs-grok.jpg', quality=80)
    print('webp :', WEBP, WEBP.stat().st_size // 1024, 'Ko, 50 images de 100 ms')

if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == 'cles': cles()
    elif a == 'grok': grok(set(sys.argv[2:]))
    elif a == 'assembler': assembler()
    else: print(__doc__)
