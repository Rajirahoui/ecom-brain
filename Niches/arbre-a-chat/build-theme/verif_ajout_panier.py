#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Acceptation du flux Ajouter au panier (2026-09-11) : clic souris reel sur le bouton -> vol de la
vignette -> tiroir .ch-cart-drawer ouvert, lignes exactes (produit x1, + herbe a chat x1 si le bump est
coche), badge juste, aucune navigation. En erreur forcee (variante bidon), message sous le bouton,
badge intact, tiroir ferme. Un Chrome neuf par run (le rechargement dans un meme profil se fait
throttler). Le tiroir ouvert recouvre la colonne d'achat a 1440 px : pour un second ajout tiroir
ouvert, voir verif_ajout_panier_double.py.

Usage : verif_ajout_panier.py <url produit> <desktop|mobile> <bump 0|1> <erreur 0|1> [preview_theme_id]
"""
import sys, shutil, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome
URL, MODE, BUMP, ERREUR = sys.argv[1], sys.argv[2], sys.argv[3]=="1", sys.argv[4]=="1"
PREVIEW = sys.argv[5] if len(sys.argv) > 5 else None
if PREVIEW: URL += ("&" if "?" in URL else "?") + "preview_theme_id=" + PREVIEW
tag = f"{MODE}-b{int(BUMP)}-e{int(ERREUR)}"
prof = f"/tmp/cdp-acc-{tag}"; shutil.rmtree(prof, ignore_errors=True)
port = 9840 + (sum(ord(ch) for ch in tag) % 50)
c = Chrome(port=port, profile=prof)
ETAT = r"""
(async () => {
  const d = document.querySelector('.ch-cart-drawer');
  const cart = await fetch('/cart.js').then(r => r.json());
  const err = document.querySelector('.ch-add-erreur');
  const rows = d ? d.querySelectorAll('[data-ch-row]').length : null;
  return JSON.stringify({url: location.pathname, tiroirOuvert: d ? d.open : null, lignesTiroir: rows,
    badge: (document.querySelector('.ch-cart-count')||{}).textContent,
    panier: cart.items.map(i => ({t: i.product_title.slice(0,22), q: i.quantity})), n: cart.item_count,
    vol: !!document.querySelector('ch-fly'), coche: !!document.querySelector('.ch-added'),
    erreur: err ? err.textContent : null, enVol: !!document.querySelector('form[data-ch-en-vol]'),
    themeApercu: (document.documentElement.innerHTML.match(/Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)/)||[])[1] || null});
})()
"""
try:
    if MODE == "desktop": c.emulate(1440, 900, dpr=1, mobile=False)
    else: c.emulate(430, 932, dpr=2, mobile=True)
    c.goto(URL, wait=9.0)
    c.js("fetch('/cart/clear.js', {method:'POST'})"); time.sleep(1.5)
    # formulaire cible : desktop = colonne .ch-desk ; mobile = barre collee [data-ch-barre]
    sel = "form.ch-add-form" if MODE == "desktop" else "[data-ch-barre] form.ch-add-form"
    if BUMP: print("bump :", c.js("(() => { const b = [...document.querySelectorAll('.ch-bump')].find(x => x.getBoundingClientRect().width > 0) || document.querySelector('.ch-bump'); b.click(); return 'coche=' + b.checked; })()"))
    if ERREUR: print("erreur forcee :", c.js("(() => { document.querySelectorAll('input.ch-var-input, input[name=id]').forEach(i => i.value = '1'); return 'variante bidon posee'; })()"))
    RECT = "(() => { const f = [...document.querySelectorAll('%s')].find(x => x.getBoundingClientRect().width > 0); const b = f.querySelector('button[type=submit]'); const r = b.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.left + r.width/2), y: Math.round(r.top + r.height/2), vh: innerHeight, w: Math.round(r.width)}); })()" % sel
    r = json.loads(c.js(RECT))
    for _ in range(8):
        if 0 < r['y'] < r['vh'] - 10: break
        c.cmd("Input.dispatchMouseEvent", type="mouseWheel", x=200, y=400, deltaX=0, deltaY=400); time.sleep(0.35); r = json.loads(c.js(RECT))
    if not (0 < r['y'] < r['vh'] - 10):
        print("bouton hors vue, repli requestSubmit", r)
        c.js("(() => { const f = [...document.querySelectorAll('%s')].find(x => x.getBoundingClientRect().width > 0); f.requestSubmit(f.querySelector('button[type=submit]')); })()" % sel)
    else:
        c.cmd("Input.dispatchMouseEvent", type="mouseMoved", x=r['x'], y=r['y'])
        c.cmd("Input.dispatchMouseEvent", type="mousePressed", x=r['x'], y=r['y'], button="left", clickCount=1)
        c.cmd("Input.dispatchMouseEvent", type="mouseReleased", x=r['x'], y=r['y'], button="left", clickCount=1)
    time.sleep(0.25); e1 = json.loads(c.js(ETAT))
    time.sleep(1.4);  e2 = json.loads(c.js(ETAT))
    print(f"### {tag}  theme={e2['themeApercu']}")
    print("t+0.25s :", json.dumps({k: e1[k] for k in ('vol','coche','badge','tiroirOuvert','enVol')}, ensure_ascii=False))
    print("t+1.65s :", json.dumps({k: e2[k] for k in ('url','tiroirOuvert','lignesTiroir','badge','panier','n','erreur','enVol')}, ensure_ascii=False))
    # verdict
    ko = []
    if e2['url'] != URL.split('?')[0].split('chateliers.com')[-1]: ko.append(f"navigation vers {e2['url']}")
    if ERREUR:
        if e2['tiroirOuvert']: ko.append("tiroir ouvert malgre l'erreur")
        if not e2['erreur']: ko.append("pas de message d'erreur")
        if e2['n'] != 0: ko.append("panier non vide")
        if e2['badge'] != '0': ko.append(f"badge {e2['badge']} au lieu de 0")
    else:
        if not e1['vol']: ko.append("pas de vol a t+0.25s")
        if not e2['tiroirOuvert']: ko.append("tiroir ferme")
        attendu = 2 if BUMP else 1
        if e2['n'] != attendu: ko.append(f"{e2['n']} articles au lieu de {attendu}")
        if any(p['q'] != 1 for p in e2['panier']): ko.append("une ligne en quantite > 1 (double ajout)")
        if e2['badge'] != str(attendu): ko.append(f"badge {e2['badge']} au lieu de {attendu}")
        if e2['lignesTiroir'] != attendu: ko.append(f"tiroir affiche {e2['lignesTiroir']} lignes")
    if e2['enVol']: ko.append("verrou data-ch-en-vol pas retire")
    print("VERDICT :", "OK" if not ko else "KO " + " | ".join(ko))
finally:
    c.close()
