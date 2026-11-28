"""28/11 (Raji) : « Black Friday » devient « Promo Noël » sur Tildane.
Thème publié : barre du haut (titre + date de fin 09/12 23:59, veille du « commandez avant le jeudi 10 décembre »),
bandeau de la fiche (masqué), titre et texte de l'offre. Remises automatiques : les 3 titres.
Originaux : avant/ (thème) et avant/_remises.json."""
import sys, os, json
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..'))
from gql import gql
THEME = json.load(open(os.path.join(ICI, 'avant', '_theme.json')))['id']
assert gql('{ themes(first:1, roles:[MAIN]) { nodes { id } } }')['themes']['nodes'][0]['id'] == THEME, 'le thème publié a changé'
CHANGES = {
  'sections/header-group.json': [('"titre": "Black Friday"', '"titre": "Promo Noël"'),
                                 ('"fin_date": "2026-11-27"', '"fin_date": "2026-12-09"')],
  'templates/product.ardoise-lumineuse.json': [('"titre": "BLACK FRIDAY"', '"titre": "PROMO NOËL"'),
      ('"offre_titre": "Offre Black Friday"', '"offre_titre": "Promo Noël"'),
      ('nos offres Black Friday.', 'nos promos de Noël.')],
}
fichiers = []
for nom, regles in CHANGES.items():
    live = gql('''query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f){ nodes{ body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }''',
               {'id': THEME, 'f': [nom]})['theme']['files']['nodes'][0]['body']['content']
    assert live == open(os.path.join(ICI, 'avant', nom)).read(), f'{nom} a bougé depuis la sauvegarde'
    for a, b in regles:
        assert live.count(a) == 1, (nom, a)
        live = live.replace(a, b)
    fichiers.append({'filename': nom, 'body': {'type': 'TEXT', 'value': live}})
r = gql('''mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$id, files:$f){
  upsertedThemeFiles{ filename } userErrors{ field message } } }''', {'id': THEME, 'f': fichiers})['themeFilesUpsert']
print('THEME', r)
TITRES = {'Offre Black Friday': 'Promo Noël', 'Offre Black Friday · 2 ardoises': 'Promo Noël · 2 ardoises',
          'Offre Black Friday · 3 ardoises': 'Promo Noël · 3 ardoises'}
for n in json.load(open(os.path.join(ICI, 'avant', '_remises.json')))['discountNodes']['nodes']:
    t = n['discount']['title']
    if t in TITRES:
        r = gql('''mutation($id:ID!,$d:DiscountAutomaticBasicInput!){ discountAutomaticBasicUpdate(id:$id, automaticBasicDiscount:$d){
          automaticDiscountNode{ automaticDiscount{ ... on DiscountAutomaticBasic{ title status endsAt } } } userErrors{ field message } } }''',
                {'id': n['id'], 'd': {'title': TITRES[t]}})['discountAutomaticBasicUpdate']
        print('REMISE', t, '->', r)
