#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Epreuve navigateur, tache 6 : fibre et lot du poteau choisis dans la ligne.

Pilote un Chrome headless dedie (_Scripts/cdp_headless.py), profil et port
propres (jamais un profil partage) : /tmp/cdp-fibre, port 9391. Vise
systematiquement le theme d'apercu 199961215359, jamais le live : la premiere
navigation porte ?preview_theme_id=..., la session garde ensuite l'apercu sur
la page suivante. Une seule navigation par page (memoire
"shopify-throttle-les-rechargements-headless") : le changement de palier, de
fibre ou de lot est un clic ou un select cote client, jamais un rechargement ;
le passage de 390 px a 1280 px est un simple changement de viewport (CDP
Emulation.setDeviceMetricsOverride), pas une navigation.

Le clic sur un palier (le point .ch-dot) et sur le bouton d'achat passe par un
hit-test reel (elementFromPoint puis Input.dispatchMouseEvent), jamais par
.click() (memoire "tester-un-cta-headless-hit-test"). Les deux <select> de
substitut (fibre, lot) sont des selects natifs : comme pour le selecteur de
variante de la tache 5, on pose .value et on declenche 'change' nous-memes,
un select ne se pilote pas de facon fiable par coordonnees en headless.

Chaque interaction est cantonnee A LA COLONNE (.ch-desk ou .ch-mob) testee :
jamais un document.querySelector sans portee, exactement le defaut corrige
juste avant cette tache (recalcVariante, recalcSubstitut).

Usage : python3 test_substituts_poteau.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

BASE = "https://chateliers.com"
PREVIEW_THEME = "199961215359"
PORT = 9391
PROFIL = "/tmp/cdp-fibre"

# Table de reference du brief (2026-09-13), independante du calcul du site :
# une valeur tapee a la main contre une valeur lue au navigateur.
ATTENDU = {
    "À l'unité": {"barre": "322,90 €", "prix": "293,40 €"},
    "Lot de 2":  {"barre": "335,90 €", "prix": "306,40 €"},
    "Lot de 4":  {"barre": "357,90 €", "prix": "328,40 €"},
}

# Identifiants de variante releves independamment cote Admin API (hors
# storefront), pour la cross-verification des payloads /cart/add.js.
VARIANT_JUTE_LOT4 = 58415694905727
VARIANT_VERT_UNITE = 58415694610815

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


def choisir_palier(ch, scope, cle):
    """Clic reel sur le point decoratif (.ch-dot) du palier, cantonne a `scope`
    (.ch-desk ou .ch-mob) : jamais le premier du document, la meme regle que
    recalcVariante()/recalcSubstitut() cote client."""
    clic_reel(ch, f'{scope} label.ch-formule[data-ch-cle="{cle}"] .ch-dot', f"palier {cle} ({scope})")
    time.sleep(0.5)
    coche = ch.js(
        '(function(){var r=document.querySelector(\'%s input[name="ch-formule"]:checked\'); '
        'return r?r.value:null;})()' % scope)
    if coche != cle:
        raise RuntimeError(f"palier {cle} clique mais {scope} a {coche!r} coche")


def choisir_substitut(ch, scope, quel, sous_chaine):
    """Pose .value sur le <select data-ch-substitut="fibre|lot"> de la ligne du
    poteau (colonne `scope`) et declenche 'change' nous-memes : exactement
    l'evenement que le JS du site ecoute (document.addEventListener('change'))."""
    r = ch.js("""
    (function(){
      var sel = document.querySelector('%s label.ch-formule[data-ch-cle="durable"] select[data-ch-substitut="%s"]');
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
    """ % (scope, quel, json.dumps(sous_chaine)))
    if not r:
        raise RuntimeError(f"{quel} '{sous_chaine}' introuvable ({scope})")
    return r


