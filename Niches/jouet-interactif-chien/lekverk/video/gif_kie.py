"""Refait le GIF de la fiche lekverk (main qui dessine sur l'ardoise) avec Wan 2.7 Video Edit (kie.ai),
puis le remet au format d'origine : WebP animé 599 × 599, 50 images de 100 ms, en boucle.
Consigne de Raji (13/11) : même vidéo, seule la couleur de peau des mains change.

Clé : KIE_API_KEY dans ~/.kie.env (hors vault, jamais affichée).
  python gif_kie.py preparer          source-720.mp4 depuis le WebP du concurrent (gratuit)
  python gif_kie.py lancer [--dry]    téléverse, lance la tâche (PAYANT), suit, télécharge sortie-wan.mp4
  python gif_kie.py finir             sortie-wan.mp4 -> tdn-dessin-anime.webp (+ planche de contrôle)"""
import base64, json, os, sys, time, urllib.request
from pathlib import Path
import av
from PIL import Image

ICI = Path(__file__).resolve().parent
SOURCE = ICI.parents[3] / 'raw/concurrents/lekverk-2026-11-13/fiche/images/20_ezgif-1-ca7fbc4885.webp'
MP4_SOURCE, MP4_SORTIE, WEBP = ICI / 'source-720.mp4', ICI / 'sortie-wan.mp4', ICI / 'tdn-dessin-anime.webp'
COTE, N, DUREE_MS = 599, 50, 100     # format d'origine

def cle():
    env = dict(l.split('=', 1) for l in open(os.path.expanduser('~/.kie.env')).read().split('\n') if '=' in l)
    return env['KIE_API_KEY'].strip()

def api(url, corps=None, k=None):
    r = urllib.request.Request(url, data=json.dumps(corps).encode() if corps is not None else None,
                               headers={'Authorization': f'Bearer {k or cle()}', 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=300))

def images_source():
    im = Image.open(SOURCE); out = []
    for i in range(im.n_frames):
        im.seek(i); out.append(im.convert('RGB'))
    return out

def preparer():
    """10 i/s -> 20 i/s (chaque image doublée), 720 × 720, H.264 : même durée (5 s), mêmes mouvements."""
    imgs = images_source()
    with av.open(str(MP4_SOURCE), 'w') as c:
        s = c.add_stream('libx264', rate=20); s.width = s.height = 720; s.pix_fmt = 'yuv420p'; s.options = {'crf': '16'}
        for im in imgs:
            f = av.VideoFrame.from_image(im.resize((720, 720), Image.LANCZOS))
            for _ in range(2):
                for p in s.encode(f): c.mux(p)
        for p in s.encode(): c.mux(p)
    print('source :', MP4_SOURCE, len(imgs), 'images ->', len(imgs) * 2, 'à 20 i/s')

def lancer(dry):
    corps = {'model': 'wan/2-7-videoedit', 'input': {
        'prompt': (ICI / 'prompt-wan.txt').read_text(encoding='utf-8').strip(),
        'negative_prompt': (ICI / 'negatif-wan.txt').read_text(encoding='utf-8').strip(),
        'video_url': 'https://exemple/source-720.mp4' if dry else None,
        'resolution': '720p', 'aspect_ratio': '1:1', 'duration': 0, 'audio_setting': 'auto',
        'prompt_extend': False, 'watermark': False}}
    if dry:
        print(json.dumps(corps, ensure_ascii=False, indent=1)); print('DRY-RUN : rien envoyé.'); return
    k = cle()
    print('solde avant :', api('https://api.kie.ai/api/v1/chat/credit', k=k).get('data'))
    b64 = 'data:video/mp4;base64,' + base64.b64encode(MP4_SOURCE.read_bytes()).decode()
    up = api('https://kieai.redpandaai.co/api/file-base64-upload', {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': 'source-720.mp4'}, k)
    corps['input']['video_url'] = up['data']['downloadUrl']; print('téléversé :', corps['input']['video_url'])
    rep = api('https://api.kie.ai/api/v1/jobs/createTask', corps, k)
    tache = rep['data']['taskId']; print('tâche :', tache, flush=True)
    for _ in range(240):                       # 20 min au plus, état toutes les 5 s (gratuit)
        time.sleep(5)
        d = api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={tache}', k=k)['data']
        if d.get('state') == 'success':
            u = json.loads(d['resultJson'])['resultUrls'][0]
            urllib.request.urlretrieve(u, MP4_SORTIE)
            print('RÉUSSI', d.get('creditsConsumed'), 'crédits ->', MP4_SORTIE); break
        if d.get('state') == 'fail':
            sys.exit(f"ÉCHEC : {d.get('failMsg')}")
    print('solde après :', api('https://api.kie.ai/api/v1/chat/credit', k=k).get('data'))

def finir():
    """Échantillonne 50 images régulières dans la sortie Kie, 599 × 599, 100 ms chacune, boucle infinie."""
    with av.open(str(MP4_SORTIE)) as c:
        imgs = [f.to_image() for f in c.decode(video=0)]
    pas = len(imgs) / N
    choisies = [imgs[min(len(imgs) - 1, int(i * pas))].resize((COTE, COTE), Image.LANCZOS) for i in range(N)]
    choisies[0].save(WEBP, save_all=True, append_images=choisies[1:], duration=DUREE_MS, loop=0, quality=80, method=6)
    src = images_source(); T = 240
    planche = Image.new('RGB', (T * 5, T * 4), 'white')
    for j, k in enumerate(range(0, N, 10)):
        planche.paste(src[k].resize((T, T)), (j * T, 0)); planche.paste(choisies[k].resize((T, T)), (j * T, T))
    for j, k in enumerate(range(5, N, 10)):
        planche.paste(src[k].resize((T, T)), (j * T, 2 * T)); planche.paste(choisies[k].resize((T, T)), (j * T, 3 * T))
    planche.save(ICI / 'controle-original-vs-kie.jpg', quality=80)
    print('webp :', WEBP, len(choisies), 'images,', WEBP.stat().st_size // 1024, 'Ko ; sortie Kie :', len(imgs), 'images')

if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    {'preparer': preparer, 'finir': finir}.get(a, lambda: lancer('--dry' in sys.argv))()
