"""Créa 3 : 3 accroches (Raji 17-11, « seule la 1re phrase change »). La 1re phrase est dite FACE CAMÉRA : pour que les lèvres
collent, le plan S01 (images 0 à 120) est retiré par Grok avec la nouvelle phrase, exactement comme la v3 validée
(b003v3_homme.py : mêmes clés Codex 0 et 120, mêmes consignes), puis la voix de Max est calée sur sa bouche (caler_levres.py).
Tout le reste = B003-version-finale-v3.mp4 et la voix validée. Début coupé au 1er mot, comme la version validée (0,5 s).

    python b003_accroches.py grok 1 2 3      (PAYANT : 18 cr Kie par accroche, Raji a autorisé)
    python b003_accroches.py monter 1 2 3
Sorties : _travail/accroches/B003-accroche-k.mp4 (+ -tel)."""
import json, re, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
OUTILS = ICI.parent / '_outils'
sys.path.insert(0, str(ICI)); sys.path.insert(0, str(OUTILS))
import av
from PIL import Image
import b003v3_homme  # noqa: F401  (règle b003 sur la v3 : dossier v3homme, homme de la créa 4, ancres)
import b003
import monter_accroches as ma
from caler_levres import caler

A = ICI / '_travail' / 'accroches'
CFG = json.loads((OUTILS / 'accroches.json').read_text(encoding='utf-8'))['B003']
V3 = ICI / 'B003-version-finale-v3.mp4'
DUREE = 41.833


def sans_balises(t):
    return re.sub(r'\[[^\]]+\]\s*', '', t).strip()


def regler(k):
    b003.REPLIQUES['S01'] = sans_balises(CFG['accroches'][k - 1])
    b003.CLIPS = A / f'grok-h{k}'; b003.CLIPS.mkdir(parents=True, exist_ok=True)
    b003.REGISTRE, b003.PLAFOND = A / 'depenses-grok.jsonl', 120.0


def grok(k):
    regler(k)
    print(f'h{k} :', b003.tirer('S01'), flush=True)


def monter(k):
    regler(k)
    clip = b003.CLIPS / 'S01-plan.mp4'
    if (A / f'video-h{k}.mp4').exists() and (A / f'voix-h{k}.wav').exists() and (A / f'mots-voix-h{k}.json').exists():
        return finir(k)
    # 1. vidéo : images 0-120 refaites (dernière image = celle de Grok, leçon B008), le reste = v3 validée
    a, ims = b003.images_plan('S01')
    with av.open(str(clip)) as c:
        for f in c.decode(video=0): der = f
    ims[-1] = der.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
    neuf = {a + i: im for i, im in enumerate(ims)}
    brute = A / f'video-h{k}-brute.mp4'
    with av.open(str(V3)) as c, av.open(str(brute if not brute.exists() else A / '_inutile.mp4'), 'w') as out:
        st = out.add_stream('libx264', rate=30); st.width, st.height, st.pix_fmt = 720, 1280, 'yuv420p'; st.options = {'crf': '16'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB')
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB').resize((720, 1280)))): out.mux(q)
        for q in st.encode(): out.mux(q)
    # 2. voix : l'accroche de Max calée sur la bouche du nouveau clip, puis la voix validée
    prise = A / f'max-b003-h{k}-prise1.mp3'
    subprocess.run([sys.executable, '-I', '-X', 'utf8', str(OUTILS / 'decouper.py'), str(prise), str(A / f'script-h{k}.txt')], check=True)
    h0, h1, htxt = json.loads(prise.with_name(prise.stem + '-morceaux.json').read_text(encoding='utf-8'))[0]
    mots = json.loads(prise.with_name(prise.stem + '-mots.json').read_text(encoding='utf-8'))
    lev = A / f'levres-h{k}.wav'
    debut, fin, fac = caler(prise, mots, h0, h1, clip, 0, 120, lev)
    pieces, _, _, textes = ma.base('B003')
    pieces[0] = [str(prise), h0, h1, debut, htxt, 1.0, str(lev), round(fin - debut, 3)]
    pieces = ma.resserrer(pieces)
    if fin > pieces[1][3] - 0.12:
        print(f'  ⚠ h{k} : l\'accroche finit à {fin:.2f} s, la phrase 2 commence à {pieces[1][3]:.2f} s')
    voix_brute = A / f'voix-h{k}-brute.wav'
    ma.rendre(pieces, DUREE, voix_brute)
    # 3. début coupé au 1er mot de Grok (comme la version validée : 0,5 s quand il parlait à 0,56 s)
    # début de la parole de Grok = fin du silence initial de son son (whisper place parfois le 1er mot à 0)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(clip), '-vn', '-af', 'silencedetect=n=-32dB:d=0.15', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    s0 = re.findall(r'silence_start: ([\d.]+)', e); e0 = re.findall(r'silence_end: ([\d.]+)', e)
    attaque = float(e0[0]) if s0 and float(s0[0]) < 0.05 and e0 else 0.0
    T = round(max(0.0, min(1.2, attaque - 0.08)) * 30) / 30   # Raji : pas de blanc muet au début du hook
    video, voix = A / f'video-h{k}.mp4', A / f'voix-h{k}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{T:.4f}', '-i', str(brute), '-c:v', 'libx264', '-crf', '16',
                    '-pix_fmt', 'yuv420p', '-an', str(video)], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(voix_brute), '-af', f'atrim=start={T:.4f},asetpts=PTS-STARTPTS',
                    str(voix)], check=True)
    print(f'h{k} : vidéo et voix prêtes (coupe {T:.2f} s, lèvres {fac}) ; lancer « mots » puis « monter » à nouveau', flush=True)


