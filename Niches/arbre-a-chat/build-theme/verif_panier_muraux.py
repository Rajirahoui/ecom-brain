#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tache 9 : epreuve de panier reel pour la famille MURAUX, jamais testee aux
taches 3/5/6 (qui couvraient arbres, griffoirs et pieces). CH-REMISE-MURAUX
a ete cree et verifie structurellement (verif_remises.py) mais jamais eprouve
au panier reel. Meme methode que test_panier_formules.py : Chrome headless
dedie, profil et port propres (/tmp/cdp-muraux, port 9411), theme d'apercu
uniquement, une seule navigation, clic reel (hit-test), jamais .click().

Cas : parcours-mural-5-elements, palier essentiel (ajoute hamac-mural).
Attendu (paliers.py / spec §3) : barre 198,90, economie 24,95, pack 173,95.

Usage : python3 verif_panier_muraux.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

BASE = "https://chateliers.com"
PREVIEW_THEME = "199961215359"
PORT = 9411
PROFIL = "/tmp/cdp-muraux"

JS_ESPION = """
(function(){
  window.__payload = null;
  if (window.__chFetchSpyPose) return;
  window.__chFetchSpyPose = true;
  var vrai = window.fetch;
  window.fetch = function(u, o){
    if (String(u).indexOf('/cart/add.js') >= 0 && o && o.body) {
      try { window.__payload = JSON.parse(o.body); } catch (e) {}
    }
    return vrai.apply(this, arguments);
  };
})();
"""

JS_POINT = """
(function(){
  return new Promise(function(resolve){
    var el = document.querySelector(%s);
    if (!el) { resolve(null); return; }
    el.scrollIntoView({block: 'center', inline: 'center', behavior: 'instant'});
    requestAnimationFrame(function(){
      requestAnimationFrame(function(){
        var r = el.getBoundingClientRect();
        var x = r.left + r.width / 2, y = r.top + r.height / 2;
        var top = document.elementFromPoint(x, y);
        var couvert = !(top === el || (el.contains && el.contains(top)) || (top && top.contains && top.contains(el)));
        resolve({x: x, y: y, couvert: couvert,
                 topInfo: top ? (top.tagName + '.' + (top.className || '')) : null});
      });
    });
  });
})();
"""


def point_de_clic(ch, selector):
    return ch.js(JS_POINT % json.dumps(selector))


def clic_reel(ch, selector, note=""):
    p = point_de_clic(ch, selector)
    if not p:
        raise RuntimeError(f"introuvable : {selector} {note}")
    if p["couvert"]:
        raise RuntimeError(f"couvert par {p['topInfo']} au point de clic : {selector} {note}")
    x, y = p["x"], p["y"]
    ch.cmd("Input.dispatchMouseEvent", type="mouseMoved", x=x, y=y)
    ch.cmd("Input.dispatchMouseEvent", type="mousePressed", x=x, y=y, button="left", clickCount=1)
    time.sleep(0.05)
    ch.cmd("Input.dispatchMouseEvent", type="mouseReleased", x=x, y=y, button="left", clickCount=1)
    time.sleep(0.15)
    return p


def choisir_palier(ch, cle):
    clic_reel(ch, f'label.ch-formule[data-ch-cle="{cle}"] .ch-dot', f"palier {cle}")
    time.sleep(0.5)
    coche = ch.js('(function(){var r=document.querySelector(\'input[name="ch-formule"]:checked\'); return r?r.value:null;})()')
    if coche != cle:
        raise RuntimeError(f"palier {cle} clique mais le radio coche vaut {coche!r}")


def fermer_tiroir(ch):
    ch.js("(function(){var d=document.querySelector('.ch-cart-drawer'); if(d && d.open) d.close();})()")
    time.sleep(0.3)


def vider_panier(ch):
    fermer_tiroir(ch)
    return ch.js("fetch('/cart/clear.js', {method:'POST'}).then(function(r){return r.json();})")


def lire_panier(ch, tentatives=3):
    for i in range(tentatives):
        panier = ch.js("fetch('/cart.js').then(function(r){return r.json();})")
        if isinstance(panier, dict) and "item_count" in panier:
            return panier
        time.sleep(2.0)
    return panier


def ajouter_au_panier(ch):
    ch.js(JS_ESPION)
    clic_reel(ch, '.ch-add-form button[type="submit"]', "bouton d'achat")
    time.sleep(1.3)
    payload = ch.js("window.__payload")
    panier = lire_panier(ch)
    return payload, panier


def main():
    ch = Chrome(port=PORT, profile=PROFIL)
    try:
        ch.emulate(1280, 900, dpr=1, mobile=False)
        ch.goto(f"{BASE}/products/parcours-mural-5-elements?preview_theme_id={PREVIEW_THEME}", wait=5)

        theme_rendu = ch.js("(function(){try{return String(Shopify.theme.id);}catch(e){return null;}})()")
        if theme_rendu != PREVIEW_THEME:
            raise RuntimeError(f"theme rendu {theme_rendu!r}, attendu {PREVIEW_THEME}")

        vider_panier(ch)
        time.sleep(0.5)
        choisir_palier(ch, "essentiel")
        payload, panier = ajouter_au_panier(ch)

        print("theme rendu:", theme_rendu)
        print("payload:", json.dumps(payload, ensure_ascii=False))
        print("panier:", json.dumps(panier, ensure_ascii=False, indent=2))

        vider_panier(ch)
        apres = lire_panier(ch)
        print("panier final (doit etre vide) item_count =", apres.get("item_count"))

        # Assertions
        assert isinstance(panier, dict) and "item_count" in panier, f"/cart.js illisible : {panier!r}"
        assert panier["item_count"] == 2, f"item_count {panier['item_count']} != 2"
        total = panier["total_price"]
        attendu = 17395  # 173,95 EUR en centimes, paliers.py / spec section 3
        print(f"\ntotal_price observe = {total} (attendu {attendu}) -> {'CONFORME' if total == attendu else 'ECART'}")
        assert total == attendu, f"total_price {total} != attendu {attendu}"
        print("\nOK : le panier reel de la famille muraux egale le prix affiche.")
        return 0
    finally:
        ch.close()


if __name__ == "__main__":
    sys.exit(main())
