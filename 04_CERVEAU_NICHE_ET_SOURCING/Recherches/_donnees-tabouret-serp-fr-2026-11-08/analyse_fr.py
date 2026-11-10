# Lecture des SERP Google FR en direct (navigation privée) : type des occupants, pages faites pour le mot, lecture dure/jouable/ouverte.
# usage: python3 analyse_fr.py serp_fr/serp.json meta.json [dom.json|-]
import json, re, sys, unicodedata
from urllib.parse import urlparse
from collections import Counter
serp = json.load(open(sys.argv[1])); meta = {m['q']: m for m in json.load(open(sys.argv[2]))}
dom = json.load(open(sys.argv[3])) if len(sys.argv) > 3 and sys.argv[3] != '-' else {}
GEN = re.compile(r'(^|\.)(amazon|cdiscount|leroymerlin|ikea|maisonsdumonde|laredoute|conforama|but|castorama|manomano|fnac|darty|carrefour|auchan|leclerc|e\.leclerc|leboncoin|ebay|temu|aliexpress|vente-unique|westwing|made|kavehome|sklum|habitat|alinea|jysk|gifi|lidl|action|centrakor|atmosphera|drawer|sweeek|miliboo|3suisses|bricodepot|bricomarche|lapeyre|rueducommerce|boulanger|decathlon|idealo|ledenicheur|wayfair|vidaxl|hellopro|maisonsdumonde|cultfurniture|lafoirfouille|hema|zarahome|hm|wehome|pier-import|tikamoon|delamaison|mobilier-deco|venteunique|mondeca|bobochic|fly|camif|beliani|homifab|home24|pamono|selency|la-redoute|truffaut|jardiland|gamm-vert|botanic|intermarche|showroomprive|veepee|rakuten|darty|metro|cuisinella|so-inside|lemondedesartisans|retif|manutan|bruneau|raja|calipage|ikea|pier|alterego-design|5five|leboncoin|kavehome|thesocialitefamily|bellelliufficio|livin24|novomeuble|kokmaison|maisonpavane|oviala|pierimport|northdeco|kosmi)\.(fr|com|eu|net|be|de|es|it|co\.uk)$')
CONTENU = re.compile(r'(^|\.)(pinterest|youtube|reddit|facebook|instagram|tiktok|quora|wikipedia|wikihow|marieclaire|cotemaison|maisonapart|elle|deco|maison-travaux|ideal-maison|maisoncreative|journaldesfemmes|lemonde|lefigaro|leparisien|20minutes|ouest-france|60millions-mag|quechoisir|lesnumeriques|clubic|maisonetjardin|ideemaison|madame\.lefigaro|houzz|domozoom|habitatpresto|cosy-et-tendance|mydecolab|ladecoratrice|maisonmagazine|art-et-decoration|cotemaison|homify|trustpilot|avis-verifies)\.(fr|com|org|net)$')
def host(u):
    try: return urlparse(u).hostname.replace('www.', '')
    except Exception: return ''
DOMRE = re.compile(r'^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$')
def typ(h):
    if not DOMRE.match(h or ''): return 'C'
    if GEN.search(h): return 'G'
    if CONTENU.search(h): return 'C'
    return 'S'
def un(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
STOP = {'de', 'en', 'et', 'avec', 'pour', 'la', 'le', 'les', 'du', 'a', 'cm'}
def toks(s): return re.sub(r'[^a-z0-9 ]', ' ', un(s).replace('-', ' ')).split()
def stem(w): return w[:6] if len(w) > 6 else w.rstrip('s').rstrip('e') if len(w) > 4 else w
def faite(title, q):
    t = [stem(w) for w in toks(title)]
    return all(any(x.startswith(stem(w)) for x in t) for w in toks(q) if w not in STOP)
out, alldom = {}, set()
for q, v in serp.items():
    if not v.get('pages'): continue
    org = v['pages'][0]['org'][:10]
    rows = []
    for i, o in enumerate(org, 1):
        h = host(o['u']); alldom.add(h)
        rows.append(dict(pos=i, h=h, typ=typ(h), faite=faite(o['t'], q), t=o['t'], u=o['u'], **{k: dom.get(h, {}).get(k) for k in ('as', 'rd', 'trD', 'tr')}))
    top5 = [r for r in rows[:5] if r['typ'] == 'S' and r['faite']]
    lect = 'dure' if len(top5) >= 3 else ('jouable' if len(top5) == 2 else 'ouverte')
    spec = [r for r in rows if r['typ'] == 'S' and r['as'] is not None]
    porte = min(spec, key=lambda r: r['as']) if spec else None
    m = meta.get(q, {})
    out[q] = dict(col=m.get('col', 'Accueil'), vol=m.get('vol'), kd=m.get('kd'), lect=lect, n_faite_top5=len(top5), G=sum(r['typ'] == 'G' for r in rows), C=sum(r['typ'] == 'C' for r in rows), S=sum(r['typ'] == 'S' for r in rows), rows=rows, porte=porte, ads=v['pages'][0]['ads'], spons=v['pages'][0].get('spons'), heads=v['pages'][0]['heads'])
json.dump(out, open('lecture_fr.json', 'w'), ensure_ascii=False)
open('domaines.txt', 'w').write('\n'.join(sorted(d for d in alldom if d and typ(d) != 'C' and DOMRE.match(d))))
print(Counter(x['lect'] for x in out.values()))
for q, x in out.items():
    p = x['porte']
    print(f"{x['lect']:8} {q:34} G{x['G']} C{x['C']} S{x['S']} | " + ', '.join(f"{r['h']}{'*' if r['faite'] else ''}[{r['typ']}]" for r in x['rows'][:6]) + (f" | porte {p['h']} AS{p['as']} pos{p['pos']}" if p else ''))
