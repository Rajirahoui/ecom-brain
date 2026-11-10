import json, re, sys, unicodedata, csv
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', re.sub(r"[’'\-]", ' ', s)).strip()
STOP = {'de','du','des','pour','en','a','la','le','les','l','d','et','sur','un','une','avec'}
def key(s):
    return ' '.join(sorted(w for w in (re.sub(r'(x|s)$', '', w) for w in norm(s).split()) if w not in STOP))
BR = r"\b(leroy|merlin|castorama|casto|brico|ikea|action|gifi|lidl|aldi|amazon|temu|aliexpress|shein|wish|maison du monde|maisons du monde|but|conforama|centrakor|hema|stokomani|cdiscount|carrefour|auchan|leclerc|lapeyre|weldom|bricomarche|noz|zodio|alinea|la redoute|kiabi|primark|jysk|decathlon|manomano|darty|boulanger|westwing|zara|h ?& ?m|la foir ?fouille|foir fouille|tediore|normal|tefal|le creuset|staub|cristel|de buyer|opinel|laguiole|zwilling|fiskars|brita|philips|osram|xiaomi|ledvance|somfy|velux|dyson|vileda|duralex|arcoroc|luminarc|pyrex|ikea|emma|tediber|simba|dodo|bultex|tempur|yankee|durance|esteban|rituals|ceramique|habitat|sostrene|søstrene|flying tiger|tiger|mobilier de france|vente unique|maisonsdumonde|la halle|blancheporte|becquet|linvosges|tradilinge|alinea|camif|made in design|madura|tati|bouchara|tissus|leroy merlin|mr bricolage|point p|gerflor|tarkett|quick step|smart tiles|d c fix|dc fix|venilia|4murs|4 murs|gautier|kave|silvera|nespresso|smeg|kitchenaid|moulinex|seb|rowenta|bosch|lego)\b"
INFO = r"\b(comment|pourquoi|tuto|tutoriel|diy|fabriquer|fabrication|faire|patron|tricot|crochet au|couture|coudre|video|definition|que veut dire|quel|quelle|quels|quelles|signification|dessin|coloriage|occasion|gratuit|location|louer|recette|wikipedia|film|chanson|jeu)\b"
seeds = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1:] for l in open('seeds.tsv', encoding='utf8')}
raw = json.load(open('raw.json'))
out = []
for seed, rows in raw.items():
    lot, size, cat = seeds.get(seed, ['?', '?', '?'])
    if not rows:
        out.append(dict(seed=seed, lot=lot, size=size, cat=cat, head=0, fam=0, brand=0, cpc=0, top='')); continue
    tot = sum(r['volume'] for r in rows)
    brand = sum(r['volume'] for r in rows if re.search(BR, norm(r['phrase'])))
    keep = [r for r in rows if not re.search(BR, norm(r['phrase'])) and not re.search(INFO, norm(r['phrase']))]
    best = {}
    for r in keep:
        k = key(r['phrase'])
        if r['volume'] > best.get(k, {'volume': -1})['volume']: best[k] = r
    d = list(best.values())
    fam = sum(r['volume'] for r in d)
    sk = key(seed)
    head = max([r['volume'] for r in rows if key(r['phrase']) == sk] or [0])
    cp = [(r['cpc'], r['volume']) for r in d if r['cpc']]
    cpc = sum(c * v for c, v in cp) / max(1, sum(v for c, v in cp))
    top = ' · '.join(f"{r['phrase']} {r['volume']}" for r in sorted(d, key=lambda r: -r['volume'])[:4])
    out.append(dict(seed=seed, lot=lot, size=size, cat=cat, head=head, fam=fam, brand=round(100 * brand / max(1, tot)), cpc=round(cpc, 2), top=top, last=rows[-1]['volume'], n=len(rows)))
with open('synthese.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['seed','cat','lot','size','head','fam','brand','cpc','n','last','top'])
    w.writeheader(); [w.writerow({k: o.get(k, '') for k in w.fieldnames}) for o in out]
mode = sys.argv[1] if len(sys.argv) > 1 else 'lot'
sel = [o for o in out if (mode == 'all' or o['lot'] == 'L')]
for o in sorted(sel, key=lambda o: -o['fam']):
    print(f"{o['seed'][:28]:28} {o['cat'][:9]:9} {o['lot']}{o['size']} tete {o['head']:>6} fam {o['fam']:>7} cpc {o['cpc']:.2f} pub/cl {o['cpc']*200:5.0f} enseignes {o['brand']:>3}% | {o['top'][:110]}")
