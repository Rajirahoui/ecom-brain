# -*- coding: utf-8 -*-
"""ch-header : bandeau + header + méga panneau (desktop) + drawer (mobile), depuis MegaMenu/MobileMenu."""
import re, sys
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/321756c8-acdf-42e0-b03a-cb9658befcd8/scratchpad")
from builder_common import *
from builder_common import _div_bounds

_, mm = blocks("MegaMenu")
_, mob = blocks("MobileMenu")

# ── PANNEAU DESKTOP ──
pan = mm["Panneau déroulé"]
pan = pan.replace('padding: 40px 64px 26px 64px;">', 'padding: 40px 0 26px 0;"><div style="max-width: 1280px; margin: 0 auto; padding: 0 32px;">', 1)
i_end = pan.rfind('</div>')
pan = pan[:i_end] + '</div></div>' + pan[i_end + 6:]
pan = swap_imgs(pan)
pan = re.sub(r'<span[^>]*text-decoration: line-through[^>]*>[^<]*</span>', '', pan)
pan = re.sub(r'<div><span[^>]*>ÉCONOMISEZ[^<]*</span></div>', '', pan)
pan = re.sub(r'<(span|div)[^>]*>ÉCONOMISEZ[^<]*</\1>', '', pan)
pan = pan.replace("165 cm, cinq niveaux, niche et perchoir*", "Réglable 144 à 180 cm, niche et perchoirs*")
pan = pan.replace("Sommet à 165 cm, niche fermée, poteaux en sisal*", "Réglable jusqu'à 180 cm, niche fermée, poteaux en sisal*")
# reco card : vrai produit
pan = pan.replace(CDN["chatelier-hero-produit.jpg"], CDN["chatelier-massif-01-packshot.png"])
# liens par surgeries ciblées (span -> a)
def linkspan(t, label, url, style_extra="color: inherit;"):
    return t.replace(f'>{label}</span>', f'>{label}</span></a>', 1).replace(
        f'<span style="font-size: 15.5px; font-weight: 600;">{label}</span></a>',
        f'<a href="{url}" style="{style_extra} display:block;"><span style="font-size: 15.5px; font-weight: 600;">{label}</span></a>', 1)
# PAR MODÈLE : envelopper chaque item (titre+sous-titre) dans <a>
for label, url in [("Le Massif", "/products/le-massif"),
                   ("Le Parcours · 3 éléments", "/collections/arbres-muraux"),
                   ("Le Grand Parcours · 5 éléments", "/collections/arbres-muraux")]:
    pan = pan.replace(
      f'<div style="display: flex; flex-direction: column; gap: 3px;">\n            <span style="font-size: 15.5px; font-weight: 600;">{label}</span>',
      f'<a href="{url}" style="color: inherit;"><div style="display: flex; flex-direction: column; gap: 3px;">\n            <span style="font-size: 15.5px; font-weight: 600;">{label}</span>', 1)
# fermer ces <a> : les 3 items se terminent par </div> après leur sous-titre ; on compte
pan = re.sub(r'(</span>\n          </div>)(\n          <div style="display: flex; flex-direction: column; gap: 3px;">|\n        </div>\n        <div style="border-top)',
             r'</span>\n          </div></a>\2'.replace('\\n', '\n'), pan)
# PAR BESOIN
for label, url in [("Pour un grand chat", "/pages/guide-maine-coon"),
                   ("Pour plusieurs chats", "/products/le-massif#ch-etages"),
                   ("Pour un petit espace", "/products/le-massif#ch-dimension"),
                   ("Pour sauver le canapé", "/products/le-massif#ch-sisal")]:
    pan = pan.replace(
      f'<div style="display: flex; flex-direction: column; gap: 3px;">\n            <span style="font-size: 15.5px; font-weight: 600;">{label}</span>',
      f'<a href="{url}" style="color: inherit;"><div style="display: flex; flex-direction: column; gap: 3px;">\n            <span style="font-size: 15.5px; font-weight: 600;">{label}</span>', 1)
