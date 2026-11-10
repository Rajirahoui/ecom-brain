# tendances : repère les TENDANCES (même type de produit lancé par plusieurs boutiques) dans un ou plusieurs exports ttSweep.
# Pour chaque boutique : best-seller n°1 (titre), décollage estimé sur la courbe TT (pour CLASSER seulement).
# On compte, par expression de 2 mots du titre, le nombre de boutiques DISTINCTES dont le décollage tombe entre J-100 et J-20.
# Une expression portée par >= 3 boutiques récentes = tendance possible -> à confirmer sur Meta (expression exacte, tous pays).
# Usage : python -I -X utf8 tendances.py <export1> [<export2> ...]
import json, re, sys, datetime, collections
code = open('ftrend3.py', encoding='utf-8').read()
R = {n: re.compile(eval(re.search(n + r" = re\.compile\((r\".*?\")\)\n", code, re.S).group(1))) for n in ('EXTRA', 'LAB', 'FASH')}
today = datetime.date.today(); J = lambda n: (today - datetime.timedelta(days=n)).isoformat()
J100, J20 = J(100), J(20)
STOP = set('the a an and or for with of to in on by your my our new set pack kit pro mini max plus premium original official free shipping protection pcs piece pieces x 1 2 3 4 5 6 7 8 9 10 de la le les et pour avec du des un une en à au aux die der das und für mit von ein eine zu im het een voor met van op best sale off last day hot only today edition version gen collection bundle'.split())
def num(x):
    try: return int(float(x))
    except Exception: return 0
rows = {}
for f in sys.argv[1:]:
    d = json.loads(open(f, encoding='utf-8', errors='ignore').read())
    while isinstance(d, str): d = json.loads(d)
    if isinstance(d, dict): d = d.get('rows', [])
    for r in d: rows[(r.get('d') or '').lower().replace('www.', '')] = r
grams = collections.defaultdict(dict)
for dom, r in rows.items():
    best = [b for b in (r.get('best') or []) if isinstance(b, dict) and not R['EXTRA'].search(b.get('t') or '')]
    if not best: continue
    t = best[0].get('t') or ''
    if R['LAB'].search(t) or R['FASH'].search(t): continue
    h = r.get('h') or {}
    if not isinstance(h, dict) or not h: continue
    wk = sorted(h); vals = [num(h[k]) for k in wk]; pk = max(vals)
    if pk < 8: continue
    L = next(k for k, v in zip(wk, vals) if v >= max(5, 0.3 * pk)); i = wk.index(L); pre = vals[:i]
    zero = (len(pre) >= 2 and all(v <= max(2, 0.1 * pk) for v in pre)) or (i == 0 and wk[0] >= J100)
    if not (zero and J100 <= L <= J20): continue
    words = [w for w in re.findall(r"[a-zà-ÿ]+", t.lower()) if w not in STOP and len(w) > 2]
    for a, b in zip(words, words[1:]):
        grams[a + ' ' + b][dom] = (num(r.get('a')), L, t[:60], best[0].get('pr'))
res = sorted(((g, ds) for g, ds in grams.items() if len(ds) >= 3), key=lambda x: -len(x[1]))
print(len(rows), 'boutiques ;', len(res), 'expressions portées par >= 3 boutiques récentes')
for g, ds in res[:40]:
    print(f'== « {g} » ({len(ds)} boutiques)')
    for dom, (a, L, t, pr) in sorted(ds.items(), key=lambda x: -x[1][0])[:6]:
        print(f'   {dom[:30]:30} A{a:>4} déc {L} | {t} {pr}')
