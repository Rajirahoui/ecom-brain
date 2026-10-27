# SPIKE (jetable) : une boutique = un appel products.json (Shopify), 10 s d'écart. Sinon titre de la page d'accueil.
import json, sys, time, collections, re, urllib.request, os
out = sys.argv[1]; doms = sys.argv[2:]
res = json.load(open(out)) if os.path.exists(out) else {}
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return r.status, r.read()
for d in doms:
    if d in res: continue
    rec = {}
    try:
        st, body = get(f'https://{d}/products.json?limit=250')
        prods = json.loads(body).get('products', [])
        types = collections.Counter((p.get('product_type') or '?').strip() or '?' for p in prods)
        rec = {'shopify': True, 'produits_page1': len(prods), 'types': types.most_common(6),
               'vendeurs': collections.Counter(p.get('vendor') for p in prods).most_common(3),
               'plus_ancien': min((p.get('created_at') or '9')[:10] for p in prods) if prods else None,
               'titres': [p['title'][:60] for p in prods[:12]]}
    except Exception as e:
        rec = {'shopify': False, 'err': str(e)[:80]}
        try:
            st, body = get(f'https://{d}/')
            m = re.search(rb'<title[^>]*>(.*?)</title>', body, re.S | re.I)
            rec['titre_accueil'] = m.group(1).decode('utf8', 'ignore').strip()[:140] if m else None
        except Exception as e2:
            rec['err2'] = str(e2)[:80]
    res[d] = rec
    json.dump(res, open(out, 'w'), indent=1, ensure_ascii=False)
    print(d, json.dumps(rec, ensure_ascii=False)[:700]); sys.stdout.flush()
    time.sleep(10)