# CTAs et cartes
pan = pan.replace('<span style="font-size: 14px; font-weight: 600; color: #B4532A;">Voir les 3 arbres</span>',
                  '<a href="/collections/arbres-a-chat" style="font-size: 14px; font-weight: 600; color: #B4532A;">Voir les 3 arbres</a>')
pan = pan.replace('<span style="font-size: 14px; font-weight: 600; color: #B4532A;">Lire notre histoire</span>',
                  '<a href="/pages/notre-histoire" style="font-size: 14px; font-weight: 600; color: #B4532A;">Lire notre histoire</a>')
pan = pan.replace('<div style="background: #EDE4D3; border-radius: 14px; overflow: hidden; display: flex;">',
                  '<a href="/products/le-massif" style="color: inherit;"><div style="background: #EDE4D3; border-radius: 14px; overflow: hidden; display: flex;">', 1)
pan = pan.replace('</div>\n        <div style="display: flex; flex-direction: column; gap: 10px;">\n          <div style="font-size: 11.5px; font-weight: 700; letter-spacing: 0.14em; color: #8A7860;">PIÈCES DE RECHANGE</div>',
                  '</div></a>\n        <div style="display: flex; flex-direction: column; gap: 10px;">\n          <div style="font-size: 11.5px; font-weight: 700; letter-spacing: 0.14em; color: #8A7860;">PIÈCES DE RECHANGE</div>', 1)
for label in ["Poteau sisal", "Housse de plateforme"]:
    pan = pan.replace(f'<span style="font-size: 14px; font-weight: 500;">{label}</span>',
                      f'<a href="/collections/pieces-de-rechange" style="color: inherit; font-size: 14px; font-weight: 500;">{label}</a>')

# ── DRAWER MOBILE ──
nav = mob["Navigation"]
nav = nav.replace("165 cm, cinq niveaux, niche et perchoir*", "Réglable 144 à 180 cm, niche et perchoirs*")
# sous-items Arbres à chat
for label, url in [("Le Massif", "/products/le-massif"), ("Le Parcours · 3 éléments", "/collections/arbres-muraux"), ("Le Grand Parcours · 5 éléments", "/collections/arbres-muraux")]:
    nav = nav.replace(f'<span style="font-size: 15.5px; font-weight: 600;">{label}</span>',
                      f'<a href="{url}" style="color: inherit; font-size: 15.5px; font-weight: 600;">{label}</a>')
nav = nav.replace('<span style="font-size: 15px; font-weight: 600; color: #B4532A;">Voir les 3 arbres</span>',
                  '<a href="/collections/arbres-a-chat" style="font-size: 15px; font-weight: 600; color: #B4532A;">Voir les 3 arbres</a>')
# entrées simples -> liens pleine rangée
ROW = '<div style="display: flex; align-items: center; justify-content: space-between; height: 56px; border-bottom: 1px solid #E2D7C3;">'
ROWEND = '<div style="display: flex; align-items: center; justify-content: space-between; height: 56px;">'
for label, url in [("Griffoirs", "/collections/griffoirs"), ("Pièces de rechange", "/collections/pieces-de-rechange"),
                   ("Conseils", "/pages/guide-maine-coon"), ("Notre histoire", "/pages/notre-histoire"),
                   ("Contact", "/pages/contact"), ("Suivi de commande", "/pages/suivi-de-commande")]:
    for row in (ROW, ROWEND):
        nav = nav.replace(f'{row}\n      <span style="font-size: 18px; font-weight: 700;">{label}</span>',
                          f'<a href="{url}" style="color: inherit; text-decoration: none;">{row.replace("<div ", "<div data-ch-row ")}\n      <span style="font-size: 18px; font-weight: 700;">{label}</span>')
# fermer les <a> des rangées : après leur </div> de rangée
nav = re.sub(r'(<a href="[^"]*" style="color: inherit; text-decoration: none;"><div data-ch-row[^>]*>.*?</div>)', r'\1</a>', nav, flags=re.S)
# chevrons bas -> droit sur les rangées liens
nav = nav.replace('<path d="M6 9l6 6 6-6"></path>', '<path d="M9 6l6 6-6 6"></path>')

