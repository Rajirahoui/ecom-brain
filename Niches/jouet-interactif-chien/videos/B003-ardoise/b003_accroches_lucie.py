"""Créa 3 — hooks avec la voix de Lucie (20/11). Hooks gardés par Raji : h1, h2 (h3 écartée, `accroches.json`).
La 1re phrase est dite FACE CAMÉRA : pour chaque hook, le plan S01 (images 0-120) est refait par Grok avec la phrase du hook et
les clés S01 v3 validées par Raji le 20/11 (« je valide » : femme de la créa 4, lumière lilas, clés 0/60/120, b003_s01_v3.py).
Les clips femme-grok-h1/h2 du 19/11 portaient l'ancienne femme (« pas réelle ») : ils ne servent plus.
Puis la prise Lucie (hook + 2e phrase de sa créa 3, même prise ; el_prise.py relit la voix de chaque paragraphe), calée sur la
bouche du clip (caler_levres.py) ; la suite = voix Lucie validée de la créa 3, elle avance ou recule (monter_accroches).
Début coupé au 1er mot de Grok, comme les hooks de Max (pas de blanc muet au début d'un hook).

    python b003_accroches_lucie.py grok 1 2      (PAYANT : 18 cr Kie par hook)
    python b003_accroches_lucie.py prise 1 2     (ElevenLabs, Chrome CDP 9300)
    python b003_accroches_lucie.py monter 1 2    (vidéo + voix ; images en mémoire)
    python b003_accroches_lucie.py finir 1 2     (sous-titres + rendu, process à part : whisper)
Sorties : _travail/accroches-lucie/B003-accroche-k.mp4 (+ -tel)."""
import json, os, re, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
OUTILS = ICI.parent / '_outils'
sys.path.insert(0, str(ICI)); sys.path.insert(0, str(OUTILS))
_argv, sys.argv = sys.argv[1:], ['x']
os.environ['VOIX'] = 'voix-lucie'          # avant poser_voix_multi / monter_accroches : base = voix Lucie de la créa 3
import av
from PIL import Image
import b003_s01_v3 as s3                   # clés v3, consignes Grok (femme, lumière lilas)
import b003, b002, codex_cles
import monter_accroches as ma
from caler_levres import caler

A = ICI / '_travail' / 'accroches-lucie'
CFG = json.loads((OUTILS / 'accroches.json').read_text(encoding='utf-8'))['B003']
HOOKS = {1: CFG['accroches'][0], 2: CFG['accroches'][1]}
SUITE = [l.strip() for l in (ICI / '_travail' / 'voix-lucie' / 'script-lucie-b003.txt').read_text(encoding='utf-8').splitlines()
         if l.strip()][1]
# 20-11, Raji : « tu ne peux pas passer du hook à un truc qui ne suit pas la phrase du hook » : 2e phrase propre au hook
# (dite dans la même prise, elle remplace la 2e phrase de la créa ; le reste ne change pas).
SUITES = {2: "C'est beau, hein ? Je pensais que c'était juste un jouet pour enfants, sauf que franchement, j'adore !"}
VOIX_EL = 'Lucie - Support Agent'
BASE = ICI / 'B003-version-finale-femme-ia.mp4'   # S01 v3 déjà dedans (assemblé le 20/11)
DUREE = 41.833
b003.REGISTRE, b003.PLAFOND, b003.PROJET = A / 'depenses-grok.jsonl', 40.0, 'TDN-B003-accroches-lucie'   # 2 x 18 cr


def sans_balises(t):
    return re.sub(r'\[[^\]]+\]\s*', '', t).strip()


def grok(k):
    b003.REPLIQUES['S01'] = sans_balises(HOOKS[k])
    d = A / f'grok-h{k}'; d.mkdir(parents=True, exist_ok=True)
    ks, D, p = b003.requete('S01'); p = p + s3.GROK_LUMIERE
    sortie = d / 'S01-plan.mp4'; codex_cles.archiver(sortie)
    u = {c: b002.televerser(s3.CLES / f'cle-{c:04d}.png') for c in s3.CLES_S01}
    entree = {'prompt': p[:4096], 'image_urls': [u[0]], 'first_frame_url': u[0], 'last_frame_url': u[120],
              'aspect_ratio': '9:16', 'resolution': '720p', 'duration': D, 'enable_audio': True,
              'keyframes': [{'url': u[60], 'timestamp_s': 2}]}
    t, err = b003.lancer('grok-imagine-video-1-5-preview', entree, D * b003.PRIX_GROK_S, f'S01-h{k}-lucie')
    return f'h{k} « {b003.REPLIQUES["S01"]} » : ' + (err or b003.attendre(t, sortie))