def lire_durable(ch, scope):
    """Barre/prix affiches, vignette et combinaison choisie sur la carte
    'durable' de la colonne `scope`."""
    return ch.js("""
    (function(){
      var carte = document.querySelector('%s label.ch-formule[data-ch-cle="durable"]');
      if (!carte) return null;
      var prix = carte.querySelector('.ch-formule-prix');
      var barre = carte.querySelector('.ch-formule-barre');
      var img = carte.querySelector('.ch-substitut-img');
      var selFibre = carte.querySelector('select[data-ch-substitut="fibre"]');
      var selLot = carte.querySelector('select[data-ch-substitut="lot"]');
      return {
        prix: prix ? prix.textContent : null,
        barre: barre ? barre.textContent : null,
        img: img ? img.src : null,
        fibre: selFibre ? selFibre.value : null,
        lot: selLot ? selLot.value : null
      };
    })();
    """ % scope)


def compter_selecteurs_par_palier(ch):
    """Combien de select[data-ch-substitut] par cle de palier, toutes colonnes
    confondues (desk + mob) : preuve que seul 'durable' en porte (2 par
    colonne x 2 colonnes = 4), aucun autre palier / aucune autre fiche."""
    return ch.js("""
    (function(){
      var out = {};
      document.querySelectorAll('label.ch-formule').forEach(function(c){
        var cle = c.getAttribute('data-ch-cle');
        var n = c.querySelectorAll('select[data-ch-substitut]').length;
        out[cle] = (out[cle] || 0) + n;
      });
      return out;
    })();
    """)


def fermer_tiroir(ch):
    ch.js("(function(){var d=document.querySelector('.ch-cart-drawer'); if(d && d.open) d.close();})()")
    time.sleep(0.3)


def vider_panier(ch):
    fermer_tiroir(ch)
    return ch.js("fetch('/cart/clear.js', {method:'POST'}).then(function(r){return r.json();})")


def lire_panier(ch, tentatives=3):
    """Un /cart.js qui rend {} (ni item_count, ni items) est le signe d'un
    ralentissement Cloudflare (memoire "storefront-429-lu-comme-une-page-vide"),
    pas d'un panier legitimement vide : un panier vide reel rend quand meme
    item_count: 0. On patiente et on relit plutot que de crier a la premiere
    reponse creuse."""
    for essai in range(tentatives):
        panier = ch.js("fetch('/cart.js').then(function(r){return r.json();})")
        if isinstance(panier, dict) and "item_count" in panier:
            return panier
        if essai < tentatives - 1:
            print(f"  /cart.js creux ({panier!r}), nouvelle tentative dans 3s...")
            time.sleep(3.0)
    return panier


def ajouter_au_panier(ch, scope):
    ch.js(JS_ESPION)  # (re)pose l'espion : idempotent, sans effet si deja pose
    coche = ch.js(
        '(function(){var r=document.querySelector(\'%s input[name="ch-formule"]:checked\'); '
        'return r?r.value:null;})()' % scope)
    print(f"  palier coche avant le clic d'achat ({scope}):", coche)
    clic_reel(ch, f'{scope} .ch-add-form button[type="submit"]', f"bouton d'achat ({scope})")
    time.sleep(2.0)
    payload = ch.js("window.__payload")
    panier = lire_panier(ch)
    return payload, panier


