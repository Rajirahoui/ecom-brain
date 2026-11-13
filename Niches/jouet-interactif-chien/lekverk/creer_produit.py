"""Crée « Ardoise lumineuse LED + 12 feutres » sur Tildane, en BROUILLON (clone lekverk du 13/11).
Mêmes options que la fiche source (« Antall » : 7 penner / 14 penner (+7 ekstra)), prix PROVISOIRES (Raji les fixe),
aucun prix barré. 9 images dans l'ordre de la galerie source. Template du thème : product.ardoise-lumineuse.
Refuse de recréer le produit s'il existe déjà (correction = mise à jour, jamais de doublon).
Usage : python creer_produit.py"""
import sys, uuid, urllib.request
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent))
from gql import gql

HANDLE = 'ardoise-lumineuse-led-12-feutres'
IMAGES = ICI / 'images' / 'produit'
ALTS = ["Ardoise lumineuse LED avec un paysage de montagne dessiné, 12 feutres et un chiffon",
        "Fillette qui dessine sur l'ardoise lumineuse, avec les avantages : créativité, réutilisable, sans écran, 12 feutres",
        "Fillette qui dessine un chat lumineux sur l'ardoise LED dans la cuisine",
        "Maman qui tient l'ardoise lumineuse allumée et les feutres de couleur",
        "Garçon qui dessine un dinosaure vert lumineux sur l'ardoise posée à plat",
        "Mère et fille qui dessinent un ourson lumineux sur l'ardoise LED",
        "Contenu de la boîte : ardoise sur son support, chiffon, câble USB et 12 feutres",
        "Ardoise lumineuse vue de dessus avec un dessin « Joyeux Noël »",
        "Ardoise lumineuse utilisée comme planning de la semaine"]

DESCRIPTION = """<p><strong>Le dessin s'illumine. Demain, on en dessine un autre.</strong> L'ardoise lumineuse est une plaque d'acrylique transparente éclairée par des LED sur sa tranche. Tout ce que l'enfant dessine ou écrit avec les feutres fournis se met à briller quand la lumière s'allume, puis s'efface avec un chiffon quand vient l'idée suivante.</p>
<h3>Comment ça marche</h3>
<p>La lumière entre par le bas de la plaque et reste piégée dans l'acrylique. Là où la plaque est vierge, elle passe tout droit. Là où il y a du feutre, elle rencontre la couleur et se diffuse : le trait s'allume. C'est pour cela qu'un simple trait ressemble à un néon, et que l'ardoise est presque invisible quand elle est vide.</p>
<h3>Ce que l'enfant en fait</h3>
<ul>
<li><strong>Il dessine et efface, encore et encore.</strong> Pas de feuilles qui manquent, pas de « c'est raté » : une erreur s'efface en deux secondes.</li>
<li><strong>Il écrit des petits mots.</strong> « Bonne nuit », « N'oublie pas ton sac de sport », le programme du jour : une veilleuse qui parle.</li>
<li><strong>Il joue avec la lumière et les couleurs.</strong> Quelle couleur brille le plus ? Que se passe-t-il quand on superpose deux couleurs ? Pourquoi le crayon à papier ne brille-t-il pas ?</li>
<li><strong>Il s'entraîne aux lettres et aux chiffres</strong>, sur une ardoise un peu plus amusante que le papier.</li>
</ul>
<h3>Ce qu'il y découvre</h3>
<ul>
<li><strong>La lumière et les couleurs.</strong> Pourquoi le trait brille-t-il ? Pourquoi certaines couleurs ressortent-elles plus que d'autres ? De l'optique, découverte avec les mains.</li>
<li><strong>Préparer son dessin.</strong> La place est limitée : l'enfant apprend à réfléchir avant de dessiner, et que recommencer, ce n'est pas grave.</li>
<li><strong>La main et l'écriture.</strong> Une surface large et lisse, des feutres bien épais : les lettres soignées se voient, et les lettres nettes brillent.</li>
<li><strong>S'exprimer sans écran.</strong> Ce qui brille ici, c'est l'enfant qui l'a créé.</li>
</ul>
<h3>Selon l'âge</h3>
<ul>
<li><strong>3-5 ans :</strong> dessin libre, couleurs et formes. Un adulte allume la lumière : la réaction vaut le coup.</li>
<li><strong>6-8 ans :</strong> lettres, mots, petits messages, bandes dessinées. Une veilleuse avec son propre dessin.</li>
<li><strong>9-12 ans :</strong> dessins détaillés, lettrage, plannings. Expériences de couleurs, lumière allumée puis éteinte.</li>
</ul>
<h3>Dans la boîte</h3>
<ul>
<li>1 ardoise lumineuse en acrylique, [À VÉRIFIER : 30 × 20 cm ou 20 × 20 cm], avec barre LED dans le socle</li>
<li>1 support réglable</li>
<li>12 feutres de couleur pour ardoise lumineuse, effaçables à sec [À VÉRIFIER : 7 ou 12 selon le fournisseur]</li>
<li>1 chiffon microfibre</li>
<li>1 câble USB (chargeur USB, batterie externe ou ordinateur)</li>
</ul>
<h3>Caractéristiques</h3>
<ul>
<li>Âge conseillé : [À VÉRIFIER sur la notice du fournisseur]</li>
<li>Taille : [À VÉRIFIER] · Alimentation : USB, 5 V</li>
<li>Matières : acrylique, ABS [À VÉRIFIER]</li>
<li>Marquage CE et norme EN71 : [À VÉRIFIER, certificats du fournisseur à obtenir avant toute vente]</li>
</ul>
<p><strong>[À REMPLIR] Livraison et retours :</strong> délai réel, seuil éventuel de livraison offerte, droit de rétractation de 14 jours.</p>"""

