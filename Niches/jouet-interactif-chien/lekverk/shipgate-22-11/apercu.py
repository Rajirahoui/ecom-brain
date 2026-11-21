"""Préversion du thème « ship gate (22/11) » : thème rendu, textes modifiés, capture 390 px du haut de la fiche."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
T = sys.argv[1]; OUT = Path(__file__).parent / 'apercu'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    pg.goto(f'https://tildane.com/products/ardoise-lumineuse-led?preview_theme_id={T}', wait_until='domcontentloaded'); pg.wait_for_timeout(3000)
    print('fiche, thème rendu :', pg.evaluate('JSON.stringify(window.Shopify && Shopify.theme)'))
    html = pg.content()
    for s in ['180 avis chez notre fabricant', 'Âge conseillé', 'Dès 3 ans', 'Livraison suivie en 7 à 10 jours', 'Retours gratuits 30 j', 'Retours gratuits 14 j', 'À VÉRIFIER']:
        print(f'  {s!r} :', html.count(s))
    pg.evaluate("window.scrollTo(0,0)")
    note = pg.locator('.tdn-note').first; note.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
    bb = note.bounding_box(); print('  note du haut :', note.inner_text().replace('\n', ' '), '| boîte :', bb)
    pg.screenshot(path=str(OUT / 'fiche-haut-390.png'), clip={'x': 0, 'y': max(0, bb['y'] - 300), 'width': 390, 'height': 600})
    pg.goto(f'https://tildane.com/?preview_theme_id={T}', wait_until='domcontentloaded'); pg.wait_for_timeout(2000)
    print('accueil, thème rendu :', pg.evaluate('JSON.stringify(window.Shopify && Shopify.theme)'))
    h = pg.content(); print('  « 7 à 10 jours » :', h.count('arrive chez vous en 7 à 10 jours'), '| « 2 à 4 jours » :', h.count('2 à 4 jours'))
    b.close()
