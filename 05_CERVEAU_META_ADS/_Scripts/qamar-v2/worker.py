from pathlib import Path  # chemins relatifs au cerveau 05 (fusion dans Ecom Brain, 2026-11-10)
# Transcription Qamar Ecom v2 (learn.qamar-ecom.com, flux Mux) -> raw/formation-qamar-ecom-v2/
# Relancable : saute toute video dont le .md existe deja.
import os, sys, json, glob, time, traceback, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = str(Path(__file__).resolve().parents[2] / 'raw' / 'formation-qamar-ecom-v2')
DL = os.path.join(HERE, 'dl')
LOG = os.path.join(HERE, 'progress.log')
os.makedirs(OUT, exist_ok=True); os.makedirs(DL, exist_ok=True)
import truststore; truststore.inject_into_ssl()
import site
for sp in site.getsitepackages() + [site.getusersitepackages()]:
    for b in glob.glob(os.path.join(sp, 'nvidia', '*', 'bin')):
        os.add_dll_directory(b); os.environ['PATH'] = b + os.pathsep + os.environ['PATH']
import yt_dlp
from faster_whisper import WhisperModel

def log(msg):
    line = time.strftime('%H:%M:%S ') + msg
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f: f.write(line + '\n')

def hms(s):
    s = int(s); h, r = divmod(s, 3600); m, sec = divmod(r, 60)
    return f'{h}:{m:02d}:{sec:02d}' if h else f'{m:02d}:{sec:02d}'

MODE = sys.argv[1] if len(sys.argv) > 1 else 'all'   # dl | stt | all
plan = json.load(open(os.path.join(HERE, 'plan.json'), encoding='utf-8'))
if len(sys.argv) > 2:   # liens frais : liste [{slug, m3u8}]
    raw = open(sys.argv[2], encoding='utf-8').read().strip(); fresh = json.loads(raw)
    if isinstance(fresh, str): fresh = json.loads(fresh)
    fresh = {r['slug']: r['m3u8'] for r in fresh if r.get('m3u8')}
    for p in plan:
        if p['slug'] in fresh: p['m3u8'] = fresh[p['slug']]
todo = [p for p in plan if p['action'] == 'A TRANSCRIRE' and p.get('m3u8')]
def fname(p): return '%03d-%s.md' % (p['n'], p['slug'])
todo = [p for p in todo if not os.path.exists(os.path.join(OUT, fname(p)))]
if MODE == 'dl' and len(sys.argv) > 2: todo = [p for p in todo if p['slug'] in fresh]
log(f'{len(todo)} video(s) a traiter')
if not todo: sys.exit(0)

def audio_of(p):
    l = [f for f in glob.glob(os.path.join(DL, 'a%03d.*' % p['n'])) if not f.endswith(('.part', '.ytdl')) and '.part-' not in f]
    return l[0] if l else None
model = None
if MODE in ('stt', 'all'):
    model = WhisperModel('large-v3-turbo', device='cuda', compute_type='float16')
    log('modele charge')
HDR = {'Referer': 'https://learn.qamar-ecom.com/', 'Origin': 'https://learn.qamar-ecom.com',
       'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'}

for p in todo:
    base = os.path.join(DL, 'a%03d' % p['n'])
    try:
        t0 = time.time()
        if audio_of(p) is None and MODE == 'stt':
            continue
        opts = {'format': 'ba/worst', 'outtmpl': base + '.%(ext)s', 'http_headers': HDR, 'quiet': True,
                'no_warnings': True, 'noprogress': True, 'retries': 5, 'fragment_retries': 10, 'concurrent_fragment_downloads': 4}
        if audio_of(p) is None:
            with yt_dlp.YoutubeDL(opts) as y: y.download([p['m3u8']])
        media = audio_of(p)
        if not media: raise RuntimeError('telechargement vide')
        t1 = time.time()
        if MODE == 'dl':
            log(f'DL {fname(p)}  {t1-t0:.0f}s'); continue
        try:
            segs, info = model.transcribe(media, language='fr', vad_filter=True, beam_size=5)
            segs = list(segs)
        except MemoryError:
            log('  MemoryError VAD -> relance sans VAD')
            segs, info = model.transcribe(media, language='fr', vad_filter=False, beam_size=5); segs = list(segs)
        body = '\n'.join(f'[{hms(s.start)}] {s.text.strip()}' for s in segs)
        resume = (p.get('resume') or '').strip()
        resume = re.sub(r'^\s*R[ée]sum[ée]\s*', '', resume)
        title = p['title'].replace('"', "'")
        md = ('---\n'
              'type: source-transcript\n'
              f'title: "{title}"\n'
              f'module: "{p["module"]}"\n'
              'formation: Qamar Ecom v2 (learn.qamar-ecom.com)\n'
              'version: v2\n'
              f'ordre: {p["n"]}\n'
              f'video_slug: {p["slug"]}\n'
              f'duree: "{hms(p["duration"])}"\n'
              'created: 2026-11-03\n'
              'tags: [meta-ads, formation, qamar-ecom, v2]\n'
              '---\n\n'
              f'# {p["title"]}\n\n'
              f'Module : {p["module"]} · Durée : {hms(p["duration"])} · Formation Qamar Ecom **v2** (nouvelle plateforme, nov. 2026)\n\n'
              + (f'## Résumé (texte de la plateforme)\n\n{resume}\n\n' if resume else '')
              + '## Transcription\n\n' + body + '\n')
        tmp = os.path.join(OUT, fname(p) + '.tmp')
        with open(tmp, 'w', encoding='utf-8') as f: f.write(md)
        os.replace(tmp, os.path.join(OUT, fname(p)))
        os.remove(media)
        log(f'OK {fname(p)}  dl {t1-t0:.0f}s  stt {time.time()-t1:.0f}s  ({hms(p["duration"])})')
    except Exception as e:
        log(f'KO {fname(p)} : {e!r}'[:400])
        for f in glob.glob(base + '.*'):
            if audio_of(p) == f: continue   # garder un audio complet pour la phase stt
            try: os.remove(f)
            except OSError: pass
log('fin du lot')
