"""Test en ligne du panier « 7 feutres » (02/12) par requêtes HTTP, sans navigateur : le Chrome sans fenêtre reçoit
des 429 de Cloudflare sur /cart/add.js, une requête simple non. Pour chaque cas : panier neuf (cookies neufs), ajout
des ardoises puis de « 7 feutres » (ce que fait la fiche quand l'option est cochée), puis lecture du tiroir rendu par
Shopify (section tdnp-panier) : lignes, prix, photo, total, compteurs lus par assets/tdnp-panier.js.
    python3 -I test_http.py"""
import html, http.cookiejar, json, re, time, urllib.error, urllib.request

BASE, ARDOISE, FEUTRES = 'https://tildane.com', 59120088023384, 59319435854168


def session():
    o = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    o.addheaders = [('User-Agent', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36'),
                    ('Accept-Language', 'fr-FR')]
    return o


def ouvrir(o, r):
    """Shopify freine par IP (429) : on attend 60 s et on réessaie, 4 fois au plus."""
    for essai in range(5):
        try:
            return o.open(r, timeout=30)
        except urllib.error.HTTPError as e:
            if e.code != 429 or essai == 4: raise
            print('    (429, pause 60 s)'); time.sleep(60)


def post(o, chemin, corps):
    r = urllib.request.Request(BASE + chemin, data=json.dumps(corps).encode(), headers={'Content-Type': 'application/json', 'Accept': 'application/json'})
    return json.load(ouvrir(o, r))


def texte(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def tiroir(o):
    h = json.load(ouvrir(o, BASE + '/cart?sections=tdnp-panier'))['tdnp-panier']
    z = re.search(r'id="tdnp-panier-contenu"[^>]*', h).group(0)
    lignes = []
    for li in re.findall(r'<li class="tdnp-tp-art[^"]*"[^>]*>.*?</li>', h, re.S):
        nom = texte(re.search(r'class="tdnp-tp-nom[^"]*"[^>]*>(.*?)</', li, re.S).group(1))
        prix = re.search(r'class="tdnp-tp-prix"[^>]*>(.*?)</p>', li, re.S)
        remise = re.search(r'class="tdnp-tp-remise"[^>]*>(.*?)</p>', li, re.S)
        img = re.search(r'<img[^>]+src="([^"]+)"', li)
        lignes.append(f"{nom} | {texte(prix.group(1)) if prix else '-'}{' | ' + texte(remise.group(1)) if remise else ''}"
                      f" | {'photo ' + img.group(1).split('/files/')[-1].split('?')[0] if img else 'SANS PHOTO'}"
                      f"{' | data-tdnp-feutres' if 'data-tdnp-feutres' in li else ''}")
    total = texte(re.search(r'class="tdnp-tp-totaux"[^>]*>(.*?)</p>', h, re.S).group(1))
    return z, lignes, total


for nom, n, feutres in [('1 ardoise, sans option', 1, False), ('1 ardoise + 7 feutres', 1, True),
                        ('2 ardoises + 7 feutres', 2, True), ('3 ardoises + 7 feutres', 3, True)]:
    o = session()
    post(o, '/cart/add.js', {'items': [{'id': ARDOISE, 'quantity': n}]})
    if feutres:
        post(o, '/cart/add.js', {'items': [{'id': FEUTRES, 'quantity': 1}]})
    z, lignes, total = tiroir(o)
    print(f'\n== {nom}')
    print('   ', ' '.join(re.findall(r'data-tdnp-(?:nb|ardoises)="\d+"', z)))
    for l in lignes: print('   ', l)
    print('    ' + total)
    if feutres and n == 1:
        # Le client retire l'ardoise : le tiroir doit dire 0 ardoise et marquer la ligne des feutres (le script la retire alors).
        cart = json.load(ouvrir(o, BASE + '/cart.js'))
        cle = next(i['key'] for i in cart['items'] if i['variant_id'] == ARDOISE)
        post(o, '/cart/change.js', {'id': cle, 'quantity': 0})
        z, lignes, total = tiroir(o)
        print('    après retrait de l\'ardoise :', ' '.join(re.findall(r'data-tdnp-(?:nb|ardoises)="\d+"', z)), '|', lignes)
    time.sleep(45)

# La page du produit « 7 feutres » renvoie vers l'ardoise et n'est pas indexée.
p = ouvrir(session(), BASE + '/products/tildane-7-feutres').read().decode()
print('\n== page /products/tildane-7-feutres : noindex', 'name="robots" content="noindex"' in p, '| renvoi vers l\'ardoise', 'location.replace' in p)
