"""Met en ligne la galerie v2 de l'ardoise (images_v2.py, 16/11) : chaque image validée REMPLACE l'image de même rang
sur la fiche (fileUpdate + originalSource : même média, même place dans la galerie), avec un texte alternatif à jour.
L'accueil (collage du hero) prend la nouvelle slide 3 en tdn-g03.jpg (760 px) : plus de fille sur l'accueil.
Les images v1 restent dans images/produit/ (aucune suppression locale).
Usage : python pousser_galerie_v2.py g02 g03 ...   (seulement les images contrôlées)"""
import sys, time
from pathlib import Path
from PIL import Image
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent)); sys.path.insert(0, str(ICI))  # ICI d'abord : ../creer_produit.py (site chien) crée un produit à l'import
from gql import gql
from creer_produit import televerser
import theme_io

PRODUIT, THEME_ID = 'gid://shopify/Product/16237701071192', '201778626904'
PROD = ICI / 'images' / 'v2' / 'produit'
ALTS = {
    'g02': "Petit garçon qui dessine sur l'ardoise lumineuse, avec les avantages : créativité, réutilisable, sans écran, 12 feutres",
    'g03': "Petit garçon qui dessine un chat lumineux sur l'ardoise LED dans la cuisine",
    'g04': "Papa qui tient l'ardoise lumineuse allumée et les feutres de couleur",
    'g05': "Petit garçon qui dessine un dinosaure vert lumineux sur l'ardoise posée à plat",
    'g06': "Papa et son fils qui dessinent un ourson lumineux sur l'ardoise LED",
    'g07': "Contenu de la boîte : ardoise sur son support, chiffon, câble USB et 12 feutres",
    'g08': "Ardoise lumineuse vue de dessus avec un dessin « Joyeux Noël »",
    'g09': "Ardoise lumineuse utilisée comme planning de la semaine",
}

def medias():
    return gql('query($id:ID!){ product(id:$id){ media(first:20){ nodes{ id alt } } } }', {'id': PRODUIT})['product']['media']['nodes']

if __name__ == '__main__':
    assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com'
    cles = sys.argv[1:]
    assert cles and all(c in ALTS for c in cles), f'ids attendus parmi {list(ALTS)}'
    m = medias()
    assert len(m) == 9, f'{len(m)} médias sur la fiche, 9 attendus : rangs incertains, arrêt'
    fichiers = []
    for c in cles:
        f = PROD / f'ardoise-lumineuse-{int(c[1:]):02d}.jpg'
        assert f.exists(), f
        fichiers.append({'id': m[int(c[1:]) - 1]['id'], 'originalSource': televerser(f), 'alt': ALTS[c]})
    r = gql('mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ files{ id fileStatus alt } userErrors{ field message code } } }',
            {'f': fichiers})['fileUpdate']
    assert not r['userErrors'], r['userErrors']
    for x in r['files']: print('média', x['id'].rsplit('/', 1)[-1], x['fileStatus'], x['alt'][:50])
    if 'g03' in cles:  # accueil : collage du hero
        Image.open(PROD / 'ardoise-lumineuse-03.jpg').convert('RGB').resize((760, 760), Image.LANCZOS).save(
            ICI / 'theme' / 'assets' / 'tdn-g03.jpg', quality=85, optimize=True, progressive=True)
        theme_io.pousser(THEME_ID, ICI / 'theme', ['assets/tdn-g03.jpg'])
    for _ in range(20):  # le remplacement est asynchrone : attendre READY
        etats = gql('query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage{ id status image{ url } } } }',
                    {'ids': [f['id'] for f in fichiers]})['nodes']
        if all(e['status'] == 'READY' for e in etats): break
        time.sleep(3)
    for e in etats: print(e['id'].rsplit('/', 1)[-1], e['status'], (e.get('image') or {}).get('url', '')[:110])
