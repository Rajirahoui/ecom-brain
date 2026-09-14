#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Acceptation de l'ajout au panier sur le theme GMC minimal (spec 2026-09-14 § 5,
etape 5) : clic souris reel sur le bouton d'achat visible, puis, sans aucune
navigation, le tiroir .ch-cart-drawer s'ouvre avec une ligne, /cart.js porte
exactement la variante du formulaire en quantite 1 et le prix du produit.
Un Chrome neuf par run (le rechargement dans un meme profil se fait throttler),
le panier est vide avant le clic, le panier est relu a t+2,5 s, apres que le
POST /cart/add.js a fini (a t+0,25 s il est encore en vol).
Usage :
    python3 verif_ajout_gmc.py <handle> <desktop|mobile> [preview_theme_id]
Sans preview_theme_id : theme en ligne. Code 0 si le verdict est OK.
"""
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

BASE = "https://chateliers.com"
ETAT = ("JSON.stringify({href: location.href, tiroir: !!(document.querySelector('.ch-cart-drawer')||{}).open, "
        "lignes: document.querySelectorAll('.ch-cart-drawer [data-ch-row]').length, "
        "badge: (document.querySelector('.ch-cart-count')||{}).textContent, "
        "erreur: (document.querySelector('.ch-add-erreur')||{}).textContent || null, "
        "theme: (document.documentElement.innerHTML.match(/Shopify\\.theme\\s*=\\s*\\{[^}]*\"id\":(\\d+)/)||[])[1] || null})")
PANIER = ("fetch('/cart.js').then(r => r.json()).then(c => JSON.stringify({n: c.item_count, total: c.total_price, "
          "items: c.items.map(i => ({id: i.variant_id, q: i.quantity, prix: i.price}))}))")
FORM_VISIBLE = "[...document.querySelectorAll('%s')].find(x => x.getBoundingClientRect().width > 0)"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    handle, mode = argv[0], argv[1]
    preview = argv[2] if len(argv) > 2 else None
    url = f"{BASE}/products/{handle}" + (f"?preview_theme_id={preview}" if preview else "")
    tag = f"{handle[:24]}-{mode}"
    prof = f"/tmp/cdp-gmc-{tag}"
    shutil.rmtree(prof, ignore_errors=True)
    port = 9890 + (sum(ord(ch) for ch in tag) % 40)
    sel = "form.ch-add-form" if mode == "desktop" else "[data-ch-barre] form.ch-add-form"
    c = Chrome(port=port, profile=prof)
    ko = []
    try:
        if mode == "desktop":
            c.emulate(1440, 900, dpr=1, mobile=False)
        else:
            c.emulate(430, 932, dpr=2, mobile=True)
        if preview:
            # Le cookie d'apercu se pose sur la racine, puis la fiche s'ouvre sans parametre :
            # la redirection de ?preview_theme_id= sur une fiche rend parfois un 404 transitoire
            # quand plusieurs sessions d'apercu neuves s'enchainent.
            c.goto(f"{BASE}/?preview_theme_id={preview}", wait=6.0)
            time.sleep(1.5)
        c.goto(url.split("?")[0], wait=9.0)
        c.cmd("Runtime.evaluate", expression="fetch('/cart/clear.js', {method:'POST'})", returnByValue=True, awaitPromise=True)
        time.sleep(1.5)
        avant = json.loads(c.js(ETAT))
        info = c.js("(() => { const f = %s; if (!f) return null; const b = f.querySelector('button[type=submit]'); "
                    "const r = b.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.left + r.width/2), "
                    "y: Math.round(r.top + r.height/2), vh: innerHeight, variante: f.querySelector('input[name=id]').value, "
                    "prixBouton: (b.querySelector('.ch-cta-prix')||{}).textContent || b.textContent}); })()" % (FORM_VISIBLE % sel))
        if not info:
            page = c.js("JSON.stringify({href: location.href, titre: document.title, debut: document.body.innerText.replace(/\\s+/g, ' ').slice(0, 160), "
                        "longueur: document.documentElement.innerHTML.length})")
            print("VERDICT : KO aucun formulaire d'achat visible, page servie :", page)
            return 1
        r = json.loads(info)
        for _ in range(8):  # amener le bouton dans la fenetre (barre collee ou colonne hors vue)
            if 0 < r["y"] < r["vh"] - 10:
                break
            c.cmd("Input.dispatchMouseEvent", type="mouseWheel", x=200, y=400, deltaX=0, deltaY=400)
            time.sleep(0.35)
            r = json.loads(c.js("(() => { const f = %s; const b = f.querySelector('button[type=submit]'); const q = b.getBoundingClientRect(); "
                                "return JSON.stringify({x: Math.round(q.left + q.width/2), y: Math.round(q.top + q.height/2), vh: innerHeight, "
                                "variante: f.querySelector('input[name=id]').value, prixBouton: (b.querySelector('.ch-cta-prix')||{}).textContent || b.textContent}); })()" % (FORM_VISIBLE % sel)))
        if not (0 < r["y"] < r["vh"] - 10):
            print("VERDICT : KO bouton jamais dans la fenetre", r)
            return 1
        c.cmd("Input.dispatchMouseEvent", type="mouseMoved", x=r["x"], y=r["y"])
        c.cmd("Input.dispatchMouseEvent", type="mousePressed", x=r["x"], y=r["y"], button="left", clickCount=1)
        c.cmd("Input.dispatchMouseEvent", type="mouseReleased", x=r["x"], y=r["y"], button="left", clickCount=1)
        time.sleep(2.5)
        apres = json.loads(c.js(ETAT))
        v = c.cmd("Runtime.evaluate", expression=PANIER, returnByValue=True, awaitPromise=True)
        panier = v.get("result", {}).get("value")
        if panier is None:
            print("VERDICT : KO /cart.js illisible :", (v.get("exceptionDetails") or {}).get("text"))
            return 1
        panier = json.loads(panier)
        prix_produit = json.loads(c.js("fetch('/products/%s.js').then(r => r.json()).then(p => JSON.stringify("
                                       "Object.fromEntries(p.variants.map(v => [String(v.id), v.price]))))" % handle))
        attendu_prix = prix_produit.get(str(r["variante"]))

        print(f"### {tag}  theme={apres['theme']}  variante={r['variante']}  bouton={r['prixBouton'].strip()[:40]!r}")
        print("avant :", json.dumps(avant, ensure_ascii=False))
        print("apres :", json.dumps(apres, ensure_ascii=False))
        print("panier :", json.dumps(panier, ensure_ascii=False))
        if preview and apres["theme"] != preview:
            ko.append(f"theme rendu {apres['theme']} au lieu de {preview}")
        if apres["href"].split("?")[0] != url.split("?")[0]:
            ko.append(f"navigation vers {apres['href']}")
        if not apres["tiroir"]:
            ko.append("tiroir ferme")
        if apres["lignes"] != 1:
            ko.append(f"tiroir affiche {apres['lignes']} lignes")
        if apres["badge"] != "1":
            ko.append(f"badge {apres['badge']!r} au lieu de 1")
        if apres["erreur"]:
            ko.append(f"message d'erreur : {apres['erreur']}")
        if panier["n"] != 1 or len(panier["items"]) != 1:
            ko.append(f"{panier['n']} article(s) au lieu de 1")
        elif str(panier["items"][0]["id"]) != str(r["variante"]) or panier["items"][0]["q"] != 1:
            ko.append(f"ligne {panier['items'][0]} au lieu de la variante {r['variante']} x1")
        elif panier["items"][0]["prix"] != attendu_prix or panier["total"] != attendu_prix:
            ko.append(f"prix {panier['items'][0]['prix']} / total {panier['total']} au lieu de {attendu_prix}")
        print("VERDICT :", "OK" if not ko else "KO " + " | ".join(ko))
        return 1 if ko else 0
    finally:
        c.close()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
