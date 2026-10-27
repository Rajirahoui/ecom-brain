# Sans Google : idées -> barre de recherche Transparency (mot, mot+s) -> contrôle FR 7 j par annonce -> niche. Un seul process parle à Transparency à la fois.
import json, os, subprocess, time, re
BIG = re.compile(open('big_fr.txt').read(), re.I)
FOREIGN = re.compile(r'\.(de|nl|be|it|es|pl|pt|gr|hu|ro|lt|lv|ee|cz|sk|at|ch|uk|ie|dk|se|no|fi|us|ca|mx|br|ar|cl|co\.uk|tw|jp|cn|ph|tn|ma|au|nz|ru|ua|tr|il|in|hr|si|bg|rs)$', re.I)
def load(p): return json.load(open(p)) if os.path.exists(p) else {}
known = set(load('fr.json'))
words = [w.strip() for w in open('mots_fr.txt') if w.strip()]
queries = [q for w in words for q in (w, w + 's')]
while True:
    serp = load('serp_fr.json'); sug = load('sugg_fr.json'); tr = load('fr_new.json'); ni = load('niche_fr.json')
    doms = []
    for v in serp.values():
        for d in v.get('dtld', []): doms.append(d.lower().strip())
    for v in sug.values():
        for d in v.get('doms', []): doms.append(d.lower().strip())
    doms = [d for d in dict.fromkeys(doms) if d and d not in known and not BIG.search(d) and not FOREIGN.search(d)]
    todo_t = [d for d in doms if d not in tr]
    if todo_t:
        subprocess.run(['node', 'fr_check.mjs', 'fr_new.json', *todo_t[:20]]); continue
    todo_n = [d for d, r in load('fr_new.json').items() if r.get('passe') and d not in ni]
    if todo_n:
        subprocess.run(['python3', '-I', 'niche.py', 'niche_fr.json', *todo_n[:10]]); continue
    todo_q = [q for q in queries if q not in sug]
    if todo_q:
        subprocess.run(['node', 'suggest_n.mjs', 'suggest', 'sugg_fr.json', *todo_q[:12]], env={**os.environ, 'N': '50'}); continue
    print('FINI', len(doms), 'domaines'); break
