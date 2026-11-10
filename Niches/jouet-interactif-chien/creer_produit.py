"""Crée le produit « Jouet de stimulation interactif » sur Tildane, en BROUILLON :
2 variantes (Pack de 2 : 39 € barré 78 € · Pack de 4 : 59 € barré 156 €), 4 images de galerie.
Usage : python3 creer_produit.py <dossier_images>   (tdl-galerie-1.jpg … tdl-galerie-4.jpg)"""
import sys, os, uuid, urllib.request
from pathlib import Path
from gql import gql

IMG = Path(sys.argv[1])
FICHIERS = [('tdl-galerie-1.jpg', 'Jouet interactif pour chien, balle rouge à corde, avec un cavapoo noir'),
            ('tdl-galerie-2.jpg', 'Caniche noir qui joue avec la balle interactive'),
            ('tdl-galerie-3.jpg', 'Teckel à poil long crème qui renifle la balle allumée'),
            ('tdl-galerie-4.jpg', 'La balle interactive sur parquet, tapis fin, tapis épais et carrelage')]

def televerser(chemin):
    data = chemin.read_bytes()
    t = gql('''mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ field message } } }''',
            {'i': [{'filename': chemin.name, 'mimeType': 'image/jpeg', 'resource': 'IMAGE', 'httpMethod': 'POST', 'fileSize': str(len(data))}]})['stagedUploadsCreate']
    assert not t['userErrors'], t['userErrors']
    cible = t['stagedTargets'][0]
    bord = uuid.uuid4().hex
    corps = b''
    for p in cible['parameters']:
        corps += f'--{bord}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
    corps += f'--{bord}\r\nContent-Disposition: form-data; name="file"; filename="{chemin.name}"\r\nContent-Type: image/jpeg\r\n\r\n'.encode() + data + f'\r\n--{bord}--\r\n'.encode()
    r = urllib.request.urlopen(urllib.request.Request(cible['url'], data=corps, method='POST', headers={'Content-Type': f'multipart/form-data; boundary={bord}'}), timeout=120)
    assert r.status in (200, 201, 204), r.status
    return cible['resourceUrl']

fichiers = [{'originalSource': televerser(IMG / f), 'alt': alt, 'contentType': 'IMAGE'} for f, alt in FICHIERS]
print('images téléversées :', len(fichiers))

def variante(nom, prix, barre):
    return {'optionValues': [{'optionName': 'Pack', 'name': nom}], 'price': prix, 'compareAtPrice': barre,
            'inventoryPolicy': 'CONTINUE', 'inventoryItem': {'tracked': False, 'requiresShipping': True}}

r = gql('''mutation($input: ProductSetInput!){ productSet(synchronous: true, input: $input){ product{ id handle status variants(first:5){ nodes{ id title price compareAtPrice } } media(first:10){ nodes{ id status } } } userErrors{ field message } } }''',
        {'input': {
            'title': 'Jouet de stimulation interactif',
            'handle': 'jouet-de-stimulation-interactif',
            'status': 'DRAFT',
            'vendor': 'Tildane',
            'productType': 'Jouet pour chien',
            'descriptionHtml': '',
            'productOptions': [{'name': 'Pack', 'values': [{'name': 'Pack de 2'}, {'name': 'Pack de 4'}]}],
            'variants': [variante('Pack de 2', '39.00', '78.00'), variante('Pack de 4', '59.00', '156.00')],
            'files': fichiers,
        }})['productSet']
assert not r['userErrors'], r['userErrors']
p = r['product']; print(p['id'], p['handle'], p['status'])
for v in p['variants']['nodes']: print(' ', v['title'], v['price'], v['compareAtPrice'])

# publication sur la Boutique en ligne (reste invisible tant que le statut est BROUILLON)
pubs = gql('{ publications(first:20){ nodes{ id name } } }')['publications']['nodes']
en_ligne = [x['id'] for x in pubs if x['name'] in ('Online Store', 'Boutique en ligne')]
if en_ligne:
    e = gql('mutation($id:ID!,$in:[PublicationInput!]!){ publishablePublish(id:$id, input:$in){ userErrors{ message } } }',
            {'id': p['id'], 'in': [{'publicationId': en_ligne[0]}]})['publishablePublish']['userErrors']
    print('canal Boutique en ligne :', e or 'ok')
