#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Epreuve navigateur : le menu deroulant maison (snippets/ch-menu.liquid).

Ce que cette epreuve prouve, et pourquoi chaque point a sa raison d'etre :

  1. les trois <select> du bloc formules sont montes : rognes a zero, hors du
     parcours de tabulation, chacun double d'un bouton .ch-menu-btn ;
  2. le panneau deploye est bien le notre et non celui du systeme : son fond
     calcule vaut le creme du site (#FDFBF7), pas l'anthracite de macOS ;
  3. le panneau n'est PAS rogne. C'est le seul point qui a decide de
     l'architecture : la carte de palier (.ch-formule-detail) est en
     overflow:hidden pour animer sa hauteur, donc le panneau vit sur <body>
     en position fixed. On le verifie de deux facons independantes, son
     parent d'une part, un elementFromPoint sur son bas d'autre part : un
     panneau rogne resterait dans le DOM avec une jolie hauteur tout en
     n'etant peint nulle part ;
  4. choisir une entree fait vraiment changer le <select> sous-jacent ET
     rejouer le recalcul du site (titre et vignette de la ligne suivent) :
     c'est la preuve que le 'change' emis a la main porte jusqu'au code qui
     existait avant ce menu ;
  5. l'autre colonne (branche mobile) rattrape l'etiquette du choix fait cote
     desktop, alors que sa copie du select est synchronisee par .value sans
     aucun 'change' : c'est le piege que le repeint differe couvre.

Pilote un Chrome headless dedie, profil et port propres, jamais partages
(memoire "cdp-profil-persistant-epingle-un-apercu"). Vise systematiquement le
theme d'apercu, jamais le live. Une seule navigation par page (memoire
"shopify-throttle-les-rechargements-headless").

Usage : python3 test_menu_couleur.py
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

BASE = "https://chateliers.com"
# L'apercu vise se passe en argument ou par CH_THEME : un id fige ici pointe le
# theme d'un lot deja publie, et l'epreuve rendrait vert sur un thema que
# plus personne ne sert (memoire "apercu-theme-exige-un-cookie").
PREVIEW_THEME = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get("CH_THEME", "199961215359"))
PORT = 9393
PROFIL = "/tmp/cdp-menu"

CREME = "rgb(253, 251, 247)"   # #FDFBF7, le fond du site

# Teintes attendues des quatre pastilles, relevees independamment cote Admin API
# dans le metachamp fiche.couleur_hex (jamais recopiees du gabarit).
PASTILLES = {
    "poteau-sisal-de-rechange": "rgb(228, 217, 195)",        # ecru  #E4D9C3
    "poteau-sisal-de-rechange-brun": "rgb(122, 106, 74)",    # brun  #7A6A4A
    "poteau-sisal-de-rechange-vert": "rgb(123, 154, 75)",    # vert  #7B9A4B
    "poteau-jute-de-rechange": "rgb(194, 168, 120)",         # jute  #C2A878
}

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


def clic_reel(ch, selector, note=""):
    """Hit-test elementFromPoint puis clic CDP, jamais .click() : un bouton
    recouvert par autre chose repondrait quand meme a .click() et l'epreuve
    passerait sur un menu que personne ne peut ouvrir (memoire
    "tester-un-cta-headless-hit-test")."""
    p = ch.js(JS_POINT % json.dumps(selector))
    if not p:
        raise RuntimeError(f"introuvable : {selector} {note}")
    if p["couvert"]:
        raise RuntimeError(f"couvert par {p['topInfo']} au point de clic : {selector} {note}")
    x, y = p["x"], p["y"]
    ch.cmd("Input.dispatchMouseEvent", type="mouseMoved", x=x, y=y)
    ch.cmd("Input.dispatchMouseEvent", type="mousePressed", x=x, y=y, button="left", clickCount=1)
    time.sleep(0.05)
    ch.cmd("Input.dispatchMouseEvent", type="mouseReleased", x=x, y=y, button="left", clickCount=1)
    time.sleep(0.25)
    return p


def choisir_palier(ch, scope, cle):
    clic_reel(ch, f'{scope} label.ch-formule[data-ch-cle="{cle}"] .ch-dot', f"palier {cle} ({scope})")
    time.sleep(0.5)
    coche = ch.js(
        '(function(){var r=document.querySelector(\'%s input[name="ch-formule"]:checked\'); '
        'return r?r.value:null;})()' % scope)
    if coche != cle:
        raise RuntimeError(f"palier {cle} clique mais {scope} a {coche!r} coche")


