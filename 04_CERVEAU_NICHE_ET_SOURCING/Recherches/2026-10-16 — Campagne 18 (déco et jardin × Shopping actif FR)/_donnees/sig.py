# Dropship signals per domain: Shopify catalog, shipping delay, legal entity, supplier/China wording.
import json, re, sys, time, html, urllib.request, collections, statistics
from urllib.parse import urljoin
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/141 Safari/537.36"}
def fetch(u, t=15):
    try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read().decode('utf-8', 'ignore')
    except Exception: return None
def text(h):
    h = re.sub(r'(?s)<(script|style).*?</\1>', '', h); h = html.unescape(re.sub(r'<[^>]+>', ' ', h)); return re.sub(r'\s+', ' ', h)
out = json.load(open(sys.argv[1])) if len(sys.argv) > 2 and __import__('os').path.exists(sys.argv[1]) else {}
for d in sys.argv[2:]:
    if d in out: continue
    r = {}
    pj = fetch(f"https://{d}/products.json?limit=250")
    try:
        p = json.loads(pj)['products']; r['shopify'] = True; r['n_produits'] = len(p) if len(p) < 250 else '250+'
        r['types'] = collections.Counter((x.get('product_type') or '?') for x in p).most_common(4)
        pr = [float(x['variants'][0]['price']) for x in p if x.get('variants')]; r['prix_median'] = statistics.median(pr) if pr else None
        dates = sorted(x['published_at'][:10] for x in p if x.get('published_at')); r['plus_ancien_produit'] = dates[0] if dates else None
        tags = ' '.join(t.lower() for x in p for t in x.get('tags', []))
        r['tags_suspects'] = sorted(set(re.findall(r'aliexpress|dsers|cjdropshipping|zendrop|autods|spocket|syncee|minea', tags)))
    except Exception:
        r['shopify'] = False
    home = fetch(f"https://{d}/") or ''
    links = set(urljoin(f"https://{d}/", m) for m in re.findall(r'href="([^"#]+)"', home) if re.search(r'livraison|expedition|shipping|mentions|legal|cgv', m, re.I) and not m.startswith('http') or (d in m and re.search(r'livraison|expedition|shipping|mentions|legal|cgv', m, re.I)))
    if r['shopify']: links |= {f"https://{d}/policies/shipping-policy", f"https://{d}/policies/legal-notice"}
    txt = ' '.join(text(h) for h in (fetch(u) for u in sorted(links)[:4]) if h)
    r['delais'] = sorted(set(m.group(0) for m in re.finditer(r'\d{1,2}\s?(?:à|-|–)\s?\d{1,2}\s?jours(?: ouvr[ée]s| ouvrables)?', txt)))[:5]
    ent = re.findall(r'\b([A-Z][\w&\'\- ]{1,40}?\s(?:LLC|LTD|Ltd|Limited|SASU|SAS|SARL|EURL|EI|GmbH|B\.V\.|S\.L\.|s\.r\.o))\b', txt)
    r['entite'] = sorted(set(e.strip() for e in ent))[:3]
    legal = ' '.join(m.group(0) for m in re.finditer(r'.{0,60}(siège social|siège|édité par|exploité par|raison sociale|registered).{0,220}', txt, re.I))
    r['siege'] = legal[:300]
    r['pays_siege'] = sorted(set(re.findall(r'(États-Unis|Etats-Unis|USA|Wyoming|Delaware|Hong Kong|Chine|China|Royaume-Uni|United Kingdom|London|Irlande|Dublin|Estonie|Lituanie|Bulgarie|Pologne|Espagne|Pays-Bas|Allemagne|Dubaï|Emirats|Paris|France)', legal)))
    r['mots_dropship'] = sorted(set(m.lower() for m in re.findall(r'entrepôt (?:étranger|partenaire|international)|fournisseurs?|plusieurs colis|envoyés séparément|hors union européenne|hors UE|Chine|Asie', txt, re.I)))
    r['siren'] = sorted(set(re.findall(r'\b\d{3}\s?\d{3}\s?\d{3}\b', txt)))[:2]
    out[d] = r
    json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
    print(d, json.dumps(r, ensure_ascii=False)[:400], flush=True)
    __import__('time').sleep(20)