hist = mob["Carte histoire, comme la colonne À découvrir du desktop"]
hist = swap_imgs(hist)
hist = hist.replace('<div style="position: relative; border-radius: 16px; overflow: hidden;">',
                    '<a href="/pages/notre-histoire" style="color: inherit;"><div style="position: relative; border-radius: 16px; overflow: hidden;">', 1)
i = hist.rfind('</div>\n  </div>')
hist = hist[:i] + '</div></a>\n  </div>' + hist[i+len('</div>\n  </div>'):]

reco = mob["Le plus choisi"]
reco = swap_imgs(reco)
reco = re.sub(r'<span[^>]*text-decoration: line-through[^>]*>[^<]*</span>', '', reco)
reco = reco.replace("Sommet à 165 cm, niche fermée, poteaux en sisal*", "Réglable jusqu'à 180 cm, niche fermée, poteaux en sisal*")
reco = reco.replace(CDN["chatelier-hero-produit.jpg"], CDN["chatelier-massif-01-packshot.png"])
reco = reco.replace('<div style="background: #EDE4D3; border-radius: 14px; overflow: hidden; display: flex; align-items: stretch;">',
                    '<a href="/products/le-massif" style="color: inherit;"><div style="background: #EDE4D3; border-radius: 14px; overflow: hidden; display: flex; align-items: stretch;">', 1)
i = reco.rfind('</div>\n  </div>')
reco = reco[:i] + '</div></a>\n  </div>' + reco[i+len('</div>\n  </div>'):]

reass = mob["Réassurance"]

CART_SVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 7h12l1.5 13h-15z"></path><path d="M9 10V6a3 3 0 0 1 6 0v4"></path></svg>'
SEARCH_SVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg>'
ACC_SVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"></circle><path d="M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5"></path></svg>'
CHEV = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"></path></svg>'


