# lire-annonceurs : affiche un export de la base Annonceurs TrendTrack ({lus, n, keep:[{n,ra,cr,dec,cs,bl}]})
# en marquant les domaines deja vus. Usage : python -I -X utf8 lire-annonceurs.py <export>
import json, sys, re
code = open('ftrend3.py', encoding='utf-8').read()
R = {n: re.compile(eval(re.search(n + r" = re\.compile\((r\".*?\")\)\n", code, re.S).group(1))) for n in ('LAB', 'FASH')}
src_obj = open('objets-p2.py', encoding='utf-8').read()
BAD = re.compile(eval(re.search(r'BAD = re\.compile\((r".*?")\)\n', src_obj, re.S).group(1)))
JUNK = re.compile(r"(?i)(supplement|drainage|serum|cream|gummies|capsule|sleepwear|dress|pajama|shirt|hoodie|jacket|pants|bra\b|lingerie|shoe|boot|sneaker|hat|cap\b|jewel|necklace|ring|earring|bracelet|watch|perfume|quiz|replit|lp\b|sales-page|book|course|ebook|wig|hair|skin|beauty|makeup|lash|nail-polish|tea\b|coffee|protein|vitamin|collagen)")
d = json.loads(open(sys.argv[1], encoding='utf-8').read())
while isinstance(d, str): d = json.loads(d)
print(d['lus'], 'lues', d['n'], 'gardees')
seen = set(l.strip().lower() for l in open('deja-vus2.txt', encoding='utf-8') if l.strip())
lot = open('../2026-11-04 - Early Market v2 (lot 2).md', encoding='utf-8').read().lower()
for x in sorted(d['keep'], key=lambda x: -x['ra']):
    dom = x['bl'][0].split('/')[0] if x['bl'] else ''
    v = 'vu' if dom and (dom in seen or dom.split('.')[0] in lot) else ''
    bl = ' ; '.join(x['bl'])[:90]
    if len(sys.argv) > 2:  # mode filtre : objets en /products/, jamais vus, ni labo / mode / numerique
        slug = ' '.join(x['bl']).replace('-', ' ')
        if v or '/products/' not in slug.replace(' ', '-') and '/products/' not in ' '.join(x['bl']): continue
        if JUNK.search(slug) or R['LAB'].search(slug) or R['FASH'].search(slug) or BAD.search(slug): continue
    print(f"{v:2} {x['n'][:28]:28} A{x['ra']:>4} cr{x['cr']} dec{x['dec']} {x['cs'][:16]:16} | {bl}")
