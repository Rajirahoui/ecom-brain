"""Nouvelle offre des lots (Raji, 23/11, après comparaison avec Lumizou) : la 2e à 20 €.
7 feutres : 1x 39,90 (-25 %) · 2x 59,90 (-44 %) · 3x 79,90 (-50 %)   [avant : 70,90 / 97,90]
14 feutres : 43,90 · 67,90 · 91,90                                   [avant : 78,90 / 109,90]
Mécanique inchangée (voir prix/etape2_basculer.py) : prix de base 53,20 / 57,20, remise produit -13,30 €/ardoise,
remises de COMMANDE « 2 ardoises » -8,90 -> -19,90 et « 3 ardoises » -21,80 -> -39,80.
Paliers de la fiche (remise_fixe) : 13,3 / 35,5 / 61,7 -> 13,3 / 46,5 / 79,7, posés sur le thème publié ET sur le thème
« ship gate (22/11) » en attente (sinon le publier remettrait les anciens prix). Sauvegarde : prix-23-11/avant/.
    python -I -X utf8 prix-23-11/appliquer.py      (depuis lekverk/)"""
import json, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent)); sys.path.insert(0, str(ICI.parents[1]))
import theme_io as t  # noqa: E402
from gql import gql  # noqa: E402

B2, B3 = 'gid://shopify/DiscountAutomaticNode/2229846376792', 'gid://shopify/DiscountAutomaticNode/2229846409560'
THEMES = {'202288071000': 'pixel panier (21/11) MAIN', '202308747608': 'ship gate (22/11)'}
M = 'templates/product.ardoise-lumineuse.json'
FIXES = {'b1': 13.3, 'b2': 46.5, 'b3': 79.7}

assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com', 'mauvaise boutique'

nouveaux = {}
for tid, nom in THEMES.items():
    s = t.lire(tid, [M])[M]
    (ICI / 'avant' / tid / 'templates').mkdir(parents=True, exist_ok=True)
    (ICI / 'avant' / tid / M).write_text(s, encoding='utf-8')
    h, d = s[:s.find('{')], json.loads(s[s.find('{'):])
    for k, v in FIXES.items():
        d['sections']['main']['blocks'][k]['settings']['remise_fixe'] = v
    nouveaux[tid] = h + json.dumps(d, ensure_ascii=False, indent=2)

def ok(r, cle):
    assert not r[cle].get('userErrors'), (cle, r[cle]['userErrors'])

for nid, montant in ((B2, '19.90'), (B3, '39.80')):
    ok(gql('mutation($id:ID!,$d:DiscountAutomaticBasicInput!){ discountAutomaticBasicUpdate(id:$id, automaticBasicDiscount:$d){ '
           'automaticDiscountNode{ id } userErrors{ field message } } }',
           {'id': nid, 'd': {'customerGets': {'value': {'discountAmount': {'amount': montant, 'appliesOnEachItem': False}}, 'items': {'all': True}}}}),
       'discountAutomaticBasicUpdate')
    print('remise', nid.split('/')[-1], '->', montant)

for tid, contenu in nouveaux.items():
    r = gql('mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$id, files:$f){ '
            'upsertedThemeFiles{ filename } userErrors{ filename code message } } }',
            {'id': f'gid://shopify/OnlineStoreTheme/{tid}', 'f': [{'filename': M, 'body': {'type': 'TEXT', 'value': contenu}}]})['themeFilesUpsert']
    assert not r['userErrors'], r['userErrors']
    print('paliers', THEMES[tid], '->', FIXES)
