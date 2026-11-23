"""Images des cadeaux (Raji 23/11, générées par Codex) : images-ia/<nom>.png ->
  1. assets/tdn-cadeau-<nom>.webp (240 px, tuiles de la fiche) sur le thème indiqué (jamais le thème publié) ;
  2. image unique des 3 produits cadeaux (panier et paiement), l'ancienne image dessinée est remplacée.
    python -I -X utf8 cadeaux-23-11/poser_images.py <theme_id>      (depuis lekverk/)"""
import io, sys, urllib.request, uuid
from pathlib import Path
from PIL import Image

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent)); sys.path.insert(0, str(ICI.parents[1]))
import theme_io as t  # noqa: E402
from gql import gql  # noqa: E402


def televerser(nom, octets, mime='image/jpeg'):
    c = gql('mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }',
            {'i': [{'resource': 'IMAGE', 'filename': nom, 'mimeType': mime, 'httpMethod': 'POST', 'fileSize': str(len(octets))}]})['stagedUploadsCreate']
    assert not c['userErrors'], c['userErrors']
    cible = c['stagedTargets'][0]
    limite = uuid.uuid4().hex
    sep = bytes([13, 10])
    morceaux = []
    for x in cible['parameters']:
        morceaux += [f'--{limite}'.encode(), f'Content-Disposition: form-data; name="{x["name"]}"'.encode(), b'', x['value'].encode()]
    morceaux += [f'--{limite}'.encode(), f'Content-Disposition: form-data; name="file"; filename="{nom}"'.encode(), f'Content-Type: {mime}'.encode(), b'', octets, f'--{limite}--'.encode(), b'']
    corps = sep.join(morceaux)
    urllib.request.urlopen(urllib.request.Request(cible['url'], data=corps, headers={'Content-Type': f'multipart/form-data; boundary={limite}'}), timeout=120).read()
    return cible['resourceUrl']

NOMS = ['livraison', 'pochette', 'dessin', 'mystere']
PRODUITS = {'pochette': 'tildane-cadeau-pochette', 'dessin': 'tildane-cadeau-pack-dessin', 'mystere': 'tildane-cadeau-mystere'}
TITRES = {'pochette': 'Pochette de rangement offerte', 'dessin': 'Pack de dessins à colorier offert', 'mystere': 'Cadeau mystère offert'}
theme = sys.argv[1]

(ICI / 'build' / 'assets').mkdir(parents=True, exist_ok=True)
assets = []
for n in NOMS:
    im = Image.open(ICI / 'images-ia' / f'{n}.png').convert('RGB')
    c = min(im.size); im = im.crop(((im.width - c) // 2, (im.height - c) // 2, (im.width + c) // 2, (im.height + c) // 2))
    im.resize((240, 240), Image.LANCZOS).save(ICI / 'build' / 'assets' / f'tdn-cadeau-{n}.webp', 'WEBP', quality=86)
    assets.append(f'assets/tdn-cadeau-{n}.webp')
t.pousser(theme, str(ICI / 'build'), assets)

for n, handle in PRODUITS.items():
    p = gql('query($h:String!){ productByHandle(handle:$h){ id media(first:10){ nodes{ id } } } }', {'h': handle})['productByHandle']
    im = Image.open(ICI / 'images-ia' / f'{n}.png').convert('RGB')
    b = io.BytesIO(); im.save(b, 'JPEG', quality=88)
    url = televerser(f'{handle}.jpg', b.getvalue())
    r = gql('mutation($p:ID!,$m:[CreateMediaInput!]!){ productCreateMedia(productId:$p, media:$m){ media{ id } mediaUserErrors{ field message } } }',
            {'p': p['id'], 'm': [{'originalSource': url, 'mediaContentType': 'IMAGE', 'alt': TITRES[n]}]})['productCreateMedia']
    assert not r['mediaUserErrors'], r['mediaUserErrors']
    anciens = [m['id'] for m in p['media']['nodes']]
    if anciens:
        d = gql('mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){ deletedMediaIds mediaUserErrors{ message } } }',
                {'p': p['id'], 'm': anciens})['productDeleteMedia']
        assert not d['mediaUserErrors'], d['mediaUserErrors']
    print(handle, 'image remplacée')