def prise(k):
    A.mkdir(parents=True, exist_ok=True)
    s, t = A / f'script-h{k}.txt', HOOKS[k] + '\n' + SUITES.get(k, SUITE) + '\n'
    p = A / f'lucie-b003-h{k}-prise1.mp3'
    if p.exists() and (not s.exists() or s.read_text(encoding='utf-8') != t):   # texte changé : ancienne prise de côté
        n = 1
        while p.with_name(p.stem + f'.v{n}.mp3').exists(): n += 1
        p.replace(p.with_name(p.stem + f'.v{n}.mp3'))
    s.write_text(t, encoding='utf-8')
    if p.exists(): return f'h{k} : prise déjà là'
    r = subprocess.run([sys.executable, str(OUTILS / 'el_prise.py'), VOIX_EL, str(A / f'script-h{k}.txt'), str(p)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    return f'h{k} : ' + (r.stdout.strip().splitlines() or [r.stderr.strip()[-300:]])[-1]


def monter(k):
    clip = A / f'grok-h{k}' / 'S01-plan.mp4'
    b003.CLES, b003.CLIPS = s3.CLES, clip.parent
    _cp = b003.cles_plan; b003.cles_plan = lambda pid: s3.CLES_S01 if pid == 'S01' else _cp(pid)
    # 1. vidéo : images 0-120 refaites (dernière image = celle de Grok, leçon B008), le reste = créa 3 Lucie (S01 v3)
    a, ims = b003.images_plan('S01')
    with av.open(str(clip)) as c:
        for f in c.decode(video=0): der = f
    ims[-1] = der.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
    neuf = {a + i: im for i, im in enumerate(ims)}
    brute = A / f'video-h{k}-brute.mp4'
    with av.open(str(BASE)) as c, av.open(str(brute), 'w') as out:
        st = out.add_stream('libx264', rate=30); st.width, st.height, st.pix_fmt = 720, 1280, 'yuv420p'; st.options = {'crf': '16'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB')
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB').resize((720, 1280)))): out.mux(q)
        for q in st.encode(): out.mux(q)
    del ims, neuf
    # 2. voix : le hook de Lucie calé sur la bouche du nouveau clip, puis la voix Lucie validée de la créa 3
    p = A / f'lucie-b003-h{k}-prise1.mp3'
    subprocess.run([sys.executable, '-I', '-X', 'utf8', str(OUTILS / 'decouper.py'), str(p), str(A / f'script-h{k}.txt')], check=True)
    morceaux = json.loads(p.with_name(p.stem + '-morceaux.json').read_text(encoding='utf-8'))
    h0, h1, htxt = morceaux[0]
    mots = json.loads(p.with_name(p.stem + '-mots.json').read_text(encoding='utf-8'))
    lev = A / f'levres-h{k}.wav'
    debut, fin, fac = caler(p, mots, h0, h1, clip, 0, 120, lev)
    pieces, _, _, textes = ma.base('B003')
    pieces[0] = [str(p), h0, h1, debut, htxt, 1.0, str(lev), round(fin - debut, 3)]
    if k in SUITES:      # 2e phrase du hook, au rythme de la 2e phrase de la créa
        s0, s1, stxt = morceaux[1]
        pieces[1] = [str(p), s0, s1, pieces[1][3], stxt, pieces[1][5], None, None]
        textes = [textes[0], stxt] + list(textes[2:])
    pieces = ma.resserrer(pieces)
    pieces = ma.pousser(pieces, DUREE)
    voix_brute = A / f'voix-h{k}-brute.wav'
    ma.rendre(pieces, DUREE, voix_brute)
    # 3. début coupé au 1er mot de Grok (fin du silence initial de son son)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(clip), '-vn', '-af', 'silencedetect=n=-32dB:d=0.15', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    s0 = re.findall(r'silence_start: ([\d.]+)', e); e0 = re.findall(r'silence_end: ([\d.]+)', e)
    attaque = float(e0[0]) if s0 and float(s0[0]) < 0.05 and e0 else 0.0
    T = round(max(0.0, min(1.2, attaque - 0.08)) * 30) / 30
    T = int(min(T, max(0.0, debut - 0.08)) * 30) / 30     # jamais couper le début de la voix de Lucie
    video, voix = A / f'video-h{k}.mp4', A / f'voix-h{k}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{T:.4f}', '-i', str(brute), '-c:v', 'libx264', '-crf', '16',
                    '-pix_fmt', 'yuv420p', '-an', str(video)], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(voix_brute), '-af', f'atrim=start={T:.4f},asetpts=PTS-STARTPTS',
                    str(voix)], check=True)
    (A / f'script-final-h{k}.txt').write_text('\n'.join([htxt] + textes[1:]) + '\n', encoding='utf-8')
    print(f'h{k} : « {htxt} » lèvres {debut:.2f}-{fin:.2f} s vitesses {fac}, coupe {T:.2f} s', flush=True)


def finir(k):
    video, voix = A / f'video-h{k}.mp4', A / f'voix-h{k}.wav'
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(voix)],
                             capture_output=True, text=True).stdout)
    mj = A / f'mots-voix-h{k}.json'
    if mj.exists(): mj.unlink()
    ass = A / f'B003-accroche-{k}.ass'
    subprocess.run([sys.executable, '-I', '-X', 'utf8', str(OUTILS / 'sous_titres_concurrent.py'), '--preset', 'B003', '--script',
                    str(A / f'script-final-h{k}.txt'), '--mots', str(mj), '--voix', str(voix), '--duree', f'{d:.3f}',
                    '--sortie', str(ass)], check=True)
    final = A / f'B003-accroche-{k}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', video.name, '-i', voix.name, '-map', '0:v', '-map', '1:a',
                    '-vf', f'subtitles={ass.name}:fontsdir=../../../_outils/polices', '-c:v', 'libx264', '-crf', '18',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', final.name], check=True, cwd=A)
    ma.copie_tel(final)
    print(f'B003 accroche {k} -> {final.name}', flush=True)


if __name__ == '__main__':
    cmd, ks = (_argv[0] if _argv else ''), [int(x) for x in _argv[1:]] or [1, 2]
    f = {'grok': grok, 'prise': prise, 'monter': monter, 'finir': finir}.get(cmd)
    if not f: print(__doc__); sys.exit()
    for k in ks:
        r = f(k)
        if r: print(r, flush=True)
    if cmd == 'grok': print('dépense hooks créa 3 :', b003.depense_cumulee(), '/', b003.PLAFOND)
