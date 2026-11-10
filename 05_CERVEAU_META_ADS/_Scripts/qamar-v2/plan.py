from pathlib import Path  # chemins relatifs au cerveau 05 (fusion dans Ecom Brain, 2026-11-10)
import json, unicodedata, re
inv = json.load(open('inventaire.json', encoding='utf-8'))
cap = {}
for f in ('cap1.json', 'cap2.json'):
    raw = open(f, encoding='utf-8').read().strip()
    data = json.loads(raw)
    if isinstance(data, str): data = json.loads(data)
    for r in data:
        if r.get('m3u8') or r['slug'] not in cap: cap[r['slug']] = r
old = json.load(open(Path(__file__).resolve().parents[2] / 'raw' / 'formation-qamar-ecom' / '_manifest.json', encoding='utf-8'))
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()
def core(s): return re.sub(r'^[\d\s]+', '', norm(s))
plan = []; tot_new = 0
for n in inv:
    c = cap.get(n['slug'], {})
    d = c.get('duration')
    match = None
    if d:
        for o in old:
            if abs(o['duration'] - d) <= 3 and (core(o['title']) == core(n['title']) or core(o['title'])[:12] == core(n['title'])[:12]):
                match = o; break
    elif n['old']:
        match = next(o for o in old if o['slug'] == n['old'][0]['slug'])
    if match: action = 'REPRISE ' + match['slug']
    elif c.get('m3u8'): action = 'A TRANSCRIRE'; tot_new += d
    else: action = 'INDISPONIBLE'
    n.update(duration=d, m3u8=c.get('m3u8'), resume=c.get('resume', ''), action=action, reuse=match['slug'] if match else None)
    plan.append(n)
json.dump(plan, open('plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cur = None
for n in plan:
    if n['module'] != cur: cur = n['module']; print('\n##', cur)
    dd = '%d:%02d' % divmod(n['duration'], 60) if n['duration'] else '--'
    print('  %-50s %8s  %s' % (n['title'][:50], dd, n['action']))
ntx = [n for n in plan if n['action'] == 'A TRANSCRIRE']
print('\nA transcrire: %d videos, %.1f h | reprises: %d | indisponibles: %d' % (len(ntx), tot_new/3600, sum(1 for n in plan if n['reuse']), sum(1 for n in plan if n['action']=='INDISPONIBLE')))
