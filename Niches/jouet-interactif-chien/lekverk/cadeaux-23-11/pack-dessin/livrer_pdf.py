"""Pack de dessin = produit NUMÉRIQUE (Raji, 23/11) : le client le reçoit par e-mail dès la commande.
  1. met Pack-de-dessin-Tildane.pdf dans Contenu > Fichiers de la boutique (lien cdn.shopify.com) ;
  2. passe la variante du cadeau « tildane-cadeau-pack-dessin » en NON EXPÉDIÉE (requiresShipping false) ;
  3. réécrit sa description (PDF à imprimer, envoyé par e-mail).
Le bouton de téléchargement vit dans le modèle d'e-mail « Confirmation de commande » (pas d'API : collé dans l'admin,
voir email-confirmation-bloc.liquid). Idempotent. Écrit l'URL du PDF dans pdf.json.
    python -I -X utf8 lekverk/cadeaux-23-11/pack-dessin/livrer_pdf.py      (depuis jouet-interactif-chien/)"""
import json, sys, time, urllib.request, uuid
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2]))
from gql import gql  # noqa: E402

PDF = ICI / 'Pack-de-dessin-Tildane.pdf'
NOM = 'Pack-de-dessin-Tildane.pdf'
HANDLE = 'tildane-cadeau-pack-dessin'
DESCRIPTION = ('<p>Pack de 10 coloriages à imprimer (PDF, format A4), offert dès 2 ardoises achetées. '
               'Ajouté automatiquement au panier et envoyé par e-mail avec la confirmation de commande : '
               'un clic sur « Télécharger le pack de dessin », puis on imprime autant de fois qu\'on veut.</p>')


def ok(r, cle):
    assert not r[cle].get('userErrors'), (cle, r[cle]['userErrors'])
    return r[cle]


def televerser():
    octets = PDF.read_bytes()
    t = ok(gql('mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }',
               {'i': [{'resource': 'FILE', 'filename': NOM, 'mimeType': 'application/pdf', 'httpMethod': 'POST', 'fileSize': str(len(octets))}]}),
           'stagedUploadsCreate')['stagedTargets'][0]
    limite = uuid.uuid4().hex
    corps = b''.join(f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode() for p in t['parameters'])
    corps += f'--{limite}\r\nContent-Disposition: form-data; name="file"; filename="{NOM}"\r\nContent-Type: application/pdf\r\n\r\n'.encode() + octets + f'\r\n--{limite}--\r\n'.encode()
    urllib.request.urlopen(urllib.request.Request(t['url'], data=corps, headers={'Content-Type': f'multipart/form-data; boundary={limite}'}), timeout=300).read()
    f = ok(gql('mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{ field message } } }',
               {'f': [{'originalSource': t['resourceUrl'], 'contentType': 'FILE', 'filename': NOM, 'alt': 'Pack de dessin Tildane (10 coloriages A4)'}]}),
           'fileCreate')['files'][0]
    return f['id']


def url_du_fichier():
    """Le fichier déjà en ligne (même nom), sinon on le téléverse. Attend qu'il soit prêt."""
    q = gql('query($q:String!){ files(first:5, query:$q){ nodes{ id fileStatus ... on GenericFile{ url } } } }', {'q': f'filename:{NOM}'})['files']['nodes']
    fid = q[0]['id'] if q else televerser()
    for _ in range(60):
        n = gql('query($id:ID!){ node(id:$id){ ... on GenericFile{ fileStatus url } } }', {'id': fid})['node']
        if n['fileStatus'] == 'READY' and n['url']:
            return fid, n['url']
        assert n['fileStatus'] != 'FAILED', n
        time.sleep(2)
    raise TimeoutError(fid)


assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com', 'mauvaise boutique'
fid, url = url_du_fichier()
print('PDF :', url)

p = gql('query($h:String!){ productByHandle(handle:$h){ id variants(first:1){ nodes{ id inventoryItem{ requiresShipping } } } } }', {'h': HANDLE})['productByHandle']
v = p['variants']['nodes'][0]
ok(gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ productVariants{ id } userErrors{ field message } } }',
       {'p': p['id'], 'v': [{'id': v['id'], 'inventoryItem': {'requiresShipping': False}}]}), 'productVariantsBulkUpdate')
ok(gql('mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ id } userErrors{ field message } } }',
       {'p': {'id': p['id'], 'descriptionHtml': DESCRIPTION}}), 'productUpdate')
apres = gql('query($h:String!){ productByHandle(handle:$h){ legacyResourceId variants(first:1){ nodes{ inventoryItem{ requiresShipping } } } } }', {'h': HANDLE})['productByHandle']
print('expédié avant :', v['inventoryItem']['requiresShipping'], '-> après :', apres['variants']['nodes'][0]['inventoryItem']['requiresShipping'])
(ICI / 'pdf.json').write_text(json.dumps({'fichier': fid, 'url': url, 'produit_id': int(apres['legacyResourceId'])}, indent=2), encoding='utf-8')