CART_DRAWER = f"""
  <div class="ch-cart-backdrop" hidden></div>
  <div class="ch-cart-drawer" hidden>
    <div style="display: flex; align-items: center; justify-content: space-between; padding: 20px 24px; border-bottom: 1px solid #E2D7C3;">
      <div style="display: flex; align-items: center; gap: 10px;">
        <span style="font-size: 15px; font-weight: 700; letter-spacing: 0.1em;">PANIER</span>
        <span class="ch-cart-count" style="background: #2B1F14; color: #FDFBF7; font-size: 11.5px; font-weight: 700; min-width: 20px; height: 20px; border-radius: 999px; display: flex; align-items: center; justify-content: center; padding: 0 6px;">{{{{ cart.item_count }}}}</span>
      </div>
      <button class="ch-cart-close" aria-label="Fermer" style="background: none; border: 0; cursor: pointer; padding: 4px;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12"></path><path d="M18 6L6 18"></path></svg>
      </button>
    </div>
    <div style="position: relative; height: 96px; overflow: hidden; flex-shrink: 0;">
      <img src="{CDN['chatelier-salon.jpg']}" alt="Arbre CHATELIERS dans un salon" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: center 40%; display: block;">
      <div style="position: absolute; inset: 0; background: linear-gradient(90deg, rgba(24,16,9,0.86) 0%, rgba(24,16,9,0.62) 55%, rgba(24,16,9,0.12) 100%);"></div>
      <div style="position: relative; height: 100%; padding: 0 20px; display: flex; flex-direction: column; justify-content: center; gap: 7px;">
        <div style="font-size: 15px; font-weight: 700; color: #FDFBF7; line-height: 1.25;">Chaque arbre = <a href="/pages/guide-7-premiers-jours" style="color: #E9A87C;">le guide des 7 premiers jours offert</a></div>
        <div style="display: flex; align-items: center; gap: 7px;">
          <span style="font-size: 12px; color: #E6DBC9;">Lisible en ligne, envoyé avec chaque arbre</span>
        </div>
      </div>
    </div>
    <div style="padding: 14px 24px 12px 24px; display: flex; flex-direction: column; gap: 8px; flex-shrink: 0;">
      <div style="display: flex; align-items: center; gap: 8px;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#2B7A3F" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"></circle><path d="M8 12l2.5 2.5L16 9"></path></svg>
        <span style="font-size: 13px; font-weight: 600; color: #2B7A3F;">Livraison offerte, elle est déjà comptée dans votre total</span>
      </div>
      <div style="height: 4px; background: #2B7A3F; border-radius: 999px;"></div>
    </div>
    <div class="ch-cart-items" style="flex-grow: 1; overflow-y: auto; border-top: 1px solid #E2D7C3;"></div>
    <div style="border-top: 1px solid #E2D7C3; padding: 16px 24px 20px 24px; display: flex; flex-direction: column; gap: 12px; flex-shrink: 0; background: #FDFBF7;">
      <div style="display: flex; justify-content: space-between; font-size: 13.5px; color: #5C4B3A;">
        <span>Livraison</span><span style="color: #2B7A3F; font-weight: 700;">Offerte</span>
      </div>
      <div style="display: flex; justify-content: space-between; align-items: baseline;">
        <span style="font-size: 15px; font-weight: 700;">Total estimé</span>
        <span style="font-size: 20px; font-weight: 700;"><span class="ch-cart-total">{{{{ cart.total_price | money_with_currency | remove: ' EUR' }}}}</span> <span style="font-size: 11px; color: #8A7860; font-weight: 600;">TTC</span></span>
      </div>
      <a href="/checkout" style="display: block; background: #B4532A; color: #FDFBF7; text-align: center; padding: 16px 24px; border-radius: 12px; font-size: 16px; font-weight: 700; letter-spacing: 0.02em;">Commander</a>
      <div style="display: flex; justify-content: center; gap: 18px; font-size: 11.5px; color: #5C4B3A; text-align: center;">
        <span>Satisfait ou remboursé 30 j*</span><span>Paiement sécurisé, en une fois</span><span>Expédié de France*</span>
      </div>
      <div style="display: flex; justify-content: center; gap: 7px; flex-wrap: wrap;">
        <span style="border: 1px solid #E2D7C3; border-radius: 6px; padding: 3px 9px; font-size: 10.5px; font-weight: 700; color: #5C4B3A; background: #FDFBF7;">VISA</span>
        <span style="border: 1px solid #E2D7C3; border-radius: 6px; padding: 3px 9px; font-size: 10.5px; font-weight: 700; color: #5C4B3A; background: #FDFBF7;">Mastercard</span>
        <span style="border: 1px solid #E2D7C3; border-radius: 6px; padding: 3px 9px; font-size: 10.5px; font-weight: 700; color: #5C4B3A; background: #FDFBF7;">Apple Pay</span>
        <span style="border: 1px solid #E2D7C3; border-radius: 6px; padding: 3px 9px; font-size: 10.5px; font-weight: 700; color: #5C4B3A; background: #FDFBF7;">G Pay</span>
        <span style="border: 1px solid #E2D7C3; border-radius: 6px; padding: 3px 9px; font-size: 10.5px; font-weight: 700; color: #5C4B3A; background: #FDFBF7;">PayPal</span>
      </div>
    </div>
  </div>"""