def mots_voix(k):
    from faster_whisper import WhisperModel
    m = WhisperModel('medium', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(str(A / f'voix-h{k}.wav'), language='fr', word_timestamps=True, beam_size=5)
    mots = [[round(w.start, 3), round(w.end, 3), w.word.strip()] for s in segs for w in s.words]
    (A / f'mots-voix-h{k}.json').write_text(json.dumps(mots, ensure_ascii=False), encoding='utf-8')
    print(f'h{k} : {len(mots)} mots', flush=True)


def finir(k):
    pieces, _, _, textes = ma.base('B003')
    prise = A / f'max-b003-h{k}-prise1.mp3'
    htxt = json.loads(prise.with_name(prise.stem + '-morceaux.json').read_text(encoding='utf-8'))[0][2]
    video, voix = A / f'video-h{k}.mp4', A / f'voix-h{k}.wav'
    T = DUREE - float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(voix)],
                                      capture_output=True, text=True).stdout)
    # 4. sous-titres façon concurrent + rendu
    script = A / f'script-final-h{k}.txt'; script.write_text('\n'.join([htxt] + textes[1:]) + '\n', encoding='utf-8')
    mj = A / f'mots-voix-h{k}.json'   # calculé à part (mots_voix) : whisper ne tient pas en mémoire à côté des images
    ass = A / f'B003-accroche-{k}.ass'; d = DUREE - T
    subprocess.run([sys.executable, '-I', '-X', 'utf8', str(OUTILS / 'sous_titres_concurrent.py'), '--preset', 'B003', '--script',
                    str(script), '--mots', str(mj), '--voix', str(voix), '--duree', f'{d:.3f}', '--sortie', str(ass)], check=True)
    final = A / f'B003-accroche-{k}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', video.name, '-i', voix.name, '-map', '0:v', '-map', '1:a',
                    '-vf', f'subtitles={ass.name}:fontsdir=../../../_outils/polices', '-c:v', 'libx264', '-crf', '18',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', final.name], check=True, cwd=A)
    ma.copie_tel(final)
    print(f'B003 accroche {k} : « {htxt} » coupe {T:.2f} s -> {final.name}', flush=True)


if __name__ == '__main__':
    cmd, ks = sys.argv[1], [int(x) for x in sys.argv[2:]] or [1, 2, 3]
    for k in ks:
        {'grok': grok, 'monter': monter, 'mots': mots_voix}[cmd](k)
