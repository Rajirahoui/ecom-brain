"""Met en ligne les slides 4 et 6 de la galerie v3 de l'ardoise (images_v3.py, 20/11) : notre femme A à la place de l'homme B.
Même mécanique que pousser_galerie_v2.py : chaque image REMPLACE le média de même rang sur la fiche (fileUpdate +
originalSource), avec un texte alternatif à jour. Les images v2 restent dans images/v2/produit/ (aucune suppression locale).
Usage : python pousser_galerie_v3.py g04 g06   (seulement les images validées par Raji)"""
import sys, time
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent)); sys.path.insert(0, str(ICI))  # ICI d'abord : ../creer_produit.py (site chien) crée un produit à l'import
from gql import gql
from creer_produit import televerser

PRODUIT = 'gid://shopify/Product/16237701071192'
PROD = ICI / 'images' / 'v3' / 'produit'
ALTS = {
    'g04': "Maman qui tient l'ardoise lumineuse allumée et les feutres de couleur",
    'g06': "Maman et son fils qui dessinent un ourson lumineux sur l'ardoise LED",
}

if __name__ == '__main__':
    assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com'
    cles = sys.argv[1:]
    assert cles and all(c in ALTS for c in cles), f'ids attendus parmi {list(ALTS)}'
    m = gql('query($id:ID!){ product(id:$id){ media(first:20){ nodes{ id alt } } } }', {'id': PRODUIT})['product']['media']['nodes']
    assert len(m) == 9, f'{len(m)} médias sur la fiche, 9 attendus : rangs incertains, arrêt'
    fichiers = []
    for c in cles:
        f = PROD / f'ardoise-lumineuse-{int(c[1:]):02d}.jpg'
        assert f.exists(), f
        fichiers.append({'id': m[int(c[1:]) - 1]['id'], 'originalSource': televerser(f), 'alt': ALTS[c]})
    r = gql('mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ files{ id fileStatus alt } userErrors{ field message code } } }',
            {'f': fichiers})['fileUpdate']
    assert not r['userErrors'], r['userErrors']
    for _ in range(20):  # le remplacement est asynchrone : attendre READY
        etats = gql('query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage{ id status alt image{ url } } } }',
                    {'ids': [f['id'] for f in fichiers]})['nodes']
        if all(e['status'] == 'READY' for e in etats): break
        time.sleep(3)
    for e in etats: print(e['id'].rsplit('/', 1)[-1], e['status'], e['alt'][:50], (e.get('image') or {}).get('url', '')[:100])
