"""Produit « 7 feutres » (Raji, 02/12) : quand le client coche « +7 feutres » sur la fiche, le panier ajoute ce produit
en ligne séparée, avec sa photo, au lieu de passer une ardoise en variante « 14 feutres (+7 en plus) ».
Prix 4,00 € = écart entre les deux variantes de l'ardoise (57,20 - 53,20) : le total payé ne change pas.
Produit NON RÉPERTORIÉ (UNLISTED), publié sur la seule boutique en ligne (pas Facebook & Instagram, pas Google),
tag « tdn-feutres » (lu par le thème), stock non suivi, expédié. Idempotent : retrouve le produit par son handle.
    python3 creer_feutres.py              crée ou remet à jour le produit
    python3 creer_feutres.py image <png>  remplace la photo du produit"""
import json, sys, urllib.request, uuid
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1]))
from gql import gql  # noqa: E402

BOUTIQUE_EN_LIGNE = 'gid://shopify/Publication/345325666648'
HANDLE, TITRE, PRIX = 'tildane-7-feutres', '7 feutres', '4.00'
TEXTE = "7 feutres effaçables en plus pour l'ardoise lumineuse : jaune, orange, rouge, rose, violet, bleu et vert."


def ok(r, cle):
    assert not r[cle].get('userErrors') and not r[cle].get('mediaUserErrors'), (cle, r[cle])
    return r[cle]


def televerser(chemin):
    octets = Path(chemin).read_bytes()
    nom, mime = Path(chemin).name, 'image/png' if chemin.endswith('.png') else 'image/jpeg'
    c = gql('mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }',
            {'i': [{'resource': 'IMAGE', 'filename': nom, 'mimeType': mime, 'httpMethod': 'POST', 'fileSize': str(len(octets))}]})['stagedUploadsCreate']
    assert not c['userErrors'], c['userErrors']
    t = c['stagedTargets'][0]
    limite = uuid.uuid4().hex
    corps = b''
    for p in t['parameters']:
        corps += f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
    corps += f'--{limite}\r\nContent-Disposition: form-data; name="file"; filename="{nom}"\r\nContent-Type: {mime}\r\n\r\n'.encode() + octets + f'\r\n--{limite}--\r\n'.encode()
    urllib.request.urlopen(urllib.request.Request(t['url'], data=corps, headers={'Content-Type': f'multipart/form-data; boundary={limite}'}), timeout=120).read()
    return t['resourceUrl']


def produit():
    return gql('query($h:String!){ productByHandle(handle:$h){ id status media(first:10){ nodes{ id } } variants(first:1){ nodes{ id legacyResourceId price } } } }', {'h': HANDLE})['productByHandle']


assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com', 'mauvaise boutique'

if len(sys.argv) > 2 and sys.argv[1] == 'image':
    p = produit()
    assert p, 'produit absent : lancer sans argument d\'abord'
    url = televerser(sys.argv[2])
    anciens = [m['id'] for m in p['media']['nodes']]
    ok(gql('mutation($p:ID!,$m:[CreateMediaInput!]!){ productCreateMedia(productId:$p, media:$m){ media{ id } mediaUserErrors{ field message } } }',
           {'p': p['id'], 'm': [{'originalSource': url, 'mediaContentType': 'IMAGE', 'alt': TITRE}]}), 'productCreateMedia')
    if anciens:
        ok(gql('mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds mediaUserErrors{ field message } } }',
               {'p': p['id'], 'm': anciens}), 'productDeleteMedia')
    print('photo posée', url, '| anciennes retirées :', len(anciens))
    sys.exit()

p = produit()
if not p:
    p = ok(gql('mutation($p:ProductCreateInput!){ productCreate(product:$p){ product{ id status media(first:10){ nodes{ id } } variants(first:1){ nodes{ id legacyResourceId price } } } userErrors{ field message } } }',
               {'p': {'title': TITRE, 'handle': HANDLE, 'status': 'UNLISTED', 'vendor': 'Tildane', 'productType': 'Accessoire',
                      'tags': ['tdn-feutres'], 'descriptionHtml': f'<p>{TEXTE}</p>'}}), 'productCreate')['product']
    print('créé', HANDLE)
v = p['variants']['nodes'][0]
ok(gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ productVariants{ id price } userErrors{ field message } } }',
       {'p': p['id'], 'v': [{'id': v['id'], 'price': PRIX, 'compareAtPrice': None, 'taxable': True,
                             'inventoryItem': {'tracked': False, 'requiresShipping': True}}]}), 'productVariantsBulkUpdate')
ok(gql('mutation($id:ID!,$i:[PublicationInput!]!){ publishablePublish(id:$id, input:$i){ userErrors{ field message } } }',
       {'id': p['id'], 'i': [{'publicationId': BOUTIQUE_EN_LIGNE}]}), 'publishablePublish')
res = {'produit': p['id'], 'variante': int(v['legacyResourceId']), 'prix': PRIX}
(ICI / 'feutres.json').write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding='utf-8')
print(res)