def etat_montage(ch):
    """Un enregistrement par select[data-ch-menu] de la page : est-il rogne,
    sorti du parcours de tabulation, double d'un bouton, et ce bouton
    affiche-t-il bien la valeur courante ?"""
    return ch.js("""
    (function(){
      return Array.prototype.map.call(document.querySelectorAll('select[data-ch-menu]'), function(s){
        var env = s.closest('.ch-menu');
        var btn = env && env.querySelector('.ch-menu-btn');
        var r = s.getBoundingClientRect();
        var opt = s.options[s.selectedIndex];
        var past = btn && btn.querySelector('.ch-menu-pastille');
        return {
          role: s.getAttribute('data-ch-substitut') || s.className,
          colonne: s.closest('.ch-mob') ? 'mob' : (s.closest('.ch-desk') ? 'desk' : '?'),
          rogne: (r.width <= 1 && r.height <= 1),
          classeNatif: s.classList.contains('ch-menu-natif'),
          tabindex: s.getAttribute('tabindex'),
          ariaHidden: s.getAttribute('aria-hidden'),
          styleEnLigne: s.getAttribute('style'),
          aBouton: !!btn,
          typeBouton: btn ? btn.getAttribute('type') : null,
          etiquette: btn ? btn.querySelector('.ch-menu-txt').textContent : null,
          valeurAttendue: opt ? opt.textContent.trim() : null,
          pastilleVisible: past ? !past.hidden : false,
          pastilleFond: past && !past.hidden ? getComputedStyle(past).backgroundColor : null
        };
      });
    })();
    """)


def etat_panneau(ch, scope):
    """Le panneau ouvert de la ligne fibre de `scope` : qui est son parent, ou
    il est peint, de quelle couleur, et ce qu'il propose."""
    return ch.js("""
    (function(){
      var sel = document.querySelector('%s label.ch-formule[data-ch-cle="durable"] select[data-ch-substitut="fibre"]');
      if (!sel) return null;
      var btn = sel.closest('.ch-menu').querySelector('.ch-menu-btn');
      var pan = document.getElementById(btn.getAttribute('aria-controls'));
      if (!pan) return null;
      var r = pan.getBoundingClientRect();
      var carte = sel.closest('.ch-formule-detail');
      var rc = carte ? carte.getBoundingClientRect() : null;
      // Peint pour de vrai ? On interroge le document au bas du panneau : un
      // panneau rogne par un overflow:hidden garde son rect, mais ce point-la
      // rendrait alors l'element de dessous, pas une de ses entrees.
      var bas = document.elementFromPoint(r.left + r.width / 2, r.bottom - 6);
      return {
        deploye: btn.getAttribute('aria-expanded'),
        cache: pan.hidden,
        parent: pan.parentElement ? pan.parentElement.tagName : null,
        position: getComputedStyle(pan).position,
        fond: getComputedStyle(pan).backgroundColor,
        rect: {top: r.top, bottom: r.bottom, left: r.left, right: r.right, h: r.height, w: r.width},
        rectCarte: rc ? {top: rc.top, bottom: rc.bottom} : null,
        deborde: rc ? (r.bottom > rc.bottom || r.top < rc.top) : null,
        dansViewport: (r.top >= 0 && r.bottom <= window.innerHeight && r.left >= 0 && r.right <= window.innerWidth),
        basPeint: bas ? (pan.contains(bas) ? 'dans-le-panneau' : (bas.tagName + '.' + (bas.className || ''))) : null,
        largeurBouton: btn.getBoundingClientRect().width,
        options: Array.prototype.map.call(pan.querySelectorAll('.ch-menu-opt'), function(o, i){
          return {
            i: i,
            texte: o.querySelector('span:not(.ch-menu-pastille)').textContent,
            valeur: sel.options[i] ? sel.options[i].value : null,
            choisie: o.getAttribute('aria-selected'),
            pastille: o.querySelector('.ch-menu-pastille') ? getComputedStyle(o.querySelector('.ch-menu-pastille')).backgroundColor : null
          };
        })
      };
    })();
    """ % scope)


