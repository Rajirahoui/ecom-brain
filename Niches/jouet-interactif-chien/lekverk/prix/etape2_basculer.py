"""Étape 2 : bascule « prix barré -> remise automatique » (Raji 17/11), pour que le checkout affiche la même économie que la fiche.
Avant : 7 feutres 39,90 (barré 53,20) · 14 feutres 43,90 (barré 57,20) · remises auto « 2 ardoises » -8,90 et « 3 ardoises » -21,80
(remises PRODUIT, non cumulables).
Après : 7 feutres 53,20 · 14 feutres 57,20, sans prix barré ;
  remise auto PRODUIT « Offre Black Friday » -13,30 € par ardoise (cumulable avec les remises de commande) ;
  « 2 ardoises » -8,90 et « 3 ardoises » -21,80 deviennent des remises de COMMANDE (cumulables avec les remises produit).
Prix payés identiques : 39,90 / 70,90 / 97,90 (et 43,90 / 78,90 / 109,90 avec 14 feutres) ; économies au checkout 13,30 / 35,50 / 61,70.
Fiche : paliers en remise fixe 13,30 / 35,50 / 61,70 sur le prix de base.
    python -I -X utf8 prix/etape2_basculer.py      (depuis lekverk/)"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
LEK = ICI.parent
sys.path.insert(0, str(LEK)); sys.path.insert(0, str(LEK.parent))
import theme_io as t  # noqa: E402
from gql import gql  # noqa: E402

PID = 'gid://shopify/Product/16237701071192'
V1, V2 = 'gid://shopify/ProductVariant/59120088023384', 'gid://shopify/ProductVariant/59120088056152'
B2, B3 = 'gid://shopify/DiscountAutomaticNode/2229846376792', 'gid://shopify/DiscountAutomaticNode/2229846409560'
T = '201778626904'
M = 'templates/product.ardoise-lumineuse.json'

def ok(r, cle):
    errs = r[cle].get('userErrors') or []
    assert not errs, (cle, errs)
    return r[cle]

# préparation du modèle de fiche (lu avant de toucher aux prix)
s = t.lire(T, [M])[M]
(ICI / 'sauvegarde' / 'templates').mkdir(parents=True, exist_ok=True)
(ICI / 'sauvegarde' / M).write_text(s, encoding='utf-8')
h, d = s[:s.find('{')], json.loads(s[s.find('{'):])
for k, fixe in (('b1', 13.3), ('b2', 35.5), ('b3', 61.7)):
    d['sections']['main']['blocks'][k]['settings']['remise_fixe'] = fixe
(ICI / 'a-envoyer' / 'templates').mkdir(parents=True, exist_ok=True)
(ICI / 'a-envoyer' / M).write_text(h + json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')

# 1. champ méta (lu par snippets/price pour les cartes produit)
ok(gql('mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ metafields{ key value } userErrors{ field message } } }',
       {'m': [{'ownerId': PID, 'namespace': 'custom', 'key': 'remise_unitaire', 'type': 'number_decimal', 'value': '13.3'}]}), 'metafieldsSet')
# 2. remise automatique produit -13,30 € par ardoise (créée d'abord ; elle vise le produit, cumulable avec les remises de commande)
A = ok(gql('mutation($d:DiscountAutomaticBasicInput!){ discountAutomaticBasicCreate(automaticBasicDiscount:$d){ automaticDiscountNode{ id } userErrors{ field message } } }',
           {'d': {'title': 'Offre Black Friday', 'startsAt': '2026-11-17T00:00:00Z',
                  'combinesWith': {'productDiscounts': False, 'orderDiscounts': True, 'shippingDiscounts': True},
                  'customerGets': {'value': {'discountAmount': {'amount': '13.30', 'appliesOnEachItem': True}}, 'items': {'products': {'productsToAdd': [PID]}}}}}),
       'discountAutomaticBasicCreate')['automaticDiscountNode']['id']
# 3. prix de base sans prix barré
ok(gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ productVariants{ id price compareAtPrice } userErrors{ field message } } }',
       {'p': PID, 'v': [{'id': V1, 'price': '53.20', 'compareAtPrice': None}, {'id': V2, 'price': '57.20', 'compareAtPrice': None}]}), 'productVariantsBulkUpdate')
# 4. remises des lots -> remises de commande cumulables avec la remise produit
for nid, montant in ((B2, '8.90'), (B3, '21.80')):
    ok(gql('mutation($id:ID!,$d:DiscountAutomaticBasicInput!){ discountAutomaticBasicUpdate(id:$id, automaticBasicDiscount:$d){ automaticDiscountNode{ id } userErrors{ field message } } }',
           {'id': nid, 'd': {'combinesWith': {'productDiscounts': True, 'orderDiscounts': False, 'shippingDiscounts': True},
                             'customerGets': {'value': {'discountAmount': {'amount': montant, 'appliesOnEachItem': False}}, 'items': {'all': True}}}}),
       'discountAutomaticBasicUpdate')
# 5. paliers de la fiche
t.pousser(T, str(ICI / 'a-envoyer'), [M])
(LEK / 'theme' / M).write_text((ICI / 'a-envoyer' / M).read_text(encoding='utf-8'), encoding='utf-8')
print('remise produit créée :', A)
