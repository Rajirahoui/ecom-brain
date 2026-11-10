import json, re, sys, collections
BIG = r"leroy|merlin|manomano|amazon|cdiscount|maisons du monde|maisonsdumonde|castorama|ikea|redoute|conforama|but\b|but\.fr|fnac|darty|carrefour|auchan|lidl|aldi|bricodepot|brico|gamm vert|jardiland|truffaut|botanic|westwing|vente-unique|beliani|sklum|habitat|la foir|gifi|action|kave|alinea|zara|h&m|hema|bol\.|otto|wayfair|temu|aliexpress|shein|ebay|rakuten|fruugo|idealo|kiabi|leclerc|intermarche|super u|weldom|mr\.bricolage|bricomarch|point\.p|hornbach|jysk|xxxlutz|home24|made\.com|loberon|westwing|zalando|decathlon|norauto|boulanger|cultura|centrakor|la halle|tati|stokomani|noz\b|baobaw|pier import|bouchara|camif|ampm|am\.pm|galeries|printemps|bon march|conran|maison du monde|so inside|monoprix|hema|nature & d|nature et d|truffaut|villaverde|mondial|lapeyre|fly\b|atlas|cuir center|rueducommerce|veepee|showroomprive|tikamoon|fermob|hesperide|kettler|proloisirs|oviala|happy garden|jardindeco|jardin-deco|hespéride|pier"
price = re.compile(r"^\d[\d\s\u202f.,]*\s?€$")
skip = re.compile(r"^(\+|Gratuit|Livraison|Note magasin|Par |\(|Prix|Promo|Soldes|En stock|Retours|Retrait|Avis|Voir|Comparer|Sponsoris|Occasion|Utilisé|Remis|et plus|Accéder|Visiter|Offres Flash|Ventes flash)", re.I)
def merchants(snip):
    out = []
    for block in snip.split(' ##### '):
        toks = [t.strip() for t in block.split(' | ')]
        for i, t in enumerate(toks):
            if price.match(t):
                for j in range(i + 1, min(i + 4, len(toks))):
                    n = toks[j]
                    if price.match(n) or skip.match(n) or len(n) > 45: continue
                    out.append(n); break
        for t in toks:
            m = re.match(r"^https?://(?:www\.)?([a-z0-9.-]+\.[a-z]{2,})", t)
            if m: out.append(m.group(1))
    return out
d = json.load(open(sys.argv[1]))
cnt = collections.Counter(); where = collections.defaultdict(set)
for q, r in d.items():
    for m in set(merchants(r.get('snippet', ''))):
        if re.search(BIG, m, re.I): continue
        cnt[m] += 1; where[m].add(q)
for m, c in cnt.most_common():
    print(f"{c:2d} | {m} | {', '.join(sorted(where[m]))[:110]}")