DRAWER_CSS = """
.ch-cart-backdrop { position: fixed; inset: 0; background: rgba(24,16,9,0.45); z-index: 190; }
.ch-cart-drawer { position: fixed; top: 0; right: 0; bottom: 0; width: 470px; max-width: 100vw; background: #FDFBF7; color: #2B1F14; box-shadow: -18px 0 50px rgba(24,16,9,0.35); display: flex; flex-direction: column; z-index: 191; font-family: 'Figtree', 'Avenir Next', 'Segoe UI', sans-serif; }
.ch-cart-drawer a { text-decoration: none; }
.ch-cart-drawer[hidden], .ch-cart-backdrop[hidden] { display: none; }
@media (max-width: 767px) { .ch-cart-drawer { width: 100vw; } }
"""
DRAWER_JS = r"""
<script>
(function(){
  var drawer = document.querySelector('.ch-cart-drawer');
  var backdrop = document.querySelector('.ch-cart-backdrop');
  if (!drawer) return;
  var itemsEl = drawer.querySelector('.ch-cart-items');
  function eur(cents){ return (cents/100).toFixed(2).replace('.', ',') + ' €'; }
  function render(cart){
    document.querySelectorAll('.ch-cart-count').forEach(function(el){ el.textContent = cart.item_count; });
    var totalEl = drawer.querySelector('.ch-cart-total');
    if (totalEl) totalEl.textContent = eur(cart.total_price);
    if (!cart.items.length){
      itemsEl.innerHTML = '<div style="padding: 40px 24px; display: flex; flex-direction: column; gap: 12px;">' +
        '<div style="font-family: \'Young Serif\', Georgia, serif; font-size: 21px;">Votre panier est vide.</div>' +
        '<div style="font-size: 14px; color: #5C4B3A;">L\'arbre qui va au salon est par ici.</div>' +
        '<a href="/collections/arbres-a-chat" style="color: #B4532A; font-weight: 600; font-size: 14.5px;">Voir le catalogue →</a></div>';
      return;
    }
    var h = '';
    cart.items.forEach(function(it, idx){
      h += '<div style="padding: 14px 24px; border-bottom: 1px solid #E2D7C3; display: flex; gap: 14px; align-items: flex-start;">' +
        (it.image ? '<img src="' + it.image + '&width=128" alt="" style="width: 64px; height: 64px; object-fit: cover; border-radius: 10px; flex-shrink: 0;">' : '') +
        '<div style="display: flex; flex-direction: column; gap: 6px; flex-grow: 1; min-width: 0;">' +
          '<div style="display: flex; justify-content: space-between; gap: 10px;">' +
            '<a href="' + it.url + '" style="font-size: 14px; font-weight: 700; color: inherit;">' + it.product_title + '</a>' +
            '<span style="font-size: 14px; font-weight: 700; white-space: nowrap;">' + eur(it.final_line_price) + '</span>' +
          '</div>' +
          '<div style="display: flex; align-items: center; gap: 10px;">' +
            '<div style="display: flex; align-items: center; border: 1px solid #E2D7C3; border-radius: 8px;">' +
              '<button data-ch-qty="-1" data-line="' + (idx+1) + '" style="width: 28px; height: 28px; background: none; border: 0; cursor: pointer; font-size: 15px; color: #2B1F14;">−</button>' +
              '<span style="min-width: 22px; text-align: center; font-size: 13.5px; font-weight: 600;">' + it.quantity + '</span>' +
              '<button data-ch-qty="1" data-line="' + (idx+1) + '" style="width: 28px; height: 28px; background: none; border: 0; cursor: pointer; font-size: 15px; color: #2B1F14;">+</button>' +
            '</div>' +
            '<button data-ch-rm data-line="' + (idx+1) + '" aria-label="Retirer" style="background: none; border: 0; cursor: pointer; color: #8A7860; font-size: 12.5px; text-decoration: underline;">Retirer</button>' +
          '</div>' +
        '</div></div>';
    });
    h += '<div style="padding: 14px 24px; border-bottom: 1px solid #E2D7C3; display: flex; gap: 14px; align-items: center; background: #F5EFE6;">' +
      '<div style="width: 64px; height: 64px; border-radius: 10px; background: #EDE4D3; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">' +
        '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15H6.5A2.5 2.5 0 0 0 4 20.5z"></path></svg>' +
      '</div>' +
      '<div style="display: flex; flex-direction: column; gap: 3px; flex-grow: 1;">' +
        '<div style="display: flex; justify-content: space-between; gap: 10px;">' +
          '<a href="/pages/guide-7-premiers-jours" style="font-size: 14px; font-weight: 700; color: inherit;">Guide « Les 7 premiers jours »</a>' +
          '<span style="font-size: 14px; font-weight: 700; color: #2B7A3F;">0,00 €</span>' +
        '</div>' +
        '<span style="font-size: 12px; color: #8A7860;">Pour que l\'arbre soit adopté, pas ignoré</span>' +
        '<span style="font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; color: #B4532A;">INCLUS AVEC CHAQUE ARBRE</span>' +
      '</div></div>';
    itemsEl.innerHTML = h;
  }
  function refresh(){ return fetch('/cart.js').then(function(r){ return r.json(); }).then(render); }
  function openCart(){ refresh().then(function(){ drawer.hidden = false; backdrop.hidden = false; document.body.style.overflow = 'hidden'; }); }
  function closeCart(){ drawer.hidden = true; backdrop.hidden = true; document.body.style.overflow = ''; }
  backdrop.addEventListener('click', closeCart);
  drawer.querySelector('.ch-cart-close').addEventListener('click', closeCart);
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape') closeCart(); });
  itemsEl.addEventListener('click', function(e){
    var b = e.target.closest('[data-ch-qty], [data-ch-rm]');
    if (!b) return;
    var line = parseInt(b.getAttribute('data-line'), 10);
    fetch('/cart.js').then(function(r){ return r.json(); }).then(function(cart){
      var q = b.hasAttribute('data-ch-rm') ? 0 : cart.items[line-1].quantity + parseInt(b.getAttribute('data-ch-qty'), 10);
      return fetch('/cart/change.js', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({ line: line, quantity: Math.max(0, q) }) });
    }).then(function(r){ return r.json(); }).then(render);
  });
  // délégation : les formulaires des fiches arrivent après ce script dans le DOM
  document.addEventListener('click', function(e){
    var a = e.target.closest('a[href="/cart"]');
    if (a) { e.preventDefault(); openCart(); }
  });
  document.addEventListener('submit', function(e){
    var f = e.target.closest('form[action="/cart/add"]');
    if (!f) return;
    e.preventDefault();
    fetch('/cart/add.js', { method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ id: parseInt(f.querySelector('input[name=id]').value, 10), quantity: 1 }) })
    .then(function(){ openCart(); });
  });
})();
</script>
"""

