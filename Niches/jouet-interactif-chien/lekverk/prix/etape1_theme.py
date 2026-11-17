"""Étape 1 du passage « prix barré -> remise automatique » (Raji 17/11 : le checkout doit afficher la même économie que la fiche).
Rend le code des prix compatible avec LES DEUX modèles (ancien : prix 39,90 + prix comparé 53,20 ; nouveau : prix 53,20 sans prix comparé
+ remise automatique de 13,30 € par ardoise), pour que le site reste juste pendant le basculement :
- sections/tdn-produit : prix du haut = prix - remise du palier 1 quand il n'y a pas de prix comparé ;
- snippets/price (cartes Horizon : page Jouets, suggestions) : prix - champ méta custom.remise_unitaire quand il n'y a pas de prix comparé ;
- snippets/tdnp-panier-article : prix barré = prix d'origine de la ligne quand une remise s'applique.
    python -I -X utf8 prix/etape1_theme.py      (depuis lekverk/)"""
import shutil
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
LEK = ICI.parent
sys.path.insert(0, str(LEK))
import theme_io as t  # noqa: E402

T = '201778626904'
F = ['sections/tdn-produit.liquid', 'snippets/price.liquid', 'snippets/tdnp-panier-article.liquid']
live = t.lire(T, F)
S = ICI / 'sauvegarde'; E = ICI / 'a-envoyer'
for n, c in live.items():
    for base in (S, E):
        (base / n).parent.mkdir(parents=True, exist_ok=True)
    (S / n).write_text(c, encoding='utf-8')

# 1. fiche produit
p = live['sections/tdn-produit.liquid']
a = """        {%- if v1.compare_at_price > v1.price -%}<s data-tdn-barre>{{ v1.compare_at_price | money }}</s>{%- endif -%}
        <span data-tdn-prix>{{ v1.price | money }}</span>"""
b = """        {%- liquid
          # Sans prix comparé, le prix affiché = prix - remise du palier 1 (remise automatique Shopify, Raji 17/11)
          assign tdn_fixe1 = section.blocks.first.settings.remise_fixe | default: 0 | times: 100 | round
          assign tdn_affiche = v1.price
          assign tdn_barre = v1.compare_at_price | default: 0
          unless v1.compare_at_price > v1.price
            if tdn_fixe1 > 0
              assign tdn_affiche = v1.price | minus: tdn_fixe1
              assign tdn_barre = v1.price
            endif
          endunless
        -%}
        {%- if tdn_barre > tdn_affiche -%}<s data-tdn-barre>{{ tdn_barre | money }}</s>{%- endif -%}
        <span data-tdn-prix>{{ tdn_affiche | money }}</span>"""
assert p.count(a) == 1, 'bloc prix du haut introuvable'
p = p.replace(a, b)
a2 = """      racine.querySelector('[data-tdn-prix]').textContent = euros(unite);
      var hb = racine.querySelector('[data-tdn-barre]'); if (hb) { hb.hidden = !(compare > unite); hb.textContent = euros(compare); }"""
b2 = """      var p1 = racine.querySelector('input[name="tdn-palier"]'), f1 = p1 ? Math.round((+p1.dataset.remiseFixe || 0) * 100) : 0;
      var aff = compare > unite ? unite : unite - f1, bar = compare > unite ? compare : unite;
      racine.querySelector('[data-tdn-prix]').textContent = euros(aff);
      var hb = racine.querySelector('[data-tdn-barre]'); if (hb) { hb.hidden = !(bar > aff); hb.textContent = euros(bar); }"""
assert p.count(a2) == 1, 'JS prix du haut introuvable'
p = p.replace(a2, b2)
(E / F[0]).write_text(p, encoding='utf-8')

# 2. cartes produit Horizon
s = live['snippets/price.liquid']
a3 = "  assign compare_at_price = selected_variant.compare_at_price\n"
b3 = a3 + """
  # Tildane 17/11 : prix barré remplacé par une remise automatique (champ méta custom.remise_unitaire, en euros)
  assign tdn_ru = product_resource.metafields.custom.remise_unitaire.value | default: 0 | times: 100 | round
  if tdn_ru > 0
    unless selected_variant.compare_at_price > selected_variant.price
      assign compare_at_price = price
      assign price = price | minus: tdn_ru
    endunless
  endif
"""
assert s.count(a3) == 1
s = s.replace(a3, b3, 1)
(E / F[1]).write_text(s, encoding='utf-8')

# 3. article du panier latéral
c = live['snippets/tdnp-panier-article.liquid']
a4 = """  if item.variant.compare_at_price > item.original_price
    assign barre = item.variant.compare_at_price | times: item.quantity
  endif"""
b4 = """  if item.variant.compare_at_price > item.original_price
    assign barre = item.variant.compare_at_price | times: item.quantity
  elsif item.original_line_price > item.final_line_price
    assign barre = item.original_line_price
  endif"""
assert c.count(a4) == 1
c = c.replace(a4, b4)
(E / F[2]).write_text(c, encoding='utf-8')

t.pousser(T, str(E), F)
for n in F:
    (LEK / 'theme' / n).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(E / n, LEK / 'theme' / n)
