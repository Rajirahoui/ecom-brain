"""Remises de lot déclenchées par le MONTANT du panier, plus par le nombre d'articles (23/11) : les cadeaux à 0 €
comptent comme des articles. Avec « dès 2 articles », 1 ardoise + 2 cadeaux déclenchait la remise de 2 ardoises.
Seuils choisis pour séparer 1 / 2 / 3 ardoises que Shopify compte le sous-total avant OU après la remise produit
(-13,30 €/ardoise), en 7 comme en 14 feutres :
  1 ardoise : 53,20-57,20 (39,90-43,90 après)  <  70,00  <=  2 ardoises : 106,40-114,40 (79,80-87,80 après)
  2 ardoises max 114,40 (87,80 après)          < 115,00  <=  3 ardoises : 159,60+ (119,70+ après)
Montants inchangés : « 2 ardoises » -19,90 €, « 3 ardoises » -39,80 €.
    python -I -X utf8 cadeaux-23-11/remises_par_montant.py      (depuis lekverk/)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from gql import gql  # noqa: E402

assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com'
for nid, seuil in (('gid://shopify/DiscountAutomaticNode/2229846376792', '70.00'), ('gid://shopify/DiscountAutomaticNode/2229846409560', '115.00')):
    r = gql('mutation($id:ID!,$d:DiscountAutomaticBasicInput!){ discountAutomaticBasicUpdate(id:$id, automaticBasicDiscount:$d){ automaticDiscountNode{ id } userErrors{ field message } } }',
            {'id': nid, 'd': {'minimumRequirement': {'quantity': {'greaterThanOrEqualToQuantity': None}, 'subtotal': {'greaterThanOrEqualToSubtotal': seuil}}}})['discountAutomaticBasicUpdate']
    assert not r['userErrors'], r['userErrors']
    print(nid.split('/')[-1], 'dès', seuil, '€')
