"""Cherche « Black Friday » hors thème : remises, produits, champs méta, pages, menus, politiques, métaobjets."""
import sys, os, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from gql import gql
R = re.compile(r'black|friday', re.I)
d = gql('''{ discountNodes(first:50){ nodes{ id discount{ __typename ... on DiscountAutomaticBasic{title status startsAt endsAt}
  ... on DiscountCodeBasic{title status codes(first:5){nodes{code}}} ... on DiscountAutomaticBxgy{title status} ... on DiscountAutomaticFreeShipping{title status}
  ... on DiscountCodeFreeShipping{title status} ... on DiscountCodeBxgy{title status} } } } }''')
print('REMISES')
for n in d['discountNodes']['nodes']:
    print(' ', n['id'], json.dumps(n['discount'], ensure_ascii=False))
json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'avant', '_remises.json'), 'w'), ensure_ascii=False, indent=1)
p = gql('''{ products(first:50){ nodes{ id title handle status descriptionHtml seo{title description}
  metafields(first:50){ nodes{ namespace key value } } variants(first:20){nodes{title}} } } }''')
print('PRODUITS')
for n in p['products']['nodes']:
    hits = []
    for champ in ('title', 'descriptionHtml'):
        if R.search(n[champ] or ''): hits.append(champ)
    if R.search(json.dumps(n['seo'])): hits.append('seo')
    for m in n['metafields']['nodes']:
        if R.search(m['value'] or ''): hits.append(f"{m['namespace']}.{m['key']}")
    print(' ', n['status'], n['handle'], hits)
pg = gql('{ pages(first:50){ nodes{ id title handle body } } }')
print('PAGES', [x['handle'] for x in pg['pages']['nodes'] if R.search(x['title'] + (x['body'] or ''))])
mn = gql('{ menus(first:30){ nodes{ handle items{ title items{ title } } } } }')
print('MENUS', [x['handle'] for x in mn['menus']['nodes'] if R.search(json.dumps(x, ensure_ascii=False))])
po = gql('{ shop{ name description shopPolicies{ type body } } }')
print('POLITIQUES', [x['type'] for x in po['shop']['shopPolicies'] if R.search(x['body'] or '')], 'shop desc', bool(R.search(po['shop']['description'] or '')))
mo = gql('{ metaobjectDefinitions(first:30){ nodes{ type } } }')
for t in mo['metaobjectDefinitions']['nodes']:
    o = gql('query($t:String!){ metaobjects(type:$t, first:100){ nodes{ handle fields{ key value } } } }', {'t': t['type']})
    h = [x['handle'] for x in o['metaobjects']['nodes'] if R.search(json.dumps(x, ensure_ascii=False))]
    if h: print('METAOBJETS', t['type'], h)
print('fin')
