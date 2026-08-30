# -*- coding: utf-8 -*-
"""Assemble les sections Liquid finales depuis theme_out/*.html"""
import re, sys, json
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/321756c8-acdf-42e0-b03a-cb9658befcd8/scratchpad")
from builder_common import *

OUT = f"{SP}/theme_out"
def rd(n): return open(f"{OUT}/{n}", encoding="utf-8").read()

LINKS = {
  "Arbres à chat": "/collections/arbres-a-chat", "Griffoirs": "/collections/griffoirs",
  "Arbres muraux": "/collections/arbres-muraux", "Guide Maine Coon": "/pages/guide-maine-coon",
  "Livraison": "/pages/livraison", "Retours &amp; rétractation": "/pages/retours",
  "CGV": "/pages/cgv", "Mentions légales": "/pages/mentions-legales",
  "Confidentialité (RGPD)": "/pages/confidentialite", "Contact": "/pages/contact",
  "Questions fréquentes": "/pages/questions-frequentes", "Suivi de commande": "/pages/suivi-de-commande",
  "Conditions de service": "/pages/cgu",
  "Informations légales": "/pages/informations-legales",
  "Pièces de rechange": "/collections/pieces-de-rechange",
}
def linkify_footer(t):
    for label, url in LINKS.items():
        t = t.replace(f"<span>{label}</span>", f'<a href="{url}" style="color: inherit;">{label}</a>')
    return t

def wrap(name, inner, extra=""):
    return f"""{{% comment %}} CHATELIERS — généré depuis la maquette v5 (canvas 75b1667d), purge gate/GMC appliquée. La maquette fait foi, ne pas éditer à la main. {{% endcomment %}}
<div class="ch-root">
<div class="ch-desk">
{inner['desk']}
</div>
<div class="ch-mob">
{inner['mob']}
</div>
</div>
<style>
.ch-root .ch-mob {{ display: none; }}
@media (max-width: 767px) {{ .ch-root .ch-desk {{ display: none; }} .ch-root .ch-mob {{ display: block; }} }}
.ch-root {{ color: #2B1F14; background: #F5EFE6; font-family: 'Figtree', 'Avenir Next', 'Segoe UI', sans-serif; }}
.ch-root a {{ text-decoration: none; }}
.ch-nl {{ display: flex; gap: 10px; width: 100%; max-width: 440px; }}
</style>
{extra}
{{% schema %}}
{{ "name": "{name}", "settings": [], "presets": [{{ "name": "{name}" }}] }}
{{% endschema %}}
"""

FORMULE_JS = """
<script>
(function(){
  var LIVE = ["58302018912639"];
  var rows = document.querySelectorAll('[data-ch-var]');
  var inputs = document.querySelectorAll('.ch-var-input');
  var prix = document.querySelectorAll('.ch-cta-prix');
  function select(v, p){
    rows.forEach(function(o){
      var dot = o.querySelector('.ch-dot');
      var on = o.getAttribute('data-ch-var') === v;
      if (dot) dot.style.border = on ? '6px solid #B4532A' : '2px solid #C9B99F';
      o.style.outline = on ? '2px solid #B4532A' : 'none';
      o.style.outlineOffset = '-1px';
    });
    inputs.forEach(function(i){ i.value = v; });
    prix.forEach(function(x){ x.textContent = p; });
  }
  rows.forEach(function(r){
    if (LIVE.indexOf(r.getAttribute('data-ch-var')) === -1) return;
    r.style.cursor = 'pointer';
    r.addEventListener('click', function(){ select(r.getAttribute('data-ch-var'), r.getAttribute('data-ch-prix')); });
  });
  var first = [].filter.call(rows, function(r){ return LIVE.indexOf(r.getAttribute('data-ch-var')) !== -1; })[0];
  if (first) select(first.getAttribute('data-ch-var'), first.getAttribute('data-ch-prix'));
})();
(function(){
  document.querySelectorAll('.ch-add-form').forEach(function(form){
    var scope = form.closest('.ch-desk, .ch-mob') || document;
    var bump = scope.querySelector('.ch-bump');
    if (!bump) return;
    form.addEventListener('submit', function(e){
      if (!bump.checked) return;
      e.preventDefault();
      var items = [{ id: parseInt(form.querySelector('.ch-var-input').value, 10), quantity: 1 },
                   { id: parseInt(bump.getAttribute('data-variant'), 10), quantity: 1 }];
      fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ items: items }) })
        .then(function(){ window.location.href = '/cart'; })
        .catch(function(){ window.location.href = '/cart'; });
    });
  });
})();
</script>"""

sections = {}
sections["ch-accueil"] = wrap("CH Accueil", {"desk": rd("desk_accueil.html"), "mob": rd("mob_accueil.html")})
sections["ch-fiche"] = wrap("CH Fiche Le Massif", {"desk": rd("desk_fiche.html"), "mob": rd("mob_fiche.html")}, FORMULE_JS)
# le bump herbe à chat lit le produit réel : les assigns vont en tête de section
sections["ch-fiche"] = sections["ch-fiche"].replace('<div class="ch-root">',
  "{% assign herbe = all_products['herbe-a-chat-sechee'] %}\n"
  "{% assign herbe_v = herbe.selected_or_first_available_variant %}\n"
  '<div class="ch-root">', 1)
