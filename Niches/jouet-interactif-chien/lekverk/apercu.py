"""Captures pleine page du thème non publié (accueil + fiche en brouillon), ordinateur 1440 px et mobile 390 px,
par le domaine d'aperçu shopifypreview.com (pas besoin du mot de passe de la vitrine).
Puis planches côte à côte avec les captures de lekverk.no.
Usage : python apercu.py [dossier_sortie]   (défaut : ../screenshots-lekverk)"""
import sys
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

url_p = gql('query($id:ID!){ product(id:$id){ onlineStorePreviewUrl } }', {'id': PRODUIT})['product']['onlineStorePreviewUrl']
hote = '{0.scheme}://{0.netloc}'.format(urlsplit(url_p))
PAGES = {'accueil': f'{hote}/?preview_theme_id={THEME_ID}', 'fiche': f'{url_p}&preview_theme_id={THEME_ID}'}

def defiler(page):
    page.evaluate("""async () => { for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 150)); } window.scrollTo(0, 0); }""")
    page.wait_for_timeout(1500)

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True)
    for nom_vp, vp, mobile in (('ordi', {'width': 1440, 'height': 900}, False), ('mobile', {'width': 390, 'height': 844}, True)):
        ctx = b.new_context(viewport=vp, is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1, locale='fr-FR')
        page = ctx.new_page()
        for nom, url in PAGES.items():
            page.goto(url, wait_until='load', timeout=90000); page.wait_for_timeout(2500); defiler(page)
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
