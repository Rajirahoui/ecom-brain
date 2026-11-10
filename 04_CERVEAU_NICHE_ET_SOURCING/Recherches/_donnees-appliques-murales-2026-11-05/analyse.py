# Lecture des SERP Google en direct (navigation privée) : type des occupants, pages faites pour le mot, porte d'entrée.
# usage: python3 analyse.py <serp.json> <dom.json|-> <pays> [--domaines out.txt]
import json, re, sys
from urllib.parse import urlparse
serp = json.load(open(sys.argv[1]))
dom = json.load(open(sys.argv[2])) if sys.argv[2] != '-' else {}
PAYS = sys.argv[3]
GEN = re.compile(r'(^|\.)(amazon|ebay|etsy|argos|wayfair|dunelm|johnlewis|next|ikea|diy|screwfix|homebase|bhs|very|marksandspencer|habitat|therange|made|laredoute|lakeland|wilko|toolstation|tesco|sainsburys|temu|aliexpress|onbuy|manomano|lidl|aldi|bandq|bq|wickes|cuckooland|furniturebox|cultfurniture|oliverbonas|loaf|heals|anthropologie|zarahome|hm|riverisland|matalan|primark|tkmaxx|homesense|bm|bmstores|robertdyas|qvcuk|jdwilliams|studio|lovethesales|idealo|pricerunner|kelkoo|walmart|target|homedepot|lowes|bedbathandbeyond|overstock|potterybarn|westelm|cb2|crateandbarrel|rh|lampsplus|wayfair|kohls|macys|costco|samsclub|joss|allmodern|birchlane|perigold|houzz|gardentrading|coxandcox|andrewmartin|madeindesign|vinterior|grahamandgreen|rockettstgeorge|fenwick|debenhams|houseoffraser|tjhughes|artemest|lionshome|homary|ufurnish|mfi|sohohome|olivias|nest|britishironworkcentre|swiveluk|wallis|aboutliving|decorexi|clowas|mooboohome)\.(com|co\.uk|uk|net)$')
CONTENU = re.compile(r'(^|\.)(pinterest|youtube|reddit|facebook|instagram|tiktok|quora|wikipedia|wikihow|idealhome|homesandgardens|livingetc|houseandgarden|housebeautiful|elledecor|telegraph|theguardian|independent|dailymail|which|bbc|thesun|mirror|expressandstar|express|realhomes|countryliving|goodhousekeeping|thespruce|apartmenttherapy|architecturaldigest|bhg|hgtv|forbes|nytimes|cnn|usatoday|businessinsider|medium|houzz|dezeen|decoist|yourhomestyle)\.(com|co\.uk|org|net)$')
def host(u):
    try: return urlparse(u).hostname.replace('www.', '')
    except Exception: return ''
DOMRE = re.compile(r'^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$')
def typ(h):
    if not DOMRE.match(h or '') or 'views' in (h or ''): return 'C'
    if GEN.search(h): return 'G'
    if CONTENU.search(h): return 'C'
    return 'S'   # spécialiste / marque / site de niche (à vérifier à la main)
STOP = {'for', 'with', 'a', 'the', 'and', 'in', 'on', 'of'}
def norm(s): return re.sub(r'[^a-z0-9 ]', ' ', s.lower().replace('-', ' ')).split()
def faite(title, q):
    t = ' '.join(norm(title)).replace('lights', 'light').replace('sconces', 'sconce').replace('lamps', 'lamp')
    words = [w.replace('lights', 'light').replace('sconces', 'sconce') for w in norm(q) if w not in STOP]
    return all(re.search(r'\b' + re.escape(w.rstrip('s')) , t) for w in words)
out, alldom = {}, set()
for q, v in serp.items():
    org = v['pages'][0]['org'][:10]
    rows = []
    for i, o in enumerate(org, 1):
        h = host(o['u']); alldom.add(h)
        rows.append(dict(pos=i, h=h, typ=typ(h), faite=faite(o['t'], q), t=o['t'], **{k: dom.get(h, {}).get(k) for k in ('as', 'rd', 'trD')}))
    top5 = [r for r in rows[:5] if r['typ'] == 'S' and r['faite']]
    lect = 'dure' if len(top5) >= 3 else ('jouable' if len(top5) == 2 else 'ouverte')
    spec = [r for r in rows if r['typ'] == 'S' and r['as'] is not None]
    porte = min(spec, key=lambda r: r['as']) if spec else None
    out[q] = dict(lect=lect, n_faite_top5=len(top5), G=sum(r['typ'] == 'G' for r in rows), C=sum(r['typ'] == 'C' for r in rows), S=sum(r['typ'] == 'S' for r in rows), rows=rows, porte=porte, ads=v['pages'][0]['ads'], heads=v['pages'][0]['heads'])
    for p in v['pages'][1:]:
        for o in p['org']: alldom.add(host(o['u']))
json.dump(out, open(f'lecture_{PAYS}.json', 'w'), ensure_ascii=False)
if '--domaines' in sys.argv:
    open(sys.argv[sys.argv.index('--domaines') + 1], 'w').write('\n'.join(sorted(d for d in alldom if d and typ(d) != 'C' and DOMRE.match(d))))
from collections import Counter
print(Counter(x['lect'] for x in out.values()))
for q, x in out.items():
    p = x['porte']
    print(f"{x['lect']:8} {q:36} G{x['G']} C{x['C']} S{x['S']} | " + ', '.join(f"{r['h']}{'*' if r['faite'] else ''}({r['as']})" for r in x['rows'][:6]) + (f" | porte {p['h']} AS{p['as']} RD{p['rd']} tr{p['trD']} pos{p['pos']}" if p else ''))