sections["ch-collection"] = wrap("CH Collection", {"desk": rd("desk_collection.html"), "mob": rd("mob_collection.html")})
sections["ch-guide"] = wrap("CH Guide Maine Coon", {"desk": rd("desk_guide.html"), "mob": rd("mob_guide.html")})
sections["ch-histoire"] = wrap("CH Notre histoire", {"desk": rd("desk_histoire.html"), "mob": rd("mob_histoire.html")})
sections["ch-aide"] = wrap("CH Aide", {"desk": rd("desk_aide.html"), "mob": rd("mob_aide.html")})
sections["ch-legal"] = wrap("CH Informations légales", {"desk": rd("desk_legal.html"), "mob": rd("mob_legal.html")})
sections["ch-404"] = wrap("CH 404", {"desk": rd("desk_404.html"), "mob": rd("mob_404.html")})
sections["ch-guide7"] = wrap("CH Guide 7 premiers jours", {"desk": rd("desk_guide7.html"), "mob": rd("mob_guide7.html")})

CARD = """<a href="{{ item.url }}" style="color: inherit; background: #FDFBF7; border: 1px solid #E2D7C3; border-radius: 14px; overflow: hidden; display: flex; flex-direction: column; text-decoration: none;">
  {% if item.featured_image %}<img src="{{ item.featured_image | image_url: width: 600 }}" alt="{{ item.featured_image.alt | escape }}" style="width: 100%; height: 230px; object-fit: cover; display: block;">{% endif %}
  <div style="padding: 15px 17px; display: flex; flex-direction: column; gap: 5px;">
    <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 10px;">
      <span style="font-size: 15px; font-weight: 700;">{{ item.title }}</span>
      {% if item.price %}<span style="font-size: 15px; font-weight: 700; color: #B4532A; white-space: nowrap;">{{ item.price | money_with_currency | remove: ' EUR' }}</span>{% endif %}
    </div>
    {% if item.object_type == 'article' or item.object_type == 'page' %}<span style="font-size: 12.5px; line-height: 1.45; color: #8A7860;">{{ item.content | strip_html | truncate: 90 }}</span>{% endif %}
  </div>
</a>"""
sections["ch-recherche"] = """{% comment %} CHATELIERS recherche : layout maquette, résultats Liquid réels. {% endcomment %}
<div class="ch-root" style="min-height: 55vh;">
  <div style="max-width: 1080px; margin: 0 auto; padding: 40px 24px 80px 24px; display: flex; flex-direction: column; gap: 28px;">
    <div style="font-family: 'Young Serif', Georgia, serif; font-size: 38px; color: #2B1F14;">Rechercher</div>
    <form action="/search" method="get" role="search" style="display: flex; gap: 10px;">
      <input type="hidden" name="type" value="product,page,article">
      <input type="search" name="q" value="{{ search.terms | escape }}" placeholder="Chercher un arbre, une pièce, un conseil" style="flex-grow: 1; border: 1px solid #E2D7C3; border-radius: 12px; padding: 16px 18px; font-size: 15.5px; background: #FDFBF7; color: #2B1F14; min-width: 0;">
      <button type="submit" style="background: #2B1F14; color: #F5EFE6; border: 0; cursor: pointer; border-radius: 12px; padding: 16px 26px; font-size: 15px; font-weight: 600;">Rechercher</button>
    </form>
    {% if search.performed %}
      {% if search.results_count > 0 %}
        <div style="font-size: 15px; color: #5C4B3A;"><strong>{{ search.results_count }}</strong> résultat{% if search.results_count > 1 %}s{% endif %} pour « {{ search.terms | escape }} »</div>
        {% paginate search.results by 12 %}
        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 18px;">
          {% for item in search.results %}__CARD__{% endfor %}
        </div>
        {% if paginate.pages > 1 %}<div style="display: flex; gap: 10px; justify-content: center;">{{ paginate | default_pagination }}</div>{% endif %}
        {% endpaginate %}
      {% else %}
        <div style="background: #FDFBF7; border: 1px solid #E2D7C3; border-radius: 16px; padding: 40px; display: flex; flex-direction: column; gap: 10px;">
          <div style="font-family: 'Young Serif', Georgia, serif; font-size: 24px; color: #2B1F14;">Rien pour « {{ search.terms | escape }} »</div>
          <div style="font-size: 15px; color: #5C4B3A;">Essayez « arbre », « sisal », « griffoir », ou parcourez <a href="/collections/arbres-a-chat" style="color: #B4532A;">le catalogue</a>.</div>
        </div>
      {% endif %}
    {% endif %}
  </div>
</div>
{% schema %} { "name": "CH Recherche", "settings": [] } {% endschema %}
""".replace("__CARD__", CARD)

# footer depuis les blocs maquette
_, blM = blocks("Main")
_, blF = blocks("MobileFiche")
fd = linkify_footer(blM["Footer"])
fm = linkify_footer(blF["Footer"])
sections["ch-footer"] = wrap("CH Footer", {"desk": fd, "mob": fm})

# liens titres produits (cartes)
for k in ["ch-accueil", "ch-collection"]:
    sections[k] = sections[k].replace('>Le Massif</div>', '><a href="/products/le-massif" style="color: inherit;">Le Massif</a></div>')

import os
os.makedirs(f"{OUT}/sections", exist_ok=True)
for n, c in sections.items():
    open(f"{OUT}/sections/{n}.liquid", "w", encoding="utf-8").write(c)
    print(n, len(c))
