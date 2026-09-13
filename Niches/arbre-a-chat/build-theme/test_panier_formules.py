#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Epreuve navigateur, tache 5 : le palier choisi part au panier en lignes reelles.

Pilote un Chrome headless dedie (_Scripts/cdp_headless.py), profil et port
propres (jamais le profil partage de Raji) : /tmp/cdp-panier, port 9381.
Vise systematiquement le theme d'apercu 199961215359, jamais le live : la
premiere navigation porte ?preview_theme_id=..., la session garde ensuite
l'apercu sur les pages suivantes.

Le clic sur le bouton d'achat passe par un hit-test reel (elementFromPoint
puis Input.dispatchMouseEvent), jamais par .click() : un bouton recouvert
par le bandeau de consentement repond a .click() alors qu'un client ne peut
pas l'atteindre (memoire "tester-un-cta-headless-hit-test"). Le changement
de palier (radio) suit la meme regle. Le changement de variante (select
natif, imposible a piloter par coordonnees en headless) pose .value et
declenche 'change' directement : c'est l'evenement que le JS du site ecoute.

Quatre cas, chacun : payload intercepte avant /cart/add.js + contenu du
panier lu par /cart.js juste apres. Panier vide avant le premier cas et
apres le dernier. Une seule navigation par page produit : le changement de
palier ou de variante est un clic cote client, jamais un rechargement
(memoire "shopify-throttle-les-rechargements-headless" : une seule
navigation par viewport).

Usage : python3 test_panier_formules.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

BASE = "https://chateliers.com"
PREVIEW_THEME = "199961215359"
PORT = 9381
PROFIL = "/tmp/cdp-panier"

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
    // Le vrai scroller de chateliers.com est .page-wrapper (body en overflow
    // hidden, memoire "chateliers-scroller-page-wrapper"), avec scroll-behavior
    // smooth sur <html> : sans behavior:'instant' explicite, scrollIntoView()
    // anime au lieu de sauter, et la lecture qui suit voit encore la position
    // d'avant (constate au premier essai : elementFromPoint hors viewport,
    // donc couvert-par-null a tort). 'instant' rend le saut synchrone.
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
    """Hit-test puis clic reel (CDP Input.dispatchMouseEvent), jamais .click()."""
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
    """Clic reel sur le point decoratif (.ch-dot) du palier : premier du DOM
    (la branche desktop est rendue avant la mobile dans les deux gabarits),
    donc toujours celle visible au viewport desktop utilise ici. La pause qui
    suit laisse la transition CSS de l'accordeon se terminer (max-height,
    240ms) avant tout autre clic : sinon le bouton d'achat, repositionne par
    l'ouverture/fermeture des cartes, est vise a une coordonnee perimee entre
    le calcul du point et l'envoi reel du clic (constate au premier essai)."""
    clic_reel(ch, f'label.ch-formule[data-ch-cle="{cle}"] .ch-dot', f"palier {cle}")
    time.sleep(0.5)
    coche = ch.js('(function(){var r=document.querySelector(\'input[name="ch-formule"]:checked\'); return r?r.value:null;})()')
    if coche != cle:
        raise RuntimeError(f"palier {cle} clique mais le radio coche vaut {coche!r}")


def choisir_variante(ch, cle, sous_chaine_titre):
    """Pas un clic : un <select> natif se pilote mal par coordonnees en headless.
    On pose .value et on declenche 'change' nous-memes, exactement l'evenement
    que le JS du site ecoute (document.addEventListener('change', ...))."""
    r = ch.js("""
    (function(){
      var sel = document.querySelector('label.ch-formule[data-ch-cle="%s"] select.ch-variante-select');
      if (!sel) return null;
      var opt = null;
      for (var i = 0; i < sel.options.length; i++) {
        if (sel.options[i].textContent.indexOf(%s) >= 0) { opt = sel.options[i]; break; }
      }
      if (!opt) return null;
      sel.value = opt.value;
      sel.dispatchEvent(new Event('change', {bubbles: true}));
      return {value: sel.value, text: opt.textContent};
    })();
    """ % (cle, json.dumps(sous_chaine_titre)))
    if not r:
        raise RuntimeError(f"variante '{sous_chaine_titre}' introuvable sur le palier {cle}")
    return r


def fermer_tiroir(ch):
    """Un ajout reussi ouvre le tiroir (openCart(true), ch-header.liquid) : sans le
    refermer, il reste au-dessus de la page et couvre le bouton d'achat du cas
    suivant (constate : 'couvert par DIV.ch-cart-items'). <dialog>.close() est
    synchrone, pas besoin d'attendre une transition."""
    ch.js("(function(){var d=document.querySelector('.ch-cart-drawer'); if(d && d.open) d.close();})()")
    time.sleep(0.3)


