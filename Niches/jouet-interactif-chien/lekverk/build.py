"""Assemble les fichiers du thème « Tildane — base lekverk (13/11) » dans theme/ puis, avec --pousser, les envoie
sur le thème non publié (jamais sur le MAIN, voir theme_io.verifier_non_publie).
Entrées : horizon/ (layout et réglages lus sur le thème copié), theme/ (sections, snippets, assets écrits à la main),
contenu.py (textes).  Usage : python build.py [--pousser]"""
import json, re, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import contenu, theme_io

THEME_ID = '201778626904'
H, T = ICI / 'horizon', ICI / 'theme'

def lire_json(p):
    return json.loads(re.sub(r'^\s*/\*.*?\*/', '', p.read_text(encoding='utf-8'), flags=re.S))

def ecrire(rel, contenu_):
    p = T / rel; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(contenu_ if isinstance(contenu_, str) else json.dumps(contenu_, ensure_ascii=False, indent=2), encoding='utf-8')

def typo(x):
    """Espaces insécables de la typographie française, jamais dans les liens ni les noms de fichiers."""
    if isinstance(x, dict):
        return {k: (v if k in ('lien', 'lien_url', 'bouton_lien', 'lien_images', 'images', 'image', 'produit', 'menu', 'email') else typo(v)) for k, v in x.items()}
    if isinstance(x, list): return [typo(v) for v in x]
    if isinstance(x, str):
        for a, b in ((' ?', ' ?'), (' !', ' !'), (' :', ' :'), (' ;', ' ;'), ('« ', '« '), (' »', ' »')):
            x = x.replace(a, b)
    return x

# 1. layout : polices + tdn.css avant content_for_header ; favicon du thème si aucun n'est choisi
lay = (H / 'layout/theme.liquid').read_text(encoding='utf-8')
assert '{{ content_for_header }}' in lay and "{%- if settings.favicon != blank -%}" in lay
lay = lay.replace('{{ content_for_header }}', "{%- render 'tdn-polices' -%}\n    {{ content_for_header }}", 1)
lay = lay.replace("    {%- endif -%}\n\n    {%- render 'view-transition-opt-in' -%}",
                  "    {%- else -%}\n      <link rel=\"icon\" type=\"image/png\" href=\"{{ 'tdn-favicon.png' | asset_url }}\">\n    {%- endif -%}\n\n    {%- render 'view-transition-opt-in' -%}", 1)
assert 'tdn-favicon.png' in lay, 'favicon non inséré'
ecrire('layout/theme.liquid', lay)

# 2. réglages : Poppins partout, fond crème, texte #171717, boutons jaunes
sd = lire_json(H / 'config/settings_data.json'); c = sd['current']
c.update({'type_body_font': 'poppins_n4', 'type_subheading_font': 'poppins_n5', 'type_heading_font': 'poppins_n6', 'type_accent_font': 'poppins_n7',
          'palette_primary_button_background': '#FFE343', 'palette_primary_button_text': '#171717', 'palette_primary_button_border': '#171717',
          'button_border_radius_primary': 12})
c['color_palette'] = dict(c.get('color_palette', {}), background='#FFF9EF', foreground='#171717')
ecrire('config/settings_data.json', sd)

# 3. groupes en-tête et pied de page, templates
ecrire('sections/header-group.json', typo(contenu.HEADER_GROUP))
ecrire('sections/footer-group.json', typo(contenu.FOOTER_GROUP))
ecrire('templates/index.json', typo(contenu.ACCUEIL))
ecrire('templates/product.ardoise-lumineuse.json', typo(contenu.PRODUIT))

FICHIERS = sorted(str(p.relative_to(T)).replace('\\', '/') for p in T.rglob('*') if p.is_file())
print(len(FICHIERS), 'fichiers dans theme/')
if '--pousser' in sys.argv:
    # d'abord sections, snippets, assets ; layout, réglages et templates ensuite (ils les référencent)
    ordre = [f for f in FICHIERS if f.split('/')[0] in ('assets', 'snippets', 'sections') and not f.endswith('-group.json')]
    ordre += [f for f in FICHIERS if f not in ordre]
    theme_io.pousser(THEME_ID, T, ordre)
