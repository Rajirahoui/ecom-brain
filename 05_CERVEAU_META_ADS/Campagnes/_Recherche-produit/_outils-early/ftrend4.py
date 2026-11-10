# ftrend4 : comme ftrend3, mais l'âge Early se juge au DÉCOLLAGE DES PUBS (courbe ads_historic partie de ~0),
# jamais à la date de la fiche produit (correction du user, 05/11 19h50).
# Groupe A : décollage entre J-93 et J-30. Groupe B : courbe déjà active avant, mais produit vedette publié depuis J-93
# (nouveau produit d'une boutique qui faisait déjà de la pub) -> âge à vérifier produit par produit sur Meta.
import json, re, sys
src = sys.argv[1]; J93 = '2026-08-04'; J30 = '2026-10-06'
code = open('ftrend3.py', encoding='utf-8').read()
R = {n: re.compile(eval(re.search(n + r" = re\.compile\((r\".*?\")\)\n", code, re.S).group(1))) for n in ('EXTRA', 'LAB', 'FASH')}
def num(x):
    try: return int(float(x))
    except Exception: return 0
d = json.loads(open(src, encoding='utf-8', errors='ignore').read())
while isinstance(d, str): d = json.loads(d)
if isinstance(d, dict): d = d.get('rows', [])
seen = set(l.strip().lower() for l in open('deja-vus2.txt', encoding='utf-8') if l.strip())
CORE = {'US', 'GB', 'CA', 'AU', 'DE', 'FR', 'NL'}
st = {}; A = []; B = []
def inc(k): st[k] = st.get(k, 0) + 1
for r in d:
    dom = (r.get('d') or '').lower().replace('www.', '')
    acs = r.get('acs') or {}
    if not isinstance(acs, dict): inc('sans_pays'); continue
    tot = sum(num(v) for v in acs.values()); core = sum(num(v) for k, v in acs.items() if k in CORE)
    if not tot or core / tot < 0.5: inc('hors_coach'); continue
    if dom in seen: inc('vu'); continue
    best = [b for b in (r.get('best') or []) if isinstance(b, dict) and not R['EXTRA'].search(b.get('t') or '')]
    if not best: inc('sans_produit'); continue
    m = best[0]
    if R['LAB'].search(m.get('t') or ''): inc('labo_sante'); continue
    if R['FASH'].search(m.get('t') or ''): inc('mode_bijou'); continue
    a = num(r.get('a')); t = num(r.get('t')) or a; inact = max(t - a, 0)
    if inact > 3 * max(a, 1): inc('ratio'); continue
    h = r.get('h') or {}
    if not isinstance(h, dict) or not h: inc('sans_courbe'); continue
    wk = sorted(h); vals = [num(h[k]) for k in wk]; pk = max(vals)
    if pk < 15: inc('moins_de_15_pubs'); continue
    L = next(k for k, v in zip(wk, vals) if v >= max(5, 0.3 * pk)); i = wk.index(L); pre = vals[:i]
    zero = (len(pre) >= 2 and all(v <= max(2, 0.1 * pk) for v in pre)) or (i == 0 and wk[0] >= J93)
    row = dict(d=dom, decollage=L, a=a, inact=inact, p=r.get('p'), cur=r.get('cur'), courbe=vals[-10:], main=m, best=best[:4])
    if zero and J93 <= L <= J30: inc('A_decollage_ok'); A.append(row); continue
    if zero and L > J30: inc('decollage_moins_1_mois'); continue
    if m.get('pub') and m['pub'] >= J93: inc('B_nouveau_produit_boutique_active'); B.append(row); continue
    inc('pubs_lancees_avant_J93')
print(len(d), 'lignes', st)
for tag, G in (('A', A), ('B', B)):
    G.sort(key=lambda x: -x['a'])
    for x in G[:40]:
        print(f"{tag} {x['d'][:28]:28} déc {x['decollage']} A{x['a']:>4}/I{x['inact']:>4} p{x['p']} {x['courbe']} | {(x['main'].get('t') or '')[:48]} {x['main'].get('pr')} ({x['main'].get('pub')})")
json.dump({'A': A, 'B': B}, open(src.rsplit('.', 1)[0] + '-sl4.json', 'w', encoding='utf-8'), ensure_ascii=False)