def televerser(chemin):
    data = chemin.read_bytes()
    t = gql('''mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ field message } } }''',
            {'i': [{'filename': chemin.name, 'mimeType': 'image/jpeg', 'resource': 'IMAGE', 'httpMethod': 'POST', 'fileSize': str(len(data))}]})['stagedUploadsCreate']
    assert not t['userErrors'], t['userErrors']
    cible = t['stagedTargets'][0]; bord = uuid.uuid4().hex; corps = b''
    for p in cible['parameters']:
        corps += f'--{bord}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
    corps += f'--{bord}\r\nContent-Disposition: form-data; name="file"; filename="{chemin.name}"\r\nContent-Type: image/jpeg\r\n\r\n'.encode() + data + f'\r\n--{bord}--\r\n'.encode()
    r = urllib.request.urlopen(urllib.request.Request(cible['url'], data=corps, method='POST', headers={'Content-Type': f'multipart/form-data; boundary={bord}'}), timeout=120)
    assert r.status in (200, 201, 204), r.status
    return cible['resourceUrl']

if __name__ == '__main__':
    assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com'
    deja = gql('query($q:String!){ products(first:1, query:$q){ nodes{ id status } } }', {'q': f'handle:{HANDLE}'})['products']['nodes']
    assert not deja, f'le produit existe déjà : {deja}'
    fichiers = [{'originalSource': televerser(IMAGES / f'ardoise-lumineuse-{i:02d}.jpg'), 'alt': alt, 'contentType': 'IMAGE'} for i, alt in enumerate(ALTS, 1)]
    print('images téléversées :', len(fichiers))
    def variante(nom, prix):
        return {'optionValues': [{'optionName': 'Nombre de feutres', 'name': nom}], 'price': prix,
                'inventoryPolicy': 'CONTINUE', 'inventoryItem': {'tracked': False, 'requiresShipping': True}}
    r = gql('''mutation($input: ProductSetInput!){ productSet(synchronous: true, input: $input){ product{ id handle status templateSuffix variants(first:5){ nodes{ id title price compareAtPrice } } media(first:12){ nodes{ id status alt } } } userErrors{ field message } } }''',
            {'input': {
                'title': 'Ardoise lumineuse LED + 12 feutres', 'handle': HANDLE, 'status': 'DRAFT', 'vendor': 'Tildane',
                'productType': 'Jouet créatif', 'templateSuffix': 'ardoise-lumineuse', 'descriptionHtml': DESCRIPTION,
                'tags': ['base-lekverk', 'prix-provisoire'],
                'productOptions': [{'name': 'Nombre de feutres', 'values': [{'name': '7 feutres'}, {'name': '14 feutres (+7 en plus)'}]}],
                'variants': [variante('7 feutres', '39.90'), variante('14 feutres (+7 en plus)', '43.90')],
                'files': fichiers}})['productSet']
    assert not r['userErrors'], r['userErrors']
    p = r['product']; print(p['id'], p['handle'], p['status'], p['templateSuffix'])
    for v in p['variants']['nodes']: print(' ', v['title'], v['price'], v['compareAtPrice'])
    pubs = gql('{ publications(first:20){ nodes{ id name } } }')['publications']['nodes']
    en_ligne = [x['id'] for x in pubs if x['name'] in ('Online Store', 'Boutique en ligne')]
    if en_ligne:  # nécessaire à l'aperçu ; le produit reste invisible tant qu'il est en BROUILLON
        e = gql('mutation($id:ID!,$in:[PublicationInput!]!){ publishablePublish(id:$id, input:$in){ userErrors{ message } } }',
                {'id': p['id'], 'in': [{'publicationId': en_ligne[0]}]})['publishablePublish']['userErrors']
        print('canal Boutique en ligne :', e or 'ok')
