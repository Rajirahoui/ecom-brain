"""Recherche de boutiques par l'API publique TrendTrack, avec un PLAFOND DE CRÉDITS bloquant.

Usage :
  python -I tt-api.py shops "<paramètres GET /v1/shops>" --max <nb boutiques> --out <fichier.json>
  python -I tt-api.py budget            -> crédits utilisés / plafond (local) + quota restant (API)

Exemple :
  python -I tt-api.py shops "createdAfter=2026-08-15&minActiveAds=60&maxProductsCount=5&sortBy=activeAds&order=desc&categoryIds=1031,1032" --max 200 --out pet.json

Règles :
- 1 boutique renvoyée = 1 crédit (mesuré le 13/11). Plafond fixé par Raji : voir BUDGET (tt-api-budget.json).
- Le script REFUSE toute page qui ferait dépasser le plafond.
- La clé est lue dans ~/.claude/early-travail/.tt-api-key (hors vault) et n'est JAMAIS affichée.
- categoryIds = identifiants de niche TT (ceux de tt-niches-objets.json), séparés par des virgules.
"""
import json
import os
import sys
import urllib.parse
import urllib.request

HOME = os.path.expanduser('~')
KEY_FILE = os.path.join(HOME, '.claude', 'early-travail', '.tt-api-key')
BUDGET = os.path.join(HOME, '.claude', 'early-travail', 'tt-api-budget.json')
BASE = 'https://api.trendtrack.io/v1'


def key():
    return open(KEY_FILE, encoding='utf-8').read().strip()


def get(path, params=None):
    q = ''
    if params:
        q = '?' + urllib.parse.urlencode(params, doseq=True)
    req = urllib.request.Request(BASE + path + q, headers={'Authorization': 'Bearer ' + key()})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def budget_load():
    if not os.path.exists(BUDGET):
        json.dump({'cap': 2000, 'used': 0, 'note': 'plafond fixé par Raji le 13/11/2026'}, open(BUDGET, 'w'))
    return json.load(open(BUDGET))


def budget_add(n):
    b = budget_load()
    b['used'] += n
    json.dump(b, open(BUDGET, 'w'))
    return b


def parse_params(s):
    out = {}
    for k, v in urllib.parse.parse_qsl(s, keep_blank_values=False):
        if k in ('categoryIds', 'languages', 'currencies'):
            out[k] = [x for x in v.split(',') if x]
        else:
            out[k] = v
    return out


def ligne(x):
    cat = x.get('catalog') or {}
    bs = (cat.get('bestSellers') or [{}])[0] if cat.get('bestSellers') else {}
    adv = x.get('advertising') or {}
    tr = x.get('traffic') or {}
    prof = x.get('profile') or {}
    hist = [h.get('value') for h in (adv.get('history') or [])][-8:]
    return {'d': x.get('domain'), 'a': adv.get('activeAds'), 'tot': adv.get('totalAds'), 'p': cat.get('productsCount'),
            'cr': (x.get('createdAt') or '')[:10], 'v': tr.get('monthlyVisits'), 'cc': prof.get('countryCode'),
            'cur': prof.get('currency'), 't': bs.get('title', ''), 'pr': bs.get('price'), 'courbe': hist,
            # ajout du 13/11 soir (coach-trendtrack) : best-seller brut (URL de la fiche) et historique daté complet (calcul de w1)
            'bs': bs, 'hist': adv.get('history') or []}


def cmd_shops(params_str, maxn, out):
    params = parse_params(params_str)
    b = budget_load()
    rows, offset, total = [], 0, None
    while len(rows) < maxn:
        lim = min(100, maxn - len(rows))
        if b['used'] + lim > b['cap']:
            print('PLAFOND : %d/%d crédits utilisés, page de %d refusée' % (b['used'], b['cap'], lim))
            break
        p = dict(params, limit=lim, offset=offset)
        r = get('/shops', p)
        data = r.get('data') or []
        b = budget_add(len(data))
        total = (r.get('pagination') or {}).get('total')
        rows += [ligne(x) for x in data]
        offset += len(data)
        if len(data) < lim or (total is not None and offset >= total):
            break
    json.dump({'params': params, 'total': total, 'n': len(rows), 'rows': rows}, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print('lu %d boutiques (total %s) -> %s ; crédits %d/%d' % (len(rows), total, out, b['used'], b['cap']))


def cmd_budget():
    b = budget_load()
    u = get('/usage')
    print('local : %d/%d crédits ; API : quota restant %s' % (b['used'], b['cap'], (u.get('includedQuota') or {}).get('remaining')))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('shops', 'budget'):
        print(__doc__)
        sys.exit(1)
    if a[0] == 'budget':
        cmd_budget()
    else:
        maxn = int(a[a.index('--max') + 1]) if '--max' in a else 100
        out = a[a.index('--out') + 1] if '--out' in a else 'tt-api-out.json'
        cmd_shops(a[1], maxn, out)
