"""Page de revue (20/11 nuit) : les 8 créas avec la voix de Lucie + tous les hooks Lucie. Ouvrir index.html dans Chrome."""
import json
from pathlib import Path
R = Path(__file__).parent; V = R.parent
cfg = json.loads((V / '_outils/accroches-lucie.json').read_text(encoding='utf-8'))
# créa 3 : hooks face caméra, à part (b003_accroches_lucie.py, 20/11) ; textes = h1, h2 de accroches.json (h3 écartée)
_b3 = json.loads((V / '_outils/accroches.json').read_text(encoding='utf-8'))['B003']['accroches']
cfg['B003'] = {'accroches': {'1': _b3[0], '2': _b3[1]}}
def musique(chemin):
    # 20/11 : version avec la musique de fond (créas 2, 5, 6, 8 ; ajouter_musique.py) si elle existe
    m = chemin[:-4] + '-musique.mp4'
    return (m, True) if (V / m).exists() else (chemin, False)
def carte(titre, chemin, sous=''):
    chemin, avec = musique(chemin)
    if avec: titre += ' 🎵'
    return (f'<div class="c"><h3>{titre}</h3><video src="../{chemin}" controls preload="metadata"></video>'
            f'<p>{sous}</p></div>')
blocs = []
for n in range(1, 9):
    c = f'B00{n}'; vid = f'{c}-ardoise/_travail/voix-lucie/apercu-{c}-voix-textes.mp4'
    if not (V / vid).exists(): continue
    cartes = [carte(f'Créa {n} — version complète', vid, 'S01 (0-4 s) refait le 20/11 : femme de la créa 4' if n == 3 else '')]
    for k, txt in (cfg.get(c, {}).get('accroches') or {}).items():
        f = f'{c}-ardoise/_travail/accroches-lucie/{c}-accroche-{k}.mp4'
        if (V / f).exists():
            import re; cartes.append(carte(f'Créa {n} — hook {k}', f, '« ' + re.sub(r'\[[^\]]+\]\s*', '', txt) + ' »'))
    blocs.append(f'<section><h2>Créa {n}</h2><div class="ligne">{"".join(cartes)}</div></section>')
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Voix Lucie : créas et hooks</title><style>
body{{background:#111;color:#eee;font-family:Segoe UI,Arial,sans-serif;margin:20px}} h1{{font-size:22px}}
section{{background:#1c1c1c;border-radius:10px;padding:12px;margin-bottom:20px}} h2{{margin:0 0 8px;color:#ffd43b}}
.ligne{{display:flex;gap:16px;flex-wrap:wrap}} .c{{width:300px}} .c h3{{font-size:15px;margin:4px 0}}
video{{width:300px;height:533px;background:#000;border-radius:6px}} p{{font-size:14px;color:#ccc;margin:4px 0}}</style></head><body>
<h1>Voix de Lucie — les 8 créas complètes + tous les hooks (20/11) — 🎵 = avec musique de fond</h1>{"".join(blocs)}</body></html>'''
(R / 'index.html').write_text(html, encoding='utf-8'); print('ok', len(blocs), 'créas')
