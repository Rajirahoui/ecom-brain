"""Captures pleine page du thème non publié (accueil + fiche en brouillon), ordinateur 1440 px et mobile 390 px,
en passant le mot de passe de la vitrine (STOREFRONT_PASSWORD de ~/.shopify-tildane.env).
Puis planches côte à côte avec les captures de lekverk.no.
Usage : python apercu.py [dossier_sortie]   (défaut : ../screenshots-lekverk)"""
import re, sys
from pathlib import Path
from urllib.parse import urlsplit
from PIL import Image
from playwright.sync_api import sync_playwright
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent))
from gql import gql

THEME_ID, PRODUIT = '201778626904', 'gid://shopify/Product/16237701071192'
SORTIE = Path(sys.argv[1]) if len(sys.argv) > 1 else ICI.parent / 'screenshots-lekverk'
SOURCE = ICI.parents[2] / 'raw/concurrents/lekverk-2026-11-13'
SORTIE.mkdir(parents=True, exist_ok=True)

# Le domaine shopifypreview.com ignore preview_theme_id (il rend le thème MAIN) : on passe par la vitrine,
# après le mot de passe (STOREFRONT_PASSWORD dans ~/.shopify-tildane.env, jamais affiché).
import os
from urllib.parse import parse_qs
ENV = dict(l.split('=', 1) for l in open(os.path.expanduser('~/.shopify-tildane.env')).read().split('\n') if '=' in l)
BASE = 'https://' + ENV['SHOPIFY_SHOP']
url_p = gql('query($id:ID!){ product(id:$id){ onlineStorePreviewUrl } }', {'id': PRODUIT})['product']['onlineStorePreviewUrl']
cle = parse_qs(urlsplit(url_p).query)['preview_key'][0]
if ENV.get('STOREFRONT_PASSWORD'):
    PAGES = {'accueil': f'{BASE}/?preview_theme_id={THEME_ID}', 'fiche': f'{BASE}/products_preview?preview_key={cle}&preview_theme_id={THEME_ID}'}
else:  # thème publié (13/11 soir) : le domaine shopifypreview.com le rend sans mot de passe
    hote = '{0.scheme}://{0.netloc}'.format(urlsplit(url_p))
    PAGES = {'accueil': f'{hote}/', 'fiche': url_p}

def entrer(page):
    if not ENV.get('STOREFRONT_PASSWORD'): return
    page.goto(BASE + '/password', wait_until='domcontentloaded', timeout=60000)
    champ = page.locator('input[type=password]')
    if champ.count():
        if not champ.first.is_visible():
            bouton = page.get_by_text(re.compile('mot de passe|password', re.I)).first
            if bouton.count(): bouton.click()
        champ.first.fill(ENV['STOREFRONT_PASSWORD']); champ.first.press('Enter')
        page.wait_for_load_state('domcontentloaded'); page.wait_for_timeout(1500)

def defiler(page):
    page.evaluate("""async () => { for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 150)); } window.scrollTo(0, 0); }""")
    page.wait_for_timeout(1500)

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True)
    for nom_vp, vp, mobile in (('ordi', {'width': 1440, 'height': 900}, False), ('mobile', {'width': 390, 'height': 844}, True)):
        ctx = b.new_context(viewport=vp, is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1, locale='fr-FR')
        page = ctx.new_page(); entrer(page)
        for nom, url in PAGES.items():
            page.goto(url, wait_until='load', timeout=90000); page.wait_for_timeout(2500)
            # Horizon fait défiler .page-wrapper (html et body en overflow:hidden) : on déplie pour la capture pleine page,
            # et on cache la barre d'aperçu Shopify. Uniquement dans cette capture, pas dans le thème.
            page.add_style_tag(content='html,body,.page-wrapper{height:auto!important;overflow:visible!important}#PBarNextFrame,#preview-bar-iframe{display:none!important}')
            defiler(page)
            theme = page.evaluate("window.Shopify && Shopify.theme ? Shopify.theme.id + ' ' + Shopify.theme.role : '?'")
            assert str(THEME_ID) in theme, f'mauvais thème rendu : {theme}'
            page.screenshot(path=str(SORTIE / f'{nom}-{nom_vp}.jpg'), type='jpeg', quality=78, full_page=True)
            print(nom, nom_vp, 'ok', theme)
        ctx.close()
    b.close()

# planches côte à côte : lekverk à gauche, Tildane à droite (même largeur)
for nom in ('accueil', 'fiche'):
    for vp, larg in (('ordi', 720), ('mobile', 390)):
        a = Image.open(SOURCE / nom / f'{vp}.jpg').convert('RGB'); t = Image.open(SORTIE / f'{nom}-{vp}.jpg').convert('RGB')
        a = a.resize((larg, round(a.height * larg / a.width))); t = t.resize((larg, round(t.height * larg / t.width)))
        c = Image.new('RGB', (larg * 2 + 20, max(a.height, t.height)), 'white'); c.paste(a, (0, 0)); c.paste(t, (larg + 20, 0))
        c.save(SORTIE / f'comparaison-{nom}-{vp}.jpg', quality=75)
print('planches :', SORTIE)
