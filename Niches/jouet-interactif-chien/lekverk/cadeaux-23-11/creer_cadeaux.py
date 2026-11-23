"""Cadeaux offerts par palier (Raji, 23/11, sur le modèle de Lumizou) : 3 produits à 0 € que le panier ajoute seul.
  dès 1 ardoise : livraison gratuite (affichage seulement, pas un produit)
  dès 2 ardoises : pochette de rangement + pack de dessin
  dès 3 ardoises : cadeau mystère
Produits NON RÉPERTORIÉS (UNLISTED : absents des collections et de la recherche), publiés sur la seule boutique en ligne
(pas Facebook & Instagram, pas Shop), tag « tdn-cadeau » (lu par le thème), stock non suivi, expédiés.
Idempotent : retrouve un cadeau par son handle. Images dessinées ici (Pillow), aux couleurs Tildane.
    python -I -X utf8 cadeaux-23-11/creer_cadeaux.py      (depuis lekverk/)"""
import io, json, sys, urllib.request, uuid
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1]))
from gql import gql  # noqa: E402

BOUTIQUE_EN_LIGNE = 'gid://shopify/Publication/345325666648'
INK, JAUNE, CLAIR = (23, 23, 23), (255, 227, 67), (255, 249, 223)
CADEAUX = [
    ('tildane-cadeau-pochette', 'Pochette de rangement (offerte)', 'pochette',
     "Pochette de rangement offerte dès 2 ardoises achetées, ajoutée automatiquement au panier."),
    ('tildane-cadeau-pack-dessin', 'Pack de dessin (offert)', 'dessin',
     "Pack de dessin offert dès 2 ardoises achetées, ajouté automatiquement au panier."),
    ('tildane-cadeau-mystere', 'Cadeau mystère (offert)', 'mystere',
     "Cadeau mystère offert dès 3 ardoises achetées, ajouté automatiquement au panier."),
]


def image(motif):
    """Carré 800 px : fond jaune clair, pastille jaune, pictogramme noir au trait."""
    im = Image.new('RGB', (800, 800), CLAIR)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((90, 90, 710, 710), radius=120, fill=JAUNE, outline=INK, width=14)
    w = 22
    if motif == 'pochette':
        d.rounded_rectangle((200, 280, 600, 560), radius=46, outline=INK, width=w)
        d.line((228, 340, 572, 340), fill=INK, width=w)
        d.rounded_rectangle((520, 322, 556, 420), radius=14, fill=INK)
    elif motif == 'dessin':
        d.rounded_rectangle((210, 230, 530, 590), radius=20, outline=INK, width=w)
        for y in (320, 390, 460):
            d.line((260, y, 470, y), fill=INK, width=14)
        d.polygon([(560, 220), (610, 270), (450, 470), (400, 420)], outline=INK, fill=CLAIR, width=w)
        d.polygon([(400, 420), (450, 470), (370, 500)], fill=INK)
    else:
        d.rectangle((210, 380, 590, 600), outline=INK, width=w)
        d.rectangle((180, 300, 620, 385), outline=INK, width=w, fill=JAUNE)
        d.line((400, 300, 400, 600), fill=INK, width=w)
        d.arc((300, 200, 405, 310), 180, 30, fill=INK, width=w)
        d.arc((395, 200, 500, 310), 150, 0, fill=INK, width=w)
        try:
            f = ImageFont.truetype('arialbd.ttf', 120)
        except OSError:
            f = ImageFont.load_default()
        d.text((480, 455), '?', fill=INK, font=f, anchor='mm')
    b = io.BytesIO()
    im.save(b, 'PNG')
    (ICI / 'images').mkdir(exist_ok=True)
    (ICI / 'images' / f'{motif}.png').write_bytes(b.getvalue())
    return b.getvalue()


def televerser(nom, octets):
    c = gql('mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }',
            {'i': [{'resource': 'IMAGE', 'filename': nom, 'mimeType': 'image/png', 'httpMethod': 'POST', 'fileSize': str(len(octets))}]})['stagedUploadsCreate']
    assert not c['userErrors'], c['userErrors']
    t = c['stagedTargets'][0]
    limite = uuid.uuid4().hex
    corps = b''
    for p in t['parameters']:
        corps += f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
    corps += f'--{limite}\r\nContent-Disposition: form-data; name="file"; filename="{nom}"\r\nContent-Type: image/png\r\n\r\n'.encode() + octets + f'\r\n--{limite}--\r\n'.encode()
    req = urllib.request.Request(t['url'], data=corps, headers={'Content-Type': f'multipart/form-data; boundary={limite}'})
    urllib.request.urlopen(req, timeout=120).read()
    return t['resourceUrl']


def ok(r, cle):
    assert not r[cle].get('userErrors'), (cle, r[cle]['userErrors'])
    return r[cle]


assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com', 'mauvaise boutique'
resultat = {}
for handle, titre, motif, texte in CADEAUX:
    p = gql('query($h:String!){ productByHandle(handle:$h){ id variants(first:1){ nodes{ id legacyResourceId } } } }', {'h': handle})['productByHandle']
    if not p:
        url = televerser(f'{handle}.png', image(motif))
        p = ok(gql('mutation($p:ProductCreateInput!,$m:[CreateMediaInput!]){ productCreate(product:$p, media:$m){ product{ id variants(first:1){ nodes{ id legacyResourceId } } } userErrors{ field message } } }',
                   {'p': {'title': titre, 'handle': handle, 'status': 'UNLISTED', 'vendor': 'Tildane', 'productType': 'Cadeau',
                          'tags': ['tdn-cadeau'], 'descriptionHtml': f'<p>{texte}</p>'},
                    'm': [{'originalSource': url, 'mediaContentType': 'IMAGE', 'alt': titre}]}), 'productCreate')['product']
        print('créé', handle)
    v = p['variants']['nodes'][0]
    ok(gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){ productVariants{ id price } userErrors{ field message } } }',
           {'p': p['id'], 'v': [{'id': v['id'], 'price': '0.00', 'compareAtPrice': None, 'taxable': True,
                                 'inventoryItem': {'tracked': False, 'requiresShipping': True}}]}), 'productVariantsBulkUpdate')
    ok(gql('mutation($id:ID!,$i:[PublicationInput!]!){ publishablePublish(id:$id, input:$i){ userErrors{ field message } } }',
           {'id': p['id'], 'i': [{'publicationId': BOUTIQUE_EN_LIGNE}]}), 'publishablePublish')
    resultat[handle] = {'produit': p['id'], 'variante': int(v['legacyResourceId'])}
    print(handle, resultat[handle])
(ICI / 'cadeaux.json').write_text(json.dumps(resultat, ensure_ascii=False, indent=2), encoding='utf-8')