section = f'''{{% comment %}} CHATELIERS header : bandeau, nav, méga panneau, drawer mobile. Généré depuis MegaMenu/MobileMenu (artifact 70276f14), purgé gate/GMC. La maquette fait foi. {{% endcomment %}}
<div class="ch-hd{{% if request.page_type == 'index' %}} ch-hd--overlay{{% endif %}}">

  <div class="ch-hd-bandeau" style="background: #2B1F14; color: #F5EFE6; display: flex; justify-content: center; align-items: center; gap: 16px; padding: 10px 24px; font-size: 13px; letter-spacing: 0.02em;">
    <span style="font-weight: 700; color: #7FC98F;">LIVRAISON OFFERTE</span>
  </div>

  <div class="ch-hd-bar">
   <div class="ch-hd-inner">
    <button class="ch-hd-burger" aria-label="Menu" onclick="document.querySelector('.ch-drawer').style.display='block';document.body.style.overflow='hidden'">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16"></path><path d="M4 12h16"></path><path d="M4 17h16"></path></svg>
    </button>
    <a href="/" class="ch-hd-logo" style="font-family: 'Young Serif', Georgia, serif; font-size: 26px; letter-spacing: 0.12em; color: inherit;">CHATELIERS</a>
    <nav class="ch-hd-nav">
      <div class="ch-hd-item ch-hd-item--mega">
        <a href="/collections/arbres-a-chat" style="color: inherit; display: flex; align-items: center; gap: 6px;"><span>Arbres à chat</span>{CHEV}</a>
      </div>
      <a href="/collections/griffoirs" style="color: inherit;">Griffoirs</a>
      <a href="/pages/guide-maine-coon" style="color: inherit;">Conseils</a>
      <a href="/pages/notre-histoire" style="color: inherit;">Notre histoire</a>
      <a href="/pages/contact" style="color: inherit;">Contact</a>
    </nav>
    <div class="ch-hd-icons">
      <a href="/search" aria-label="Recherche" style="color: inherit;">{SEARCH_SVG}</a>
      <a href="/account" aria-label="Compte" style="color: inherit;" class="ch-hd-account">{ACC_SVG}</a>
      <a href="/cart" aria-label="Panier" style="color: inherit; display: flex; align-items: center; gap: 6px;">{CART_SVG}<span class="ch-cart-count" style="font-size: 13px; font-weight: 600;">{{{{ cart.item_count }}}}</span></a>
    </div>
   </div>
  </div>

  <div class="ch-mega">
{pan}
  </div>
  <div class="ch-mega-backdrop"></div>
{CART_DRAWER}

  <div class="ch-drawer" style="display: none;">
    <div style="position: fixed; inset: 0; z-index: 200; background: #FDFBF7; overflow-y: auto;">
      <div style="background: #F5EFE6; border-bottom: 1px solid #E2D7C3; display: flex; align-items: center; justify-content: space-between; padding: 8px 12px; position: sticky; top: 0; z-index: 2;">
        <button aria-label="Fermer" style="width: 44px; height: 44px; display: flex; align-items: center; justify-content: center; background: none; border: 0; cursor: pointer;" onclick="document.querySelector('.ch-drawer').style.display='none';document.body.style.overflow=''">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12"></path><path d="M18 6L6 18"></path></svg>
        </button>
        <a href="/" style="font-family: 'Young Serif', Georgia, serif; font-size: 22px; letter-spacing: 0.12em; color: #2B1F14;">CHATELIERS</a>
        <a href="/cart" aria-label="Panier" style="width: 44px; height: 44px; display: flex; align-items: center; justify-content: center; position: relative; color: #2B1F14;">
          {CART_SVG}
          <span class="ch-cart-count" style="position: absolute; top: 5px; right: 4px; background: #2B1F14; color: #FDFBF7; font-size: 10.5px; font-weight: 700; min-width: 17px; height: 17px; border-radius: 999px; display: flex; align-items: center; justify-content: center;">{{{{ cart.item_count }}}}</span>
        </a>
      </div>
      <div style="padding: 14px 16px 4px 16px;">
        <a href="/search" style="display: flex; align-items: center; gap: 10px; background: #F5EFE6; border: 1px solid #E2D7C3; border-radius: 10px; padding: 0 14px; height: 48px; color: #8A7860;">
          {SEARCH_SVG}<span style="font-size: 15px;">Chercher un arbre, une pièce</span>
        </a>
      </div>
{nav}
{hist}
{reco}
{reass}
    </div>
  </div>
</div>
<style>
.ch-hd {{ position: relative; z-index: 60; font-family: 'Figtree', 'Avenir Next', 'Segoe UI', sans-serif; }}
.ch-hd-bar {{ position: relative; z-index: 62; background: #F5EFE6; border-bottom: 1px solid #E2D7C3; padding: 22px 0; color: #2B1F14; }}
.ch-hd-inner {{ max-width: 1280px; margin: 0 auto; padding: 0 32px; display: flex; align-items: center; justify-content: space-between; }}
.ch-hd-nav {{ display: flex; gap: 32px; font-size: 15px; font-weight: 500; align-items: center; }}
.ch-hd-nav a {{ text-decoration: none; }}
.ch-hd-icons {{ display: flex; gap: 22px; align-items: center; }}
.ch-hd-icons a {{ text-decoration: none; display: flex; }}
/* Compte masqué : /account renvoie vers la page Shopify hébergée, hors marque, tant que les comptes clients ne sont pas configurés */
.ch-hd-account {{ display: none !important; }}
.ch-hd-burger {{ display: none; background: none; border: 0; color: inherit; cursor: pointer; padding: 0; }}
.ch-hd-logo {{ text-decoration: none; }}
.ch-mega {{ display: none; position: absolute; left: 0; right: 0; top: 100%; z-index: 61; }}
.ch-mega-backdrop {{ display: none; position: fixed; inset: 0; background: rgba(24,16,9,0.45); z-index: 55; }}
.ch-hd--open .ch-mega, .ch-hd--open .ch-mega-backdrop {{ display: block; }}
.ch-hd--open .ch-hd-bar {{ background: #F5EFE6 !important; color: #2B1F14 !important; border-bottom: 1px solid #E2D7C3; }}
.ch-hd--open .ch-hd-bar .ch-hd-logo {{ color: #2B1F14 !important; }}
.ch-mega {{ color: #2B1F14; }}
.ch-mega a {{ text-decoration: none; }}
.ch-drawer {{ color: #2B1F14; }}
.ch-drawer a {{ text-decoration: none; }}
/* accueil : header par-dessus le hero */
.ch-hd--overlay .ch-hd-bar {{ position: absolute; z-index: 62; left: 0; right: 0; background: transparent; border-bottom: 0; color: #FDFBF7; }}
.ch-hd--overlay .ch-hd-bar .ch-hd-logo {{ color: #FDFBF7; }}
@media (max-width: 767px) {{
  .ch-hd-bar {{ padding: 10px 14px; }}
  .ch-hd-inner {{ display: grid; grid-template-columns: auto minmax(0, 1fr) auto; column-gap: 10px; align-items: center; padding: 0; }}
  .ch-hd-logo {{ justify-self: center; font-size: 20px !important; letter-spacing: 0.08em !important; white-space: nowrap; }}
  .ch-hd-burger {{ justify-self: start; display: flex; }}
  .ch-hd-icons {{ justify-self: end; gap: 16px; flex-shrink: 0; }}
  .ch-hd-nav {{ display: none; }}
  .ch-hd-account {{ display: none; }}
  .ch-mega {{ display: none !important; }}
}}
@media (max-width: 359px) {{
  .ch-hd-logo {{ font-size: 17px !important; letter-spacing: 0.05em !important; }}
  .ch-hd-icons {{ gap: 13px; }}
}}
@media (min-width: 768px) {{ .ch-drawer {{ display: none !important; }} }}
{DRAWER_CSS}
</style>
<script>
(function(){{
  var hd = document.querySelector('.ch-hd');
  var item = hd.querySelector('.ch-hd-item--mega');
  var mega = hd.querySelector('.ch-mega');
  var back = hd.querySelector('.ch-mega-backdrop');
  var t;
  var bar = hd.querySelector('.ch-hd-bar');
  function open(){{
    clearTimeout(t);
    mega.style.top = (bar.offsetTop + bar.offsetHeight) + 'px';
    hd.classList.add('ch-hd--open');
  }}
  function close(){{ t = setTimeout(function(){{ hd.classList.remove('ch-hd--open'); }}, 160); }}
  if (item) {{
    item.addEventListener('mouseenter', open);
    item.addEventListener('mouseleave', close);
    mega.addEventListener('mouseenter', open);
    mega.addEventListener('mouseleave', close);
    back.addEventListener('click', function(){{ hd.classList.remove('ch-hd--open'); }});
    document.addEventListener('keydown', function(e){{ if (e.key === 'Escape') hd.classList.remove('ch-hd--open'); }});
  }}
}})();
</script>
{{% schema %}}
{{ "name": "CH Header", "settings": [] }}
{{% endschema %}}
'''
section = section.replace('{% schema %}', DRAWER_JS + '\n{% schema %}')
open(f"{SP}/theme_out/sections/ch-header.liquid", "w", encoding="utf-8").write(section)
# contrôles
bad = [x for x in ["ÉCONOMISEZ", "line-through", "165 cm", "04 j", "fin dans", "-28 %", "JUSQU'À"] if x in section]
import re as _re
o, c = len(_re.findall(r'<div\b', section)), section.count('</div>')
a, ac = len(_re.findall(r'<a\b', section)), section.count('</a>')
print("ch-header:", len(section), "octets · interdits:", bad or "aucun", f"· div {o}/{c} · a {a}/{ac}")
