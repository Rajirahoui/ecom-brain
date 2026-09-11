#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second ajout alors que le tiroir est deja ouvert (desktop, dialog non modal) : le tiroir doit
afficher la quantite 2. Le second ajout part par form.requestSubmit(), le tiroir recouvrant le bouton
a 1440 px. Usage : verif_ajout_panier_double.py <url produit> <preview_theme_id ou ->"""
import sys, shutil, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome
URL, T = sys.argv[1], sys.argv[2]
if T and T != "-": URL += "?preview_theme_id=" + T
prof = "/tmp/cdp-acc-double"; shutil.rmtree(prof, ignore_errors=True)
c = Chrome(port=9895, profile=prof)
ETAT = r"""(async () => { const d = document.querySelector('.ch-cart-drawer'); const cart = await fetch('/cart.js').then(r => r.json());
  const q = d ? [...d.querySelectorAll('[data-ch-qtyval]')].map(e => e.textContent) : null;
  return JSON.stringify({tiroirOuvert: d.open, qtesTiroir: q, badge: document.querySelector('.ch-cart-count').textContent, panier: cart.items.map(i => i.quantity), n: cart.item_count}); })()"""
RECT = "(() => { const f = [...document.querySelectorAll('form.ch-add-form')].find(x => x.getBoundingClientRect().width > 0); const r = f.querySelector('button[type=submit]').getBoundingClientRect(); return JSON.stringify({x: Math.round(r.left + r.width/2), y: Math.round(r.top + r.height/2), vh: innerHeight}); })()"
def clic():
    r = json.loads(c.js(RECT))
    for _ in range(8):
        if 0 < r['y'] < r['vh'] - 10: break
        c.cmd("Input.dispatchMouseEvent", type="mouseWheel", x=200, y=400, deltaX=0, deltaY=400); time.sleep(0.3); r = json.loads(c.js(RECT))
    for t, extra in (("mouseMoved", {}), ("mousePressed", {"button": "left", "clickCount": 1}), ("mouseReleased", {"button": "left", "clickCount": 1})):
        c.cmd("Input.dispatchMouseEvent", type=t, x=r['x'], y=r['y'], **extra)
try:
    c.emulate(1440, 900, dpr=1, mobile=False); c.goto(URL, wait=9.0)
    c.js("fetch('/cart/clear.js', {method:'POST'})"); time.sleep(1.5)
    clic(); time.sleep(1.8); print("apres clic 1 :", c.js(ETAT))
    # second ajout : le tiroir ouvert recouvre la colonne sur 1440 px, on soumet le formulaire directement
    # (requestSubmit dispatche un vrai submit annulable, comme un clic sur un ecran plus large)
    c.js("(() => { const f = [...document.querySelectorAll('form.ch-add-form')].find(x => x.getBoundingClientRect().width > 0); f.requestSubmit(f.querySelector('button[type=submit]')); })()")
    time.sleep(1.8); e = json.loads(c.js(ETAT)); print("apres ajout 2 (tiroir ouvert) :", json.dumps(e))
    ok = e['tiroirOuvert'] and e['n'] == 2 and e['qtesTiroir'] == ['2'] and e['badge'] == '2'
    print("VERDICT :", "OK" if ok else "KO : le tiroir ouvert n'a pas ete rafraichi" if e['qtesTiroir'] != ['2'] else "KO")
finally: c.close()
