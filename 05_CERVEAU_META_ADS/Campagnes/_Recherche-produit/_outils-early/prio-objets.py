# prio-objets : ORDRE DE PASSAGE sur Meta pour les objets jamais vus d'un ou plusieurs exports ttSweep.
# Critères d'exclusion = PRODUIT seulement (labo, mode, personnalisé, numérique...). Les pays et le ratio des pubs TT
# ne servent JAMAIS à exclure (consigne du user du 05/11) ; la courbe TT sert seulement à CLASSER (décollage estimé).
# Usage : python -I -X utf8 prio-objets.py <export1> [<export2> ...]   (options : PMAX=30 AMIN=15 via variables d'env.)
import json, re, sys, os, datetime
code = open('ftrend3.py', encoding='utf-8').read()
R = {n: re.compile(eval(re.search(n + r" = re\.compile\((r\".*?\")\)\n", code, re.S).group(1))) for n in ('EXTRA', 'LAB', 'FASH')}
src_obj = open('objets-p2.py', encoding='utf-8').read()
OBJ = re.compile(eval(re.search(r'OBJ = re\.compile\((r".*?")\)\n', src_obj, re.S).group(1)))
BAD = re.compile(eval(re.search(r'BAD = re\.compile\((r".*?")\)\n', src_obj, re.S).group(1)))
PMAX = int(os.environ.get('PMAX', 30)); AMIN = int(os.environ.get('AMIN', 15))
today = datetime.date.today()
J = lambda n: (today - datetime.timedelta(days=n)).isoformat()
J100, J25 = J(100), J(25)
seen = set(l.strip().lower() for l in open('deja-vus2.txt', encoding='utf-8') if l.strip())
lot = open('../2026-11-04 - Early Market v2 (lot 2).md', encoding='utf-8').read().lower()
def num(x):
    try: return int(float(x))
    except Exception: return 0
rows = {}
for f in sys.argv[1:]:
    d = json.loads(open(f, encoding='utf-8', errors='ignore').read())
    while isinstance(d, str): d = json.loads(d)
    if isinstance(d, dict): d = d.get('rows', [])
    for r in d: rows[(r.get('d') or '').lower().replace('www.', '')] = r
out = {'A': [], 'jeune': [], 'vieux': []}
for dom, r in rows.items():
    if dom in seen or dom.split('.')[0] in lot: continue
    p = num(r.get('p')); a = num(r.get('a'))
    if p > PMAX or a < AMIN: continue
    best = [b for b in (r.get('best') or []) if isinstance(b, dict) and not R['EXTRA'].search(b.get('t') or '')]
    if not best: continue
    t = best[0].get('t') or ''; slug = (best[0].get('u') or '').replace('-', ' ')
    if R['LAB'].search(t) or R['FASH'].search(t) or BAD.search(t) or BAD.search(slug): continue
    if not (OBJ.search(t) or OBJ.search(slug)): continue
    h = r.get('h') or {}
    if not isinstance(h, dict) or not h: continue
    wk = sorted(h); vals = [num(h[k]) for k in wk]; pk = max(vals)
    if pk < 5: continue
    L = next(k for k, v in zip(wk, vals) if v >= max(5, 0.3 * pk)); i = wk.index(L); pre = vals[:i]
    zero = (len(pre) >= 2 and all(v <= max(2, 0.1 * pk) for v in pre)) or (i == 0 and wk[0] >= J100)
    g = 'A' if zero and J100 <= L <= J25 else 'jeune' if zero and L > J25 else 'vieux'
    out[g].append((a, dom, L, p, vals[-8:], t[:55], best[0].get('pr'), (best[0].get('pub') or '')[:10]))
for g in ('A', 'jeune'):
    print(f'=== {g} ({len(out[g])}) ===')
    for a, dom, L, p, v, t, pr, pub in sorted(out[g], reverse=True):
        print(f'{dom[:30]:30} A{a:>4} p{p:<2} déc {L} {v} | {t} {pr} ({pub})')
print('vieux (courbe TT déjà active avant J-100, non exclus, juste pas prioritaires) :', len(out['vieux']))
