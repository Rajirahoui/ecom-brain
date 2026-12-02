"""Choisit, dans maps.json, les agences web à visiter : les mieux notées de chaque ville.

Note bayésienne : (avis x note + 30 x 4,6) / (avis + 30). Une fiche à 5,0 sur 3 avis ne passe pas
devant une fiche à 4,9 sur 300. On garde les 5 premières de chaque ville, une seule fois par domaine.
usage : python choisir_candidats.py maps.json candidats-maps.json [par_ville=5]
"""
import json, re, sys
from urllib.parse import urlparse

src, out = sys.argv[1], sys.argv[2]
par_ville = int(sys.argv[3]) if len(sys.argv) > 3 else 5
maps = json.load(open(src, encoding='utf-8'))

CAT = re.compile(r'web|site|design|agence|agency|marketing|internet|diseño|digital|graphi|publicit|advertis|logiciel|software|conception|communication|Werbe|Agentur|grafic', re.I)
FERME = re.compile(r'closed|fermé|geschlossen|cerrado|chiuso', re.I)
ANNUAIRE = re.compile(r'sortlist|clutch\.co|designrush|goodfirms|facebook\.com|instagram\.com|linkedin\.com|yelp\.|pagesjaunes|google\.', re.I)

def domaine(u):
    h = urlparse(u).netloc.lower()
    return h[4:] if h.startswith('www.') else h

vus, res = set(), []
for q, items in maps.items():
    ville = re.sub(r'^(agence web|web design agency|Webdesign Agentur|agencia diseño web|web agency)\s+', '', q, flags=re.I)
    garde = []
    for x in items:
        if x.get('sponso') or not x.get('site') or not x.get('rating'):
            continue
        if x['rating'] < 4.7 or x.get('reviews', 0) < 20:
            continue
        if FERME.search(x.get('cat') or '') or not CAT.search((x.get('cat') or '') + ' ' + x['name']):
            continue
        if ANNUAIRE.search(x['site']):
            continue
        d = domaine(x['site'])
        if d in vus:
            continue
        x['bayes'] = round((x['reviews'] * x['rating'] + 30 * 4.6) / (x['reviews'] + 30), 3)
        x['domaine'] = d
        garde.append(x)
    garde.sort(key=lambda x: -x['bayes'])
    for x in garde[:par_ville]:
        vus.add(x['domaine'])
        # on retire les paramètres de suivi (utm) de l'adresse du site
        site = x['site'].split('?utm')[0].split('&utm')[0]
        res.append({'id': f"M{len(res) + 1:03d}", 'name': x['name'], 'site': site, 'city': ville,
                    'rating': x['rating'], 'reviews': x['reviews'], 'cat': x['cat'], 'bayes': x['bayes'],
                    'maps': x.get('maps'), 'source': 'maps'})

json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(res), 'candidats,', len(maps), 'recherches')
