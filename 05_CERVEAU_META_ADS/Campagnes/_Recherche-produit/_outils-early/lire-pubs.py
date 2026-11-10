# lire-pubs : affiche un export de la base d'ads TrendTrack regroupé par domaine ({calls, n, rows:[{d,n,pages,c,maxd,lu}]})
# Garde les domaines jamais vus dont les pubs mènent à une fiche /products/, sans labo, mode, personnalisé ni numérique.
# Usage : python -I -X utf8 lire-pubs.py <export> [minPubs=2]
import json, re, sys
code = open('ftrend3.py', encoding='utf-8').read()
R = {n: re.compile(eval(re.search(n + r" = re\.compile\((r\".*?\")\)\n", code, re.S).group(1))) for n in ('LAB', 'FASH')}
src_obj = open('objets-p2.py', encoding='utf-8').read()
BAD = re.compile(eval(re.search(r'BAD = re\.compile\((r".*?")\)\n', src_obj, re.S).group(1)))
JUNK = re.compile(r"(?i)(supplement|serum|cream|gummies|capsule|dress|pajama|shirt|hoodie|jacket|pants|legging|bra\b|lingerie|shoe|boot|sneaker|jewel|necklace|earring|bracelet|perfume|book|course|ebook|wig|hair|skin|beauty|makeup|lash|tea\b|coffee-bean|protein|vitamin|collagen|creatine|magnesium|probiotic)")
d = json.loads(open(sys.argv[1], encoding='utf-8').read())
while isinstance(d, str): d = json.loads(d)
amin = int(sys.argv[2]) if len(sys.argv) > 2 else 2
seen = set(l.strip().lower() for l in open('deja-vus2.txt', encoding='utf-8') if l.strip())
lot = open('../2026-11-04 - Early Market v2 (lot 2).md', encoding='utf-8').read().lower()
print(d['n'], 'pubs,', len(d['rows']), 'domaines')
k = 0
for x in sorted(d['rows'], key=lambda x: -x['n']):
    dom = x['d']
    if x['n'] < amin or dom in seen or dom.split('.')[0] in lot: continue
    if any(s in dom for s in ('facebook.', 'instagram.', 'amazon.', 'etsy.', 'tiktok', 'apple.', 'google.', 'fb.me', 'linktr', 'youtube')): continue
    lu = x['lu']; slug = lu.replace('-', ' ')
    if '/products/' not in lu: continue
    if JUNK.search(slug) or R['LAB'].search(slug) or R['FASH'].search(slug) or BAD.search(slug): continue
    k += 1
    print(f"{dom[:30]:30} {x['n']:>3} pubs {x['c']:12} {x['pages'][:28]:28} | {lu[:110]}")
print(k, 'gardés')
