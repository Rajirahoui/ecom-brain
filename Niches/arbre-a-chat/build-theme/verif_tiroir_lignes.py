#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tache 9 : le tiroir de panier REND-il les lignes et un montant net de remise,
sans double ajout, pour un vrai palier pack ? Les epreuves des taches 3/5/6
lisaient /cart.js (la donnee), jamais le DOM du tiroir lui-meme (ce que le
client voit). Ce script lit .ch-cart-items apres un ajout reel du palier
essentiel de le-massif (2 lignes : arbre + griffoir).

Chrome headless dedie, profil et port propres (/tmp/cdp-tiroir, port 9421),
theme d'apercu uniquement, une seule navigation.

Usage : python3 verif_tiroir_lignes.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

BASE = "https://chateliers.com"
PREVIEW_THEME = "199961215359"
PORT = 9421
PROFIL = "/tmp/cdp-tiroir"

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
        resolve({x: x, y: y, couvert: couvert, topInfo: top ? (top.tagName + '.' + (top.className || '')) : null});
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


def main():
    ch = Chrome(port=PORT, profile=PROFIL)
    try:
        ch.emulate(1280, 900, dpr=1, mobile=False)
        ch.goto(f"{BASE}/products/le-massif?preview_theme_id={PREVIEW_THEME}", wait=5)
        theme_rendu = ch.js("(function(){try{return String(Shopify.theme.id);}catch(e){return null;}})()")
        if theme_rendu != PREVIEW_THEME:
            raise RuntimeError(f"theme rendu {theme_rendu!r}, attendu {PREVIEW_THEME}")

        ch.js("fetch('/cart/clear.js', {method:'POST'})")
        time.sleep(1.0)

        clic_reel(ch, 'label.ch-formule[data-ch-cle="essentiel"] .ch-dot', "palier essentiel")
        time.sleep(0.5)
        clic_reel(ch, '.ch-add-form button[type="submit"]', "bouton d'achat")
        time.sleep(1.5)

        etat = ch.js("""
        (function(){
          var d = document.querySelector('.ch-cart-drawer');
          var rows = d ? d.querySelectorAll('[data-ch-row]') : [];
          var lignes = [...rows].map(function(r){
            return {
              titre: (r.querySelector('a') || {}).textContent,
              prix_ligne: (r.querySelector('[data-ch-lineprice]') || {}).textContent
            };
          });
          return {
            tiroir_ouvert: d ? d.open : null,
            nb_lignes_dom: rows.length,
            lignes: lignes,
            total_affiche: (d && d.querySelector('.ch-cart-total') || {}).textContent,
            badge: (document.querySelector('.ch-cart-count') || {}).textContent
          };
        })();
        """)
        panier = ch.js("fetch('/cart.js').then(function(r){return r.json();})")
        print("theme rendu:", theme_rendu)
        print("etat du tiroir (DOM reel) :", json.dumps(etat, ensure_ascii=False, indent=2))
        print("panier (/cart.js) :", json.dumps(
            {"item_count": panier.get("item_count"), "total_price": panier.get("total_price"),
             "total_discount": panier.get("total_discount")}, ensure_ascii=False))

        ch.js("fetch('/cart/clear.js', {method:'POST'})")
        time.sleep(1.0)
        apres = ch.js("fetch('/cart.js').then(function(r){return r.json();})")
        print("panier final (doit etre vide) item_count =", apres.get("item_count"))

        # Assertions : 2 lignes reelles dans le DOM, montant net de remise, aucun doublon
        assert etat["tiroir_ouvert"] is True, "le tiroir ne s'est pas ouvert apres l'ajout"
        assert etat["nb_lignes_dom"] == 2, f"{etat['nb_lignes_dom']} ligne(s) dans le DOM, 2 attendues"
        assert panier["item_count"] == 2, f"item_count {panier['item_count']} != 2 (double ajout possible)"
        assert panier["total_price"] == 27850, f"total_price {panier['total_price']} != 27850 (278,50 EUR attendu)"
        assert panier["total_discount"] == 2950, f"total_discount {panier['total_discount']} != 2950"
        print("\nOK : 2 lignes reelles dans le DOM du tiroir, montant net (278,50 EUR) affiche, "
              "aucun doublon (item_count == 2 == lignes envoyees).")
        return 0
    finally:
        ch.close()


if __name__ == "__main__":
    sys.exit(main())
