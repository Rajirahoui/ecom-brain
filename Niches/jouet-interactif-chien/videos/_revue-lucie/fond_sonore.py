"""Page « fond sonore des concurrents » (20/11, Raji : « montre ici à l'écran, je veux être sûr »).
Pour chaque créa : la pub concurrente d'origine + ses passages SANS voix mis bout à bout et amplifiés de 15 dB (on entend ce
qu'il y a sous la voix : musique ou simple ambiance) + notre créa. Ouvrir fond-sonore.html dans Chrome."""
import glob, subprocess
from pathlib import Path
import numpy as np
R = Path(__file__).parent; V = R.parent; O = R / 'fond'; O.mkdir(exist_ok=True)


def passages_sans_voix(f):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(b, np.int16).astype(np.float32) / 32768
    fr = x[:len(x) // 800 * 800].reshape(-1, 800)                       # 50 ms
    e = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-7)
    calme = e < np.median(e) - 8
    seg, i = [], 0
    while i < len(calme):
        if not calme[i]: i += 1; continue
        j = i
        while j < len(calme) and calme[j]: j += 1
        if j - i >= 4: seg.append(((i + 1) * 0.05, (j - 1) * 0.05))        # >= 300 ms, bords retirés
        i = j
    return seg


cartes = []
for n in range(1, 9):
    src = sorted(glob.glob(str(V / f'B00{n}-ardoise/_travail/source/*.mp4')))
    if not src: continue
    src = src[0]; seg = passages_sans_voix(src)
    tot, garde = 0.0, []
    for a, b in seg:
        if tot >= 15: break
        garde.append((a, b)); tot += b - a
    sortie = O / f'crea{n}-fond-sans-voix.mp3'
    if garde:
        f = ';'.join(f'[0:a]atrim={a:.2f}:{b:.2f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.03:.2f}:d=0.03[s{k}]'
                     for k, (a, b) in enumerate(garde))
        f += ';' + ''.join(f'[s{k}]' for k in range(len(garde))) + f'concat=n={len(garde)}:v=0:a=1,volume=15dB,alimiter=limit=0.9[o]'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-filter_complex', f, '-map', '[o]', str(sortie)], check=True)
    notre = f'B00{n}-ardoise/_travail/voix-lucie/apercu-B00{n}-voix-textes.mp4'
    rel = lambda p: '../' + Path(p).relative_to(V).as_posix()
    cartes.append(f'''<section><h2>Créa {n}</h2><div class="ligne">
<div class="c"><h3>Pub concurrente (d'origine)</h3><video src="{rel(src)}" controls preload="metadata"></video></div>
<div class="c"><h3>Son SOUS la voix du concurrent</h3><p>{len(garde)} passages sans voix ({tot:.1f} s), amplifiés de 15 dB</p>
<audio src="fond/{sortie.name}" controls preload="metadata"></audio></div>
<div class="c"><h3>Notre créa (Lucie)</h3><video src="../{notre}" controls preload="metadata"></video></div></div></section>''')
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Fond sonore des concurrents</title><style>
body{{background:#111;color:#eee;font-family:Segoe UI,Arial,sans-serif;margin:20px}} h1{{font-size:22px}}
section{{background:#1c1c1c;border-radius:10px;padding:12px;margin-bottom:20px}} h2{{margin:0 0 8px;color:#ffd43b}}
.ligne{{display:flex;gap:16px;flex-wrap:wrap;align-items:flex-start}} .c{{width:300px}} .c h3{{font-size:15px;margin:4px 0}}
video{{width:300px;height:533px;background:#000;border-radius:6px}} audio{{width:300px}} p{{font-size:14px;color:#ccc}}</style></head><body>
<h1>Y a-t-il une musique sous la voix des pubs concurrentes ? (20/11)</h1>
<p>Colonne du milieu : uniquement les moments où personne ne parle, mis bout à bout et montés de 15 dB. Musique = on entend des notes ou un rythme ; ambiance = un souffle ou les bruits de la pièce.</p>
{"".join(cartes)}</body></html>'''
(R / 'fond-sonore.html').write_text(html, encoding='utf-8'); print('ok', len(cartes))