def main():
    ch = Chrome(port=PORT, profile=PROFIL)
    resultats = {}
    try:
        ch.emulate(390, 900, dpr=2, mobile=True)
        ch.goto(f"{BASE}/?preview_theme_id={PREVIEW_THEME}", wait=4)
        ch.js(JS_ESPION)

        ch.goto(f"{BASE}/products/le-massif", wait=5)
        ch.js(JS_ESPION)

        # --- le selecteur n'existe que sur le composant qui declare des substituts ---
        compte = compter_selecteurs_par_palier(ch)
        resultats["selecteurs_par_palier"] = compte
        print("selecteurs par palier (desk+mob confondus):", compte)
        for cle, n in compte.items():
            if cle == "durable":
                assert n == 4, f"durable : {n} select(s) de substitut, 4 attendus (2 x desk+mob)"
            else:
                assert n == 0, f"{cle} porte {n} select(s) de substitut, 0 attendus"

        # ======================== 390 px : branche mobile ========================
        SCOPE_MOB = ".ch-mob"
        choisir_palier(ch, SCOPE_MOB, "durable")
        defaut_mob = lire_durable(ch, SCOPE_MOB)
        resultats["mobile_defaut"] = defaut_mob
        print("390px, combinaison par defaut:", defaut_mob)
        assert defaut_mob["fibre"] == "poteau-sisal-de-rechange", "la fibre par defaut n'est pas l'ecru"
        assert defaut_mob["lot"] == "Lot de 2", "le lot par defaut n'est pas Lot de 2"
        assert defaut_mob["barre"] == ATTENDU["Lot de 2"]["barre"]
        assert defaut_mob["prix"] == ATTENDU["Lot de 2"]["prix"]

        lots_mob = {}
        for lot in ("À l'unité", "Lot de 2", "Lot de 4"):
            choisir_substitut(ch, SCOPE_MOB, "lot", lot)
            time.sleep(0.2)
            etat = lire_durable(ch, SCOPE_MOB)
            lots_mob[lot] = etat
            attendu = ATTENDU[lot]
            assert etat["barre"] == attendu["barre"], f"390px {lot} : barre {etat['barre']} != {attendu['barre']}"
            assert etat["prix"] == attendu["prix"], f"390px {lot} : prix {etat['prix']} != {attendu['prix']}"
            print(f"  390px {lot}: barre={etat['barre']} prix={etat['prix']}")
        resultats["mobile_lots"] = lots_mob

        # Fibre : aucun montant ne bouge, la vignette change.
        choisir_substitut(ch, SCOPE_MOB, "lot", "Lot de 4")
        time.sleep(0.2)
        avant_mob = lire_durable(ch, SCOPE_MOB)
        choisir_substitut(ch, SCOPE_MOB, "fibre", "Jute")
        time.sleep(0.2)
        apres_mob = lire_durable(ch, SCOPE_MOB)
        resultats["mobile_fibre_change"] = {"avant": avant_mob, "apres": apres_mob}
        print("390px, ecru->jute (lot de 4 fixe):", avant_mob, "->", apres_mob)
        assert apres_mob["barre"] == avant_mob["barre"], "changer de fibre a change le barre"
        assert apres_mob["prix"] == avant_mob["prix"], "changer de fibre a change le prix"
        assert apres_mob["img"] and apres_mob["img"] != avant_mob["img"], "la vignette n'a pas suivi la fibre"

        # Panier : jute, lot de 4.
        time.sleep(1.5)
        vider_panier(ch)
        time.sleep(0.5)
        payload_jute, panier_jute = ajouter_au_panier(ch, SCOPE_MOB)
        resultats["panier_jute_lot4"] = {"payload": payload_jute, "panier": panier_jute}
        print("payload jute/lot4:", json.dumps(payload_jute, ensure_ascii=False))
        print("panier:", json.dumps(panier_jute, ensure_ascii=False))
        assert payload_jute and payload_jute.get("items"), "aucun payload intercepte (jute/lot4)"
        ids_envoyes = [it["id"] for it in payload_jute["items"]]
        assert VARIANT_JUTE_LOT4 in ids_envoyes, \
            f"variante jute/lot4 {VARIANT_JUTE_LOT4} absente du payload {ids_envoyes}"
        assert isinstance(panier_jute, dict) and panier_jute.get("item_count") == len(ids_envoyes), \
            f"panier ({panier_jute}) ne correspond pas aux {len(ids_envoyes)} lignes envoyees"

        # ======================== 1280 px : branche desktop ========================
        time.sleep(1.5)
        vider_panier(ch)
        ch.emulate(1280, 900, dpr=1, mobile=False)
        time.sleep(0.6)
        SCOPE_DESK = ".ch-desk"
        choisir_palier(ch, SCOPE_DESK, "durable")
        etat_desk_avant_reset = lire_durable(ch, SCOPE_DESK)
        resultats["desktop_avant_reset"] = etat_desk_avant_reset
        print("1280px, avant reset (herite du choix mobile, les deux colonnes restent "
              "synchronisees par design) :", etat_desk_avant_reset)
        # La colonne desktop porte deja jute/Lot de 4 : c'est la synchronisation
        # voulue entre .ch-desk et .ch-mob (meme convention que recalcVariante()),
        # pas un defaut. On la preuve, puis on reinitialise explicitement a la
        # combinaison par defaut avant de tester les trois lots depuis un etat connu.
        assert etat_desk_avant_reset["fibre"] == "poteau-jute-de-rechange", \
            "la colonne desktop n'a pas herite du choix fait cote mobile (fibre)"
        assert etat_desk_avant_reset["lot"] == "Lot de 4", \
            "la colonne desktop n'a pas herite du choix fait cote mobile (lot)"

        choisir_substitut(ch, SCOPE_DESK, "fibre", "Écru")
        time.sleep(0.2)
        choisir_substitut(ch, SCOPE_DESK, "lot", "Lot de 2")
        time.sleep(0.2)
        defaut_desk = lire_durable(ch, SCOPE_DESK)
        resultats["desktop_apres_reset"] = defaut_desk
        print("1280px, apres reinitialisation explicite (ecru, lot de 2):", defaut_desk)
        assert defaut_desk["fibre"] == "poteau-sisal-de-rechange"
        assert defaut_desk["lot"] == "Lot de 2"
        assert defaut_desk["barre"] == ATTENDU["Lot de 2"]["barre"]
        assert defaut_desk["prix"] == ATTENDU["Lot de 2"]["prix"]

        lots_desk = {}
        for lot in ("À l'unité", "Lot de 2", "Lot de 4"):
            choisir_substitut(ch, SCOPE_DESK, "lot", lot)
            time.sleep(0.2)
            etat = lire_durable(ch, SCOPE_DESK)
            lots_desk[lot] = etat
            attendu = ATTENDU[lot]
            assert etat["barre"] == attendu["barre"], f"1280px {lot} : barre {etat['barre']} != {attendu['barre']}"
            assert etat["prix"] == attendu["prix"], f"1280px {lot} : prix {etat['prix']} != {attendu['prix']}"
            print(f"  1280px {lot}: barre={etat['barre']} prix={etat['prix']}")
        resultats["desktop_lots"] = lots_desk

        choisir_substitut(ch, SCOPE_DESK, "lot", "À l'unité")
        time.sleep(0.2)
        avant_desk = lire_durable(ch, SCOPE_DESK)
        choisir_substitut(ch, SCOPE_DESK, "fibre", "Vert")
        time.sleep(0.2)
        apres_desk = lire_durable(ch, SCOPE_DESK)
        resultats["desktop_fibre_change"] = {"avant": avant_desk, "apres": apres_desk}
        print("1280px, ecru->vert (a l'unite fixe):", avant_desk, "->", apres_desk)
        assert apres_desk["barre"] == avant_desk["barre"], "changer de fibre a change le barre"
        assert apres_desk["prix"] == avant_desk["prix"], "changer de fibre a change le prix"
        assert apres_desk["img"] and apres_desk["img"] != avant_desk["img"], "la vignette n'a pas suivi la fibre"

        # Panier : vert, a l'unite.
        time.sleep(1.5)
        payload_vert, panier_vert = ajouter_au_panier(ch, SCOPE_DESK)
        resultats["panier_vert_unite"] = {"payload": payload_vert, "panier": panier_vert}
        print("payload vert/unite:", json.dumps(payload_vert, ensure_ascii=False))
        print("panier:", json.dumps(panier_vert, ensure_ascii=False))
        assert payload_vert and payload_vert.get("items"), "aucun payload intercepte (vert/unite)"
        ids_envoyes2 = [it["id"] for it in payload_vert["items"]]
        assert VARIANT_VERT_UNITE in ids_envoyes2, \
            f"variante vert/unite {VARIANT_VERT_UNITE} absente du payload {ids_envoyes2}"
        assert isinstance(panier_vert, dict) and panier_vert.get("item_count") == len(ids_envoyes2), \
            f"panier ({panier_vert}) ne correspond pas aux {len(ids_envoyes2)} lignes envoyees"

        time.sleep(1.0)
        vider_panier(ch)
        final = lire_panier(ch)
        resultats["_panier_final_item_count"] = final.get("item_count")
        print("\npanier final (doit etre vide) : item_count =", final.get("item_count"))
        assert final.get("item_count") == 0, "le panier n'est pas revenu vide en fin de script"

        print("\n=== JSON complet ===")
        print(json.dumps(resultats, ensure_ascii=False, indent=2))
        return resultats
    finally:
        ch.close()


if __name__ == "__main__":
    main()