def vider_panier(ch):
    fermer_tiroir(ch)
    return ch.js("fetch('/cart/clear.js', {method:'POST'}).then(function(r){return r.json();})")


def lire_panier(ch):
    return ch.js("fetch('/cart.js').then(function(r){return r.json();})")


def ajouter_au_panier(ch):
    ch.js(JS_ESPION)  # (re)pose l'espion : idempotent, sans effet si deja pose
    coche = ch.js('(function(){var r=document.querySelector(\'input[name="ch-formule"]:checked\'); return r?r.value:null;})()')
    print("  palier coche avant le clic d'achat:", coche)
    clic_reel(ch, '.ch-add-form button[type="submit"]', "bouton d'achat")
    time.sleep(1.3)  # laisser /cart/add.js et le refresh() du panier se terminer
    payload = ch.js("window.__payload")
    panier = lire_panier(ch)
    return payload, panier


def executer_cas(ch, nom, interagir=None):
    # Espacement volontaire des appels reseau (clear/add/cart) : memoire
    # "storefront-429-lu-comme-une-page-vide" (Cloudflare challenge un rythme
    # trop serre de mutations panier ; ca se lit comme un panier vide, jamais
    # comme une erreur explicite). Mieux vaut un cas lent qu'un 429 muet.
    print(f"\n=== {nom} ===")
    time.sleep(2.0)
    vider_panier(ch)
    time.sleep(0.5)
    if interagir:
        interagir()
    payload, panier = ajouter_au_panier(ch)
    print("payload:", json.dumps(payload, ensure_ascii=False))
    # Un /cart.js qui ne ressemble pas a un panier (pas de item_count) ou dont le
    # compte ne correspond pas a ce qu'on vient d'envoyer est un echec silencieux
    # (429 Cloudflare notamment, voir memoire "storefront-429-lu-comme-une-page-vide") :
    # on le crie plutot que de le rendre comme un panier vide legitime.
    if not isinstance(panier, dict) or "item_count" not in panier:
        raise RuntimeError(f"/cart.js ne rend pas un panier exploitable (429 probable) : {panier!r}")
    attendu = len(payload["items"]) if payload and payload.get("items") else 1
    if panier.get("item_count") != attendu:
        raise RuntimeError(
            f"item_count du panier ({panier.get('item_count')}) != lignes envoyees ({attendu}) "
            f"-- echec silencieux probable. payload={payload!r} panier={panier!r}")
    lignes = [{"title": l["title"], "price": l["price"], "quantity": l["quantity"],
               "variant_id": l["variant_id"]} for l in panier.get("items", [])]
    print("panier items:", json.dumps(lignes, ensure_ascii=False))
    print("panier total_price:", panier.get("total_price"), "item_count:", panier.get("item_count"))
    return {"payload": payload, "panier_items": lignes,
            "total_price": panier.get("total_price"), "item_count": panier.get("item_count")}


def main():
    ch = Chrome(port=PORT, profile=PROFIL)
    try:
        ch.emulate(1280, 900, dpr=1, mobile=False)
        ch.goto(f"{BASE}/?preview_theme_id={PREVIEW_THEME}", wait=4)
        ch.js(JS_ESPION)

        resultats = {}

        ch.goto(f"{BASE}/products/le-massif", wait=5)
        resultats["massif-seul"] = executer_cas(ch, "le-massif, palier seul")
        resultats["massif-essentiel"] = executer_cas(
            ch, "le-massif, palier essentiel", lambda: choisir_palier(ch, "essentiel"))
        resultats["massif-durable"] = executer_cas(
            ch, "le-massif, palier durable", lambda: choisir_palier(ch, "durable"))

        ch.goto(f"{BASE}/products/poteau-sisal-de-rechange", wait=5)

        def palier_et_variante():
            choisir_palier(ch, "essentiel")
            time.sleep(0.3)
            choisir_variante(ch, "essentiel", "Lot de 4")
            time.sleep(0.3)

        resultats["poteau-essentiel-lot4"] = executer_cas(
            ch, "poteau-sisal-de-rechange, palier essentiel, lot de 4", palier_et_variante)

        vider_panier(ch)
        apres = lire_panier(ch)
        print("\npanier final (doit etre vide) : item_count =", apres.get("item_count"))
        resultats["_panier_final_item_count"] = apres.get("item_count")

        print("\n\n=== JSON complet ===")
        print(json.dumps(resultats, ensure_ascii=False, indent=2))
        return resultats
    finally:
        ch.close()


if __name__ == "__main__":
    main()
