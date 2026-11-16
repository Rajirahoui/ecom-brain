"""Offre de l'ardoise « pareille que chez le concurrent » (Raji, 16/11) : lekverk affiche 599 kr barré -> 449 kr (-25 %),
2x 1 198 -> 799 kr (-33 %), 3x 1 797 -> 1 099 kr (-39 %), sous « Black Month ». Chez Tildane, en euros :
  1x : 53,20 € barré -> 39,90 € (-25 %)   2x : 106,40 € -> 70,90 € (-33 %)   3x : 159,60 € -> 97,90 € (-39 %)
Ce script, idempotent :
  1. pose le prix comparé (compare_at) des deux variantes : 53,20 € (7 feutres) et 57,20 € (14 feutres, même écart que lekverk) ;
  2. crée ou met à jour 2 réductions automatiques RÉELLES au paiement, non cumulables (Shopify garde la meilleure) :
     « Offre Black Friday · 2 ardoises » = -8,90 € dès 2 ardoises (2 x 39,90 = 79,80 -> 70,90 €)
     « Offre Black Friday · 3 ardoises » = -21,80 € dès 3 ardoises (3 x 39,90 = 119,70 -> 97,90 €)
     Montants FIXES et non des % : Shopify arrondit un % article par article (-11,15 % donnait 70,92 €, 16/11).
     Ces montants doivent rester ÉGAUX aux « remise_fixe » des paliers dans contenu.py (la page calcule le même prix) ;
  3. met « 30 × 20 cm » dans la description du produit (Raji, 16/11).
Usage : python remise_lots.py [--verifier]   (--verifier : lecture seule + calcul d'un brouillon de commande)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gql import gql

PRODUIT = 'gid://shopify/Product/16237701071192'
COMPARE = {'7 feutres': '53.20', '14 feutres (+7 en plus)': '57.20'}
LOTS = [('Offre Black Friday · 2 ardoises', 2, '8.90'), ('Offre Black Friday · 3 ardoises', 3, '21.80')]
DESCRIPTION = [('[À VÉRIFIER : 30 × 20 cm ou 20 × 20 cm]', '30 × 20 cm'),
               ('Taille : [À VÉRIFIER] · Alimentation', 'Dimensions : 30 × 20 cm · Alimentation')]

def boutique():
    assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com', 'mauvaise boutique'

def produit():
    return gql('query($id:ID!){ product(id:$id){ title descriptionHtml variants(first:5){ nodes{ id title price compareAtPrice } } } }',
               {'id': PRODUIT})['product']

def reductions():
    d = gql('{ automaticDiscountNodes(first:50){ nodes{ id automaticDiscount{ __typename ... on DiscountAutomaticBasic{ title status '
            'minimumRequirement{ ... on DiscountMinimumQuantity{ greaterThanOrEqualToQuantity } } '
            'customerGets{ value{ ... on DiscountPercentage{ percentage } ... on DiscountAmount{ amount{ amount } appliesOnEachItem } } } } } } } }')
    return {n['automaticDiscount'].get('title'): n for n in d['automaticDiscountNodes']['nodes']}

def appliquer():
    boutique()
    p = produit()
    vs = [{'id': v['id'], 'compareAtPrice': COMPARE[v['title']]} for v in p['variants']['nodes'] if v['compareAtPrice'] != COMPARE[v['title']]]
    if vs:
        r = gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ '
                'productVariants{ title price compareAtPrice } userErrors{ field message } } }', {'p': PRODUIT, 'v': vs})['productVariantsBulkUpdate']
        assert not r['userErrors'], r['userErrors']
        print('prix comparés :', [(v['title'], v['price'], v['compareAtPrice']) for v in r['productVariants']])
    html = p['descriptionHtml']
    for a, b in DESCRIPTION: html = html.replace(a, b)
    if html != p['descriptionHtml']:
        r = gql('mutation($i:ProductUpdateInput!){ productUpdate(product:$i){ userErrors{ field message } } }',
                {'i': {'id': PRODUIT, 'descriptionHtml': html}})['productUpdate']
        assert not r['userErrors'], r['userErrors']
        print('description : 30 × 20 cm')
    existantes = reductions()
    for titre, qte, montant in LOTS:
        valeur = {'discountAmount': {'amount': montant, 'appliesOnEachItem': False}}
        entree = {'title': titre, 'combinesWith': {'productDiscounts': False, 'orderDiscounts': False, 'shippingDiscounts': True},
                  'minimumRequirement': {'quantity': {'greaterThanOrEqualToQuantity': str(qte)}},
                  'customerGets': {'value': valeur, 'items': {'products': {'productsToAdd': [PRODUIT]}}}}
        if titre in existantes:
            r = gql('mutation($id:ID!,$d:DiscountAutomaticBasicInput!){ discountAutomaticBasicUpdate(id:$id, automaticBasicDiscount:$d){ '
                    'automaticDiscountNode{ id } userErrors{ field message } } }',
                    {'id': existantes[titre]['id'], 'd': {k: v for k, v in entree.items() if k != 'customerGets'} | {'customerGets': {'value': valeur}}})['discountAutomaticBasicUpdate']
        else:
            entree['startsAt'] = '2026-11-16T00:00:00Z'
            r = gql('mutation($d:DiscountAutomaticBasicInput!){ discountAutomaticBasicCreate(automaticBasicDiscount:$d){ '
                    'automaticDiscountNode{ id } userErrors{ field message } } }', {'d': entree})['discountAutomaticBasicCreate']
        assert not r['userErrors'], (titre, r['userErrors'])
        print('réduction :', titre, r['automaticDiscountNode']['id'])

def verifier():
    boutique()
    p = produit()
    for v in p['variants']['nodes']: print(v['title'], v['price'], 'barré', v['compareAtPrice'])
    print('30 × 20 cm dans la description :', '30 × 20 cm' in p['descriptionHtml'])
    for t, n in reductions().items():
        if t and t.startswith('Offre Black Friday'): print(t, n['automaticDiscount'])
    v1 = p['variants']['nodes'][0]['id']
    for q in (1, 2, 3, 4):
        r = gql('mutation($i:DraftOrderInput!){ draftOrderCalculate(input:$i){ calculatedDraftOrder{ subtotalPriceSet{ shopMoney{ amount } } '
                'totalDiscountsSet{ shopMoney{ amount } } } userErrors{ message } } }',
                {'i': {'lineItems': [{'variantId': v1, 'quantity': q}], 'acceptAutomaticDiscounts': True}})['draftOrderCalculate']
        c = r['calculatedDraftOrder']
        print(f"{q} ardoise(s) : sous-total {c['subtotalPriceSet']['shopMoney']['amount']} €, réduction {c['totalDiscountsSet']['shopMoney']['amount']} €", r['userErrors'] or '')

if __name__ == '__main__':
    verifier() if '--verifier' in sys.argv else (appliquer(), verifier())
