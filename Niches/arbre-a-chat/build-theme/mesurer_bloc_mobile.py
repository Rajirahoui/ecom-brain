#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tache 9, etape 2 : remesure le bloc formules REEL a 390 px, sur le theme d'apercu.

Chrome headless dedie (_Scripts/cdp_headless.py), profil et port propres,
JAMAIS le profil partage de Raji : /tmp/cdp-mesure, port 9401. Viewport
390 x 844. Une seule navigation par fiche (memoire
shopify-throttle-les-rechargements-headless) : le passage de "repos" a
"palier haut" se fait par un clic reel sur le radio du palier le plus cher,
jamais par un rechargement.

Cinq fiches, une par famille :
  - le-massif            (Massif, gabarit bespoke ch-fiche.liquid, 3 paliers,
                           palier haut = durable)
  - arbre-a-chat-170-cm-multi-niveaux  (arbres, ch-fiche-produit.liquid, palier haut = essentiel)
  - griffoir-vertical-42-cm-base-stable (griffoirs, palier haut = essentiel)
  - parcours-mural-5-elements           (muraux, palier haut = essentiel)
  - poteau-sisal-de-rechange             (pieces, palier haut = essentiel)

Pour chaque fiche, dans le conteneur mobile (.ch-mob, celui que le CSS rend
visible a 390 px) : hauteur de [data-ch-bloc="formules"], position du bouton
d'achat ([data-ch-bloc="achat"] ou, sur le gabarit du Massif qui ne pose pas
cet attribut, .ch-add-form button[type=submit]) depuis le haut du bloc.

Usage : python3 mesurer_bloc_mobile.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

BASE = "https://chateliers.com"
PREVIEW_THEME = "199961215359"
PORT = 9401
PROFIL = "/tmp/cdp-mesure"

FICHES = [
    ("le-massif", "durable"),
    ("arbre-a-chat-170-cm-multi-niveaux", "essentiel"),
    ("griffoir-vertical-42-cm-base-stable", "essentiel"),
    ("parcours-mural-5-elements", "essentiel"),
    ("poteau-sisal-de-rechange", "essentiel"),
]

JS_MESURE = """
(function(){
  var scope = document.querySelector('.ch-mob');
  if (!scope) return {erreur: 'aucun .ch-mob'};
  var bloc = scope.querySelector('[data-ch-bloc="formules"]');
  if (!bloc) return {erreur: 'aucun [data-ch-bloc=formules] dans .ch-mob'};
  var btn = scope.querySelector('[data-ch-bloc="achat"]')
         || scope.querySelector('.ch-add-form button[type="submit"]');
  if (!btn) return {erreur: 'aucun bouton d\\'achat dans .ch-mob'};
  var rb = bloc.getBoundingClientRect();
  var rp = btn.getBoundingClientRect();
  return {
    hauteur_bloc: Math.round(rb.height),
    bouton_depuis_haut_bloc: Math.round(rp.top - rb.top),
    bouton_top_viewport: Math.round(rp.top)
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


def choisir_palier_mobile(ch, cle):
    """Clic reel sur le point du palier, dans la colonne .ch-mob (celle visible
    a 390 px). Attend la transition CSS de l'accordeon (240ms) avant de lire."""
    clic_reel(ch, f'.ch-mob label.ch-formule[data-ch-cle="{cle}"] .ch-dot', f"palier {cle} (mobile)")
    time.sleep(0.5)
    coche = ch.js(
        "(function(){var s=document.querySelector('.ch-mob');"
        "var r=s.querySelector('input.ch-formule-radio:checked'); return r?r.value:null;})()")
    if coche != cle:
        raise RuntimeError(f"palier {cle} clique (mobile) mais le radio coche vaut {coche!r}")


def main():
    ch = Chrome(port=PORT, profile=PROFIL)
    resultats = []
    try:
        ch.emulate(390, 844, dpr=2, mobile=True)
        for i, (handle, cle_haute) in enumerate(FICHES):
            url = f"{BASE}/products/{handle}"
            if i == 0:
                url += f"?preview_theme_id={PREVIEW_THEME}"  # pose le cookie d'apercu
            print(f"\n=== {handle} ===")
            ch.goto(url, wait=5)  # UNE seule navigation pour toute la fiche

            theme_rendu = ch.js("(function(){try{return String(Shopify.theme.id);}catch(e){return null;}})()")
            if theme_rendu != PREVIEW_THEME:
                raise RuntimeError(
                    f"{handle} : theme rendu {theme_rendu!r}, attendu {PREVIEW_THEME} "
                    f"(le cookie d'apercu ne semble pas tenir)")

            repos = ch.js(JS_MESURE)
            print("  repos :", repos)

            choisir_palier_mobile(ch, cle_haute)
            haut = ch.js(JS_MESURE)
            print(f"  palier {cle_haute} :", haut)

            resultats.append({
                "handle": handle, "palier_haut": cle_haute, "theme_rendu": theme_rendu,
                "repos": repos, "palier_haut_mesure": haut,
            })
        print("\n\n=== JSON complet ===")
        print(json.dumps(resultats, ensure_ascii=False, indent=2))
        return resultats
    finally:
        ch.close()


if __name__ == "__main__":
    main()
