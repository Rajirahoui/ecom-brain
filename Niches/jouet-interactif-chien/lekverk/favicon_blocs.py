"""Favicon Tildane = les 3 blocs sur fond blanc (même image que la photo de profil Facebook, facebook/photo-profil-tildane-blocs.png),
à la place de la patte de chien du 10/11. Demande de Raji du 16/11.
1. recadre l'image au plus près des blocs (marge 7 %), carré 512 px, fond blanc -> logo/tildane-favicon-blocs-512.png ;
2. la dépose dans les fichiers de la boutique (nom tdn-favicon-blocs.png) ;
3. change UNIQUEMENT la clé « favicon » de config/settings_data.json du thème « base lekverk », relu en ligne juste avant.
Usage : python favicon_blocs.py"""
import json, re, sys, time, uuid, urllib.request
from pathlib import Path
from PIL import Image, ImageChops
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent)); sys.path.insert(0, str(ICI))
from gql import gql
import theme_io

THEME_ID, NOM = '201778626904', 'tdn-favicon-blocs.png'
SOURCE = ICI.parent / 'facebook' / 'photo-profil-tildane-blocs.png'
SORTIE = ICI / 'logo' / 'tildane-favicon-blocs-512.png'

def recadrer():
    im = Image.open(SOURCE).convert('RGB')
    bbox = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).point(lambda v: 255 if v > 12 else 0).getbbox()
    cote = max(bbox[2] - bbox[0], bbox[3] - bbox[1]); cote = round(cote * 1.14)
    cx, cy = (bbox[0] + bbox[2]) / 2, (bbox[1] + bbox[3]) / 2
    fond = Image.new('RGB', (cote, cote), 'white')
    fond.paste(im.crop(bbox), (round(cote / 2 - (cx - bbox[0])), round(cote / 2 - (cy - bbox[1]))))
    fond.resize((512, 512), Image.LANCZOS).save(SORTIE, optimize=True)
    return SORTIE

def deposer(chemin):
    data = chemin.read_bytes()
    t = gql('mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){ stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }',
            {'i': [{'filename': NOM, 'mimeType': 'image/png', 'resource': 'IMAGE', 'httpMethod': 'POST', 'fileSize': str(len(data))}]})['stagedUploadsCreate']
    assert not t['userErrors'], t['userErrors']
    c = t['stagedTargets'][0]; bord = uuid.uuid4().hex; corps = b''
    for p in c['parameters']:
        corps += f'--{bord}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
    corps += f'--{bord}\r\nContent-Disposition: form-data; name="file"; filename="{NOM}"\r\nContent-Type: image/png\r\n\r\n'.encode() + data + f'\r\n--{bord}--\r\n'.encode()
    urllib.request.urlopen(urllib.request.Request(c['url'], data=corps, method='POST', headers={'Content-Type': f'multipart/form-data; boundary={bord}'}), timeout=120)
    r = gql('mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files{ id } userErrors{ field message } } }',
            {'f': [{'originalSource': c['resourceUrl'], 'filename': NOM, 'contentType': 'IMAGE', 'alt': 'Tildane, logo à trois blocs'}]})['fileCreate']
    assert not r['userErrors'], r['userErrors']
    fid = r['files'][0]['id']
    for _ in range(30):
        f = gql('query($id:ID!){ node(id:$id){ ... on MediaImage{ fileStatus image{ url } } } }', {'id': fid})['node']
        if f['fileStatus'] == 'READY': return fid, f['image']['url']
        assert f['fileStatus'] != 'FAILED', f
        time.sleep(2)
    raise RuntimeError('fichier pas prêt')

if __name__ == '__main__':
    assert gql('{ shop{ myshopifyDomain } }')['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com'
    print('recadré :', recadrer())
    fid, url = deposer(SORTIE); print('fichier :', fid, url.split('?')[0])
    nom_cdn = url.split('?')[0].rsplit('/', 1)[-1]   # Shopify peut suffixer le nom s'il existe déjà
    brut = theme_io.lire(THEME_ID, ['config/settings_data.json'])['config/settings_data.json']
    avant = re.search(r'"favicon":\s*"[^"]*"', brut).group(0)
    apres = brut.replace(avant, f'"favicon": "shopify://shop_images/{nom_cdn}"', 1)
    json.loads(re.sub(r'^\s*/\*.*?\*/', '', apres, flags=re.S))   # toujours un JSON valide
    tmp = ICI / '_favicon_tmp'; (tmp / 'config').mkdir(parents=True, exist_ok=True)
    (tmp / 'config' / 'settings_data.json').write_text(apres, encoding='utf-8')
    theme_io.pousser(THEME_ID, tmp, ['config/settings_data.json'])
    print(avant, '->', f'shopify://shop_images/{nom_cdn}')
