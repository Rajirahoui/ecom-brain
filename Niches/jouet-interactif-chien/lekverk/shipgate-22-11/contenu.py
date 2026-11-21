"""SHIP GATE 22/11 — réponses de Raji appliquées au contenu Shopify (pages, politiques, fiche).
Réponses : BCE 1045.394.833 / TVA BE 1045.394.833 · âge 3 ans et plus · retours 30 jours · livraison 7 à 10 jours.
Non répondu (médiateur, prix barré, remises BF, corrections B, CE/EN71, n° de rue) : NE PAS TOUCHER.
python contenu.py          essai (aucune écriture)
python contenu.py ecrire   écrit en ligne puis relit"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from gql import gql

ECRIRE = len(sys.argv) > 1 and sys.argv[1] == 'ecrire'
ENTREPRISE = "<p>Numéro d'entreprise (BCE) : 1045.394.833 · Numéro de TVA : BE 1045.394.833</p>"
ENTREPRISE_E = ENTREPRISE.replace("'", '&#x27;')  # les politiques renvoient l'apostrophe en entité

PAGES = {  # handle -> [(ancien, nouveau)]
 'mentions-legales': [
  ('<a href="tel:+32467079575">0467079575</a></p>\n<p>Responsable publication',
   '<a href="tel:+32467079575">0467079575</a></p>\n' + ENTREPRISE + '\n<p>Responsable publication')],
 'contact': [
  ('Rue des Eburons, 4000 Liège, Belgique</p>', 'Rue des Eburons, 4000 Liège, Belgique</p>\n' + ENTREPRISE)],
 'conditions-generales-de-vente': [
  ('<p>Tildane</p>\n<p>Rue des Eburons, 4000 Liège, Belgique</p>',
   '<p>Tildane</p>\n<p>Rue des Eburons, 4000 Liège, Belgique</p>\n' + ENTREPRISE),
  ('Les produits sont livrés dans un délai moyen de 2 à 9 jours ouvrés',
   'Les produits sont livrés dans un délai de 7 à 10 jours'),
  ("Conformément aux dispositions légales en vigueur, le Client dispose d'un délai de quatorze jours à compter de la réception du Produit pour exercer son droit de rétractation auprès du Vendeur,",
   "Le Client dispose d'un délai de trente jours à compter de la réception du Produit pour exercer son droit de rétractation auprès du Vendeur (le délai légal de quatorze jours est porté à trente jours par le Vendeur),")],
 'conditions-de-service': [
  ('Nous livrons vos colis sous 2 à 9 jours ouvrés.', 'Nous livrons vos colis en 7 à 10 jours (expédition sous 2 jours comprise).'),
  ('<p>Adresse : Rue des Eburons, 4000 Liège, Belgique</p>', '<p>Adresse : Rue des Eburons, 4000 Liège, Belgique</p>\n' + ENTREPRISE)],
 'politique-d-expedition': [
  ("<p>Livraison : 2 à 4 jours après l'expédition</p>\n<p>Délai total : 2 à 6 jours</p>",
   "<p>Délai total de livraison : 7 à 10 jours après la commande</p>")],
}
POLITIQUES = {  # type -> [(ancien, nouveau)]
 'LEGAL_NOTICE': [
  ('<a href="tel:+32467079575">0467079575</a></p>\n<p>Responsable publication',
   '<a href="tel:+32467079575">0467079575</a></p>\n' + ENTREPRISE_E + '\n<p>Responsable publication')],
 'CONTACT_INFORMATION': [
  ('<p>Adresse : Rue des Eburons, 4000 Liège, Belgique</p>', '<p>Adresse : Rue des Eburons, 4000 Liège, Belgique</p>\n' + ENTREPRISE_E)],
 'TERMS_OF_SERVICE': [
  ('Nous livrons vos colis en 2 à 6 jours : expédition sous 2 jours, puis livraison en 2 à 4 jours.',
   'Nous livrons vos colis en 7 à 10 jours (expédition sous 2 jours comprise).'),
  ('<p>Adresse : Rue des Eburons, 4000 Liège, Belgique</p>', '<p>Adresse : Rue des Eburons, 4000 Liège, Belgique</p>\n' + ENTREPRISE_E)],
 'SHIPPING_POLICY': [
  ("<p>Livraison : 2 à 4 jours après l&#x27;expédition</p>\n<p>Délai total : 2 à 6 jours</p>",
   "<p>Délai total de livraison : 7 à 10 jours après la commande</p>")],
}
PRODUIT = ('ardoise-lumineuse-led', [
  ('Âge conseillé : [À VÉRIFIER sur la notice du fournisseur]', 'Âge conseillé : 3 ans et plus'),
  ('<p><strong>[À REMPLIR] Livraison et retours :</strong> délai réel, seuil éventuel de livraison offerte, droit de rétractation de 14 jours.</p>',
   '<p><strong>Livraison et retours :</strong> livraison gratuite et suivie en 7 à 10 jours ; retours gratuits sous 30 jours après réception.</p>')])

def remplacer(nom, texte, regles):
    for a, n in regles:
        c = texte.count(a)
        assert c == 1, f'{nom} : {c} occurrence(s) de {a[:70]!r}'
        texte = texte.replace(a, n)
    return texte

erreurs = []
pages = {p['handle']: p for p in gql('{ pages(first:50){ nodes{ id handle body } } }')['pages']['nodes']}
for h, regles in PAGES.items():
    try:
        nouveau = remplacer(h, pages[h]['body'], regles); print('OK page', h, len(regles), 'remplacement(s)')
        if ECRIRE:
            r = gql('mutation($id:ID!,$p:PageUpdateInput!){ pageUpdate(id:$id, page:$p){ page{ body } userErrors{ field message } } }', {'id': pages[h]['id'], 'p': {'body': nouveau}})['pageUpdate']
            assert not r['userErrors'], r['userErrors']; assert r['page']['body'] == nouveau, 'relecture différente'
            print('   écrit et relu')
    except AssertionError as e: erreurs.append(str(e)); print('ÉCHEC', e)
pols = {p['type']: p for p in gql('{ shop{ shopPolicies{ type body } } }')['shop']['shopPolicies']}
for t, regles in POLITIQUES.items():
    try:
        nouveau = remplacer(t, pols[t]['body'], regles); print('OK politique', t, len(regles), 'remplacement(s)')
        if ECRIRE:
            r = gql('mutation($p:ShopPolicyInput!){ shopPolicyUpdate(shopPolicy:$p){ shopPolicy{ body } userErrors{ field message } } }', {'p': {'type': t, 'body': nouveau}})['shopPolicyUpdate']
            assert not r['userErrors'], r['userErrors']
            print('   écrit ; relu contient les nouveaux textes :', all(n.replace("'", '&#x27;') in r['shopPolicy']['body'] or n in r['shopPolicy']['body'] for _, n in regles))
    except AssertionError as e: erreurs.append(str(e)); print('ÉCHEC', e)
h, regles = PRODUIT
p = gql('query($q:String!){ products(first:1, query:$q){ nodes{ id descriptionHtml } } }', {'q': f'handle:{h}'})['products']['nodes'][0]
try:
    nouveau = remplacer(h, p['descriptionHtml'], regles); print('OK produit', h, len(regles), 'remplacement(s)')
    if ECRIRE:
        r = gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ descriptionHtml } userErrors{ field message } } }', {'p': {'id': p['id'], 'descriptionHtml': nouveau}})['productUpdate']
        assert not r['userErrors'], r['userErrors']
        print('   écrit ; relu contient les nouveaux textes :', all(n in r['product']['descriptionHtml'] for _, n in regles))
except AssertionError as e: erreurs.append(str(e)); print('ÉCHEC', e)
print('ERREURS :', erreurs or 'aucune')
