# pool-meta : fusionne tous les exports TrendTrack (format ftrend : d, a, t, p, acs, h, best[{t,pub,pr}])
# et garde les boutiques selon des criteres PRODUIT uniquement (aucun chiffre de pubs TT ne sert a exclure,
# consigne du user du 05/11 : « TrendTrack dit n'importe quoi pour les pubs »). Les chiffres TT ne servent qu'a trier.
# Usage : python -I -X utf8 pool-meta.py <dossier des exports>   (lance depuis _outils-early)
import json, os, re, sys, glob
src = sys.argv[1]
code = open('ftrend3.py', encoding='utf-8').read()
R = {n: re.compile(eval(re.search(n + r" = re\.compile\((r\".*?\")\)\n", code, re.S).group(1))) for n in ('EXTRA', 'LAB', 'FASH')}
FOOD = re.compile(r"(?i)\b(candy|bonbons?|chocolate?s?|snacks?|jerky|sauce|spice|épices?|rum|rhum|wine|vin|beer|bière|whisky|gin|vodka|cookies?|cake|gâteau|book|livre|buch|course|formation|ebook|template|preset|ticket|membership|poster|print|art print|sticker pack|gift card|carte cadeau)\b")
def rows_of(path):
    try: d = json.loads(open(path, encoding='utf-8', errors='ignore').read())
    except Exception: return []
    for _ in range(3):
        if isinstance(d, str):
            try: d = json.loads(d)
            except Exception: return []
    if isinstance(d, dict): d = d.get('rows') or d.get('A', []) + d.get('B', []) if ('rows' in d or 'A' in d) else []
    return [r for r in d if isinstance(r, dict) and r.get('d') and 'best' in r] if isinstance(d, list) else []
best = {}
files = sorted(glob.glob(os.path.join(src, '*.raw')) + glob.glob(os.path.join(src, '*.json')), key=os.path.getmtime)
for f in files:
    for r in rows_of(f):
        dom = r['d'].lower().replace('www.', '')
        best[dom] = r  # le plus recent ecrase
lot = open('../2026-11-04 - Early Market v2 (lot 2).md', encoding='utf-8').read().lower()
lot += open('../2026-11-03 - Early Market v2.md', encoding='utf-8').read().lower() if os.path.exists('../2026-11-03 - Early Market v2.md') else ''
st = {}; keep = []
def inc(k): st[k] = st.get(k, 0) + 1
for dom, r in best.items():
    p = int(r.get('p') or 0)
    if not 1 <= p <= 10: inc('plus_de_10_fiches'); continue
    b = [x for x in (r.get('best') or []) if isinstance(x, dict) and not R['EXTRA'].search(x.get('t') or '')]
    if not b: inc('sans_produit'); continue
    t = b[0].get('t') or ''
    if R['LAB'].search(t): inc('labo_sante'); continue
    if R['FASH'].search(t): inc('mode_bijou'); continue
    if FOOD.search(t): inc('alimentaire_numerique'); continue
    if dom.split('.')[0] in lot: inc('deja_vu_a_la_main'); continue
    cur = (r.get('cur') or '').upper(); loc = (r.get('loc') or 'en')[:2].lower()
    if cur not in ('USD', 'GBP', 'CAD', 'AUD', 'EUR', 'NZD') or loc not in ('en', 'de', 'nl', 'fr'): inc('boutique_hors_marches'); continue
    if loc == 'fr' or (r.get('cc') or '') == 'FR': inc('boutique_francaise'); continue
    # decollage TT (meme regle que ftrend4) : ne sert qu'a TRIER, TT vieillit les pubs
    h = r.get('h') or {}; L = None
    if isinstance(h, dict) and h:
        wk = sorted(h); vals = [int(h[k] or 0) for k in wk]; pk = max(vals)
        if pk: L = next(k for k, v in zip(wk, vals) if v >= max(1, 0.3 * pk)); L = None if L == wk[0] else L
    acs = r.get('acs') or {}
    top = sorted(acs.items(), key=lambda kv: -(kv[1] or 0))[:3] if isinstance(acs, dict) else []
    zone = 'P2a_tt_3a6mois' if L and '2026-05-08' <= L < '2026-08-04' else 'P2b_tt_recent' if L and L >= '2026-08-04' else 'P2c_tt_ancien_ou_inconnu'
    keep.append(dict(d=dom, zone=zone, dec=L, t=t[:60], pr=b[0].get('pr'), pub=b[0].get('pub'), p=p, a=int(r.get('a') or 0), tot=int(r.get('t') or 0), pays=','.join(k for k, v in top)))
    inc('garde'); inc(zone)
keep.sort(key=lambda x: (x['zone'], -x['a']))
print(len(files), 'fichiers,', len(best), 'boutiques uniques', st)
for x in [k for k in keep if k['zone'] == 'P2a_tt_3a6mois'][:40]: print(f"{x['d'][:28]:28} dec{x['dec']} A{x['a']:>5}/T{x['tot']:>6} p{x['p']} {x['pays']:10} | {x['t'][:46]} {x['pr']}")
json.dump(keep, open('pool-meta-p2.json', 'w', encoding='utf-8'), ensure_ascii=True)