def lire_ligne(ch, scope):
    return ch.js("""
    (function(){
      var carte = document.querySelector('%s label.ch-formule[data-ch-cle="durable"]');
      if (!carte) return null;
      var f = carte.querySelector('select[data-ch-substitut="fibre"]');
      var l = carte.querySelector('select[data-ch-substitut="lot"]');
      var btnF = f.closest('.ch-menu').querySelector('.ch-menu-txt');
      var btnL = l.closest('.ch-menu').querySelector('.ch-menu-txt');
      return {
        fibre: f.value, lot: l.value,
        etiquetteFibre: btnF.textContent, etiquetteLot: btnL.textContent,
        titre: carte.querySelector('.ch-substitut-titre').textContent,
        img: carte.querySelector('.ch-substitut-img').src,
        prix: carte.querySelector('.ch-formule-prix').textContent,
        barre: carte.querySelector('.ch-formule-barre') ? carte.querySelector('.ch-formule-barre').textContent : null
      };
    })();
    """ % scope)


def touche(ch, key, code, vk):
    for t in ("rawKeyDown", "keyUp"):
        ch.cmd("Input.dispatchKeyEvent", type=t, key=key, code=code,
               windowsVirtualKeyCode=vk, nativeVirtualKeyCode=vk)
    time.sleep(0.2)


