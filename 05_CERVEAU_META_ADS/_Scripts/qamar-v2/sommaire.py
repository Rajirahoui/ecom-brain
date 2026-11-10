from pathlib import Path  # chemins relatifs au cerveau 05 (fusion dans Ecom Brain, 2026-11-10)
import json, os
OUT = str(Path(__file__).resolve().parents[2] / 'raw' / 'formation-qamar-ecom-v2')
plan = json.load(open('plan.json', encoding='utf-8'))
def hms(s):
    if not s: return '--'
    h, r = divmod(int(s), 3600); m, sec = divmod(r, 60)
    return f'{h}:{m:02d}:{sec:02d}' if h else f'{m:02d}:{sec:02d}'
man = []; lines = []; cur = None; done = 0
for p in plan:
    fn = '%03d-%s' % (p['n'], p['slug'])
    if p['reuse']: statut, ref = 'identique v1', f'../formation-qamar-ecom/{p["reuse"]}.md'
    else:
        ok = os.path.exists(os.path.join(OUT, fn + '.md'))
        done += ok
        statut, ref = ('NOUVEAU v2' if ok else 'NOUVEAU v2 — transcription en attente'), f'{fn}.md'
    man.append({'n': p['n'], 'module': p['module'], 'title': p['title'], 'video_slug': p['slug'],
                'duration': p['duration'], 'statut': statut, 'transcription': ref, 'v1_slug': p['reuse']})
    if p['module'] != cur:
        cur = p['module']; lines.append(f'\n## {cur}\n')
    lines.append(f'- `{fn}` — {p["title"]} ({hms(p["duration"])}) — **{statut}** → `{ref}`')
nv = [m for m in man if not m['v1_slug']]
head = f'''---
type: source-index
title: Formation Qamar Ecom v2 — Sommaire (nouvelle plateforme)
created: 2026-11-03
updated: 2026-11-03
tags: [meta-ads, formation, qamar-ecom, v2]
---

# Formation Qamar Ecom v2 — Sommaire

Nouvelle version de la formation, publiée sur **learn.qamar-ecom.com** (remplace l'espace Kajabi). Relevé du 2026-11-03.

**Hiérarchie** : la v2 fait autorité sur la v1 (`../formation-qamar-ecom/`) pour tout sujet qu'elle traite. La v1 reste la référence pour ce que la v2 ne couvre pas, ou pas encore (Scaling, Email, canaux adjacents, coachings groupés, lives, Photoshop, fiscalité).

- **{len(man)} vidéos** dans la phase 1 « 6 piliers du testing » (Intro + 6 piliers), seule phase ouverte sur le compte.
- **{len(nv)} nouvelles ou refaites** → transcrites ici ({done}/{len(nv)} faites). Critère : titre absent de la v1, **ou** même titre mais durée différente (vidéo refaite).
- **{len(man)-len(nv)} identiques à la v1** (titre et durée identiques à ±3 s) → pas de doublon, le sommaire renvoie vers l'ancienne transcription.
- Indisponibles sur la plateforme le 2026-11-03 (lecteur en erreur) : « 2 - Prompt » et « Coaching Analyse et Persona 22/05/26 » — transcriptions v1 conservées.
- **Pas encore relevé** : phase 2 « Scaling » (verrouillée sur le compte : Scaling Meta Ads, Email Marketing, Email Marketing Avancé, Module Organique ; Google Ads, Pinterest, SEO « mise à jour à venir ») et sections « Live Coaching / Live Malcom / Live samy » (vides). Le formateur ajoute encore des vidéos : refaire le relevé pour compléter.

`_manifest.json` = ordre canonique v2.
'''
open(os.path.join(OUT, '00-SOMMAIRE.md'), 'w', encoding='utf-8').write(head + '\n'.join(lines) + '\n')
json.dump(man, open(os.path.join(OUT, '_manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sommaire ecrit,', done, '/', len(nv), 'transcrites')
