#!/usr/bin/env python3
"""Construit le zip du thème « Tildane — base B&B » : Horizon (dépôt public Shopify/horizon)
+ les fichiers de theme-overlay/ + les images + templates générés ici.
Usage : python3 build_theme.py <dossier_horizon> <dossier_images> <zip_sortie>"""
import json, re, shutil, sys, os, zipfile
from pathlib import Path

HORIZON, IMAGES, SORTIE = map(Path, sys.argv[1:4])
ICI = Path(__file__).resolve().parent
OVERLAY = ICI / 'theme-overlay'
BUILD = SORTIE.with_suffix('')
if BUILD.exists(): shutil.rmtree(BUILD)
shutil.copytree(HORIZON, BUILD, ignore=shutil.ignore_patterns('.git', '.github', '*.md', '.*'))

for f in OVERLAY.rglob('*'):
    if f.is_file():
        dst = BUILD / f.relative_to(OVERLAY); dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, dst)
for f in IMAGES.iterdir():
    if f.is_file() and f.suffix.lower() in ('.jpg', '.png', '.webp'): shutil.copy2(f, BUILD / 'assets' / f.name)

def lire_json(p):
    s = p.read_text(encoding='utf-8'); s = re.sub(r'^\s*/\*.*?\*/', '', s, flags=re.S); return json.loads(s)
def ecrire_json(p, d): p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')

# 1. layout : polices + feuille de style
lay = BUILD / 'layout/theme.liquid'; s = lay.read_text(encoding='utf-8')
assert '{{ content_for_header }}' in s
s = s.replace('{{ content_for_header }}', "{%- render 'tdl-polices' -%}\n    {{ content_for_header }}", 1)
lay.write_text(s, encoding='utf-8')

# 2. logo : fichier du thème tant qu'aucun logo n'est choisi dans l'éditeur
hl = BUILD / 'blocks/_header-logo.liquid'; s = hl.read_text(encoding='utf-8')
m = re.search(r"    \{% render 'image',\n      image: settings\.logo,.*?%\}\n", s, flags=re.S)
assert m, 'bloc logo introuvable'
remplace = ("    {%- if settings.logo != blank -%}\n" + m.group(0) + "    {%- else -%}\n"
            "      <img src=\"{{ 'tdl-logo.png' | asset_url }}\" alt=\"{{ shop.name | escape }}\" class=\"header-logo__image\" width=\"1141\" height=\"280\" "
            "style=\"--header-logo-image-height: {{ settings.logo_height }}px; --header-logo-image-height-mobile: {{ settings.logo_height_mobile }}px; --header-logo-image-width: auto; --header-logo-image-width-mobile: auto;\">\n"
            "    {%- endif -%}\n")
hl.write_text(s.replace(m.group(0), remplace, 1), encoding='utf-8')

# 3. réglages : Poppins, couleurs
sd_p = BUILD / 'config/settings_data.json'; sd = lire_json(sd_p); c = sd['current']
c.update({
  'type_body_font': 'poppins_n4', 'type_subheading_font': 'poppins_n5', 'type_heading_font': 'poppins_n7', 'type_accent_font': 'poppins_n7',
  'logo_height': 34, 'logo_height_mobile': 26,
  'palette_primary_button_background': '#EF5C57', 'palette_primary_button_text': '#FFFFFF', 'palette_primary_button_border': '#EF5C57',
  'button_border_radius_primary': 6,
})
c['color_palette'] = dict(c.get('color_palette', {}), foreground='#2C2C2C')
ecrire_json(sd_p, sd)

# 4. groupes en-tête / pied de page
hg_p = BUILD / 'sections/header-group.json'; hg = lire_json(hg_p)
hdr = hg['sections']['header_section']['settings']
hdr.update({'show_search': False, 'show_country': False, 'show_language': False})
hg['sections'] = {'tdl_annonce': {'type': 'tdl-annonce', 'settings': {'texte': "VENTE FLASH - 50 % DE RÉDUCTION AUJOURD'HUI", 'lien': ''}},
                  'tdl_header': {'type': 'tdl-header', 'settings': {'menu': 'main-menu', 'logo_hauteur': 30, 'marque': 'Tildane', 'facebook': '', 'instagram': ''}},
                  'tdl_panier': {'type': 'tdl-panier', 'settings': {}}}
hg['order'] = ['tdl_annonce', 'tdl_header', 'tdl_panier']
ecrire_json(hg_p, hg)
fg_p = BUILD / 'sections/footer-group.json'; fg = lire_json(fg_p)
fg['sections'] = {'tdl_footer': {'type': 'tdl-footer', 'settings': {
  'mission': "Notre mission est simple : apporter calme, jeu et stimulation dans la journée de chaque chien.",
  'texte': "Un chien stimulé est un chien heureux, et les chiens heureux font des foyers heureux.",
  'email': 'contact@tildane.com', 'titre_menu': 'Service client', 'menu': 'footer', 'facebook': '', 'instagram': '', 'paiements': 'cartes_bancaires,visa,master,maestro,bancontact,paypal,apple_pay,google_pay,klarna'}}}
fg['order'] = ['tdl_footer']
ecrire_json(fg_p, fg)

# 5. templates
sys.path.insert(0, str(ICI)); import contenu
def typo(x):
    # espaces insécables de la typographie française (avant ? ! : ; et dans les guillemets), jamais dans les liens
    if isinstance(x, dict): return {k: (v if k in ('lien', 'asset', 'asset_mobile', 'assets_galerie') else typo(v)) for k, v in x.items()}
    if isinstance(x, list): return [typo(v) for v in x]
    if isinstance(x, str):
        for a, b in ((' ?', '\u00a0?'), (' !', '\u00a0!'), (' :', '\u00a0:'), (' ;', '\u00a0;'), ('« ', '«\u00a0'), (' »', '\u00a0»')): x = x.replace(a, b)
    return x
ecrire_json(BUILD / 'templates/index.json', typo(contenu.ACCUEIL))
ecrire_json(BUILD / 'templates/product.json', typo(contenu.PRODUIT))
ecrire_json(BUILD / 'templates/page.notre-histoire.json', typo(contenu.PAGE_HISTOIRE))
ecrire_json(BUILD / 'templates/page.contact-tdl.json', typo(contenu.PAGE_CONTACT))

# 6. zip
if SORTIE.exists(): SORTIE.unlink()
with zipfile.ZipFile(SORTIE, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(BUILD.rglob('*')):
        if f.is_file(): z.write(f, f.relative_to(BUILD))
print('zip', SORTIE, round(SORTIE.stat().st_size / 1e6, 1), 'Mo')