def main():
    ch = Chrome(port=PORT, profile=PROFIL)
    res = {}
    try:
        ch.emulate(1280, 900, dpr=1, mobile=False)
        ch.goto(f"{BASE}/?preview_theme_id={PREVIEW_THEME}", wait=4)
        ch.goto(f"{BASE}/products/le-massif", wait=5)

        SCOPE = ".ch-desk"
        choisir_palier(ch, SCOPE, "durable")

        # --- 1. montage ---------------------------------------------------
        montage = etat_montage(ch)
        res["montage"] = montage
        print("selects montes :", len(montage))
        assert len(montage) >= 2, f"aucun select monte ({len(montage)})"
        for m in montage:
            ou = f"{m['colonne']}/{m['role']}"
            assert m["aBouton"], f"{ou} : aucun bouton .ch-menu-btn"
            assert m["typeBouton"] == "button", f"{ou} : bouton de type {m['typeBouton']!r}, il enverrait le <form>"
            assert m["classeNatif"], f"{ou} : le select n'a pas la classe ch-menu-natif"
            assert m["rogne"], f"{ou} : le select natif occupe encore de la place"
            assert m["tabindex"] == "-1", f"{ou} : le select reste dans le parcours de tabulation"
            assert m["ariaHidden"] == "true", f"{ou} : le select est encore expose aux lecteurs d'ecran"
            assert not m["styleEnLigne"], f"{ou} : le style en ligne du select n'a pas ete retire"
            assert m["etiquette"] == m["valeurAttendue"], \
                f"{ou} : bouton {m['etiquette']!r}, select {m['valeurAttendue']!r}"
        fibres = [m for m in montage if m["role"] == "fibre"]
        assert fibres, "aucun menu de fibre sur la page"
        for m in fibres:
            assert m["pastilleVisible"], f"{m['colonne']}/fibre : pas de pastille sur le bouton"
            assert m["pastilleFond"] == PASTILLES["poteau-sisal-de-rechange"], \
                f"{m['colonne']}/fibre : pastille {m['pastilleFond']}, ecru attendu"

        # --- 2 et 3. le panneau, sa couleur, son absence de rognage --------
        avant = lire_ligne(ch, SCOPE)
        res["avant"] = avant
        print("avant :", json.dumps(avant, ensure_ascii=False))
        BOUTON_FIBRE = (f'{SCOPE} label.ch-formule[data-ch-cle="durable"] '
                        f'.ch-menu:has(select[data-ch-substitut="fibre"]) .ch-menu-btn')
        clic_reel(ch, BOUTON_FIBRE, "bouton du menu fibre")
        pan = etat_panneau(ch, SCOPE)
        res["panneau"] = pan
        print("panneau :", json.dumps(pan, ensure_ascii=False))
        assert pan and pan["deploye"] == "true" and not pan["cache"], "le panneau ne s'est pas deploye"
        assert pan["parent"] == "BODY", f"le panneau est reste chez {pan['parent']}, il sera rogne"
        assert pan["position"] == "fixed", f"le panneau est en {pan['position']}, pas fixed"
        assert pan["fond"] == CREME, f"fond du panneau {pan['fond']}, creme {CREME} attendu"
        assert pan["rect"]["h"] > 40, f"panneau de {pan['rect']['h']} px de haut"
        assert pan["dansViewport"], f"panneau hors viewport : {pan['rect']}"
        assert pan["basPeint"] == "dans-le-panneau", \
            f"le bas du panneau rend {pan['basPeint']!r} : il est rogne ou recouvert"
        assert pan["rect"]["w"] >= pan["largeurBouton"] - 1, \
            f"panneau ({pan['rect']['w']}) plus etroit que son bouton ({pan['largeurBouton']})"

        # --- les quatre pastilles, contre la table relevee cote Admin API ---
        vues = {o["valeur"]: o["pastille"] for o in pan["options"]}
        res["pastilles"] = vues
        print("pastilles :", json.dumps(vues, ensure_ascii=False))
        assert set(vues) == set(PASTILLES), f"fibres proposees {set(vues)} != {set(PASTILLES)}"
        for h, attendu in PASTILLES.items():
            assert vues[h] == attendu, f"{h} : pastille {vues[h]}, {attendu} attendu"
        choisies = [o for o in pan["options"] if o["choisie"] == "true"]
        assert len(choisies) == 1 and choisies[0]["valeur"] == avant["fibre"], \
            f"l'entree marquee choisie ({choisies}) n'est pas la valeur du select ({avant['fibre']})"

        # --- 4. choisir une entree fait travailler le code d'avant ---------
        i_jute = [o["i"] for o in pan["options"] if o["valeur"] == "poteau-jute-de-rechange"][0]
        id_panneau = ch.js(
            '(function(){var b=document.querySelector(%s); '
            'return b ? b.getAttribute("aria-controls") : null;})()' % json.dumps(BOUTON_FIBRE))
        assert id_panneau, "le bouton ne declare aucun aria-controls"
        clic_reel(ch, f'#{id_panneau} .ch-menu-opt:nth-child({i_jute + 1})', "entree Jute")
        time.sleep(0.4)
        apres = lire_ligne(ch, SCOPE)
        res["apres"] = apres
        print("apres :", json.dumps(apres, ensure_ascii=False))
        assert apres["fibre"] == "poteau-jute-de-rechange", \
            f"le select n'a pas suivi le clic : {apres['fibre']}"
        assert apres["etiquetteFibre"].strip() == "Jute", \
            f"etiquette du bouton {apres['etiquetteFibre']!r} apres le choix"
        assert apres["titre"] != avant["titre"], \
            "le titre de la ligne n'a pas bouge : le 'change' n'a pas atteint recalcSubstitut()"
        assert apres["img"] != avant["img"], "la vignette de la ligne n'a pas suivi"
        assert "jute" in apres["titre"].lower(), f"titre de ligne inattendu : {apres['titre']!r}"
        assert apres["lot"] == avant["lot"], "le lot a bouge alors que seule la fibre a change"

        # --- 5. l'autre colonne rattrape son etiquette ---------------------
        mob = lire_ligne(ch, ".ch-mob")
        res["mobile_apres"] = mob
        print("colonne mobile apres :", json.dumps(mob, ensure_ascii=False))
        assert mob["fibre"] == "poteau-jute-de-rechange", "la colonne mobile n'a pas ete synchronisee"
        assert mob["etiquetteFibre"].strip() == "Jute", \
            f"la colonne mobile affiche encore {mob['etiquetteFibre']!r} : le repeint differe ne marche pas"

        # --- Echap referme, et le select reste hors du parcours ------------
        clic_reel(ch, BOUTON_FIBRE, "reouverture")
        assert etat_panneau(ch, SCOPE)["deploye"] == "true", "le menu ne se rouvre pas"
        touche(ch, "Escape", "Escape", 27)
        ferme = etat_panneau(ch, SCOPE)
        res["apres_echap"] = {"deploye": ferme["deploye"], "cache": ferme["cache"]}
        assert ferme["deploye"] == "false" and ferme["cache"], "Echap ne referme pas le menu"
        print("Echap : referme")

        print("\n=== JSON complet ===")
        print(json.dumps(res, ensure_ascii=False, indent=2))
        print("\nOK : le menu maison est monte, peint aux couleurs du site, non rogne, "
              "et le choix traverse jusqu'au recalcul existant.")
        return res
    finally:
        ch.close()


if __name__ == "__main__":
    main()
