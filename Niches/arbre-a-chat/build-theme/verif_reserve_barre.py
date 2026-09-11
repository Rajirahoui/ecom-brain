#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle mobile de la barre d'achat fixe et de sa reserve de hauteur, sur le live.

Ne le 2026-09-10 : une reserve de 80 px posee sur `.ch-root .ch-mob` touchait aussi le
bloc mobile de la fiche et peignait une bande de fond morte entre la fin de la fiche
et le socle, sur 28 fiches. La reserve vit maintenant sur le pied seulement
(`[id$="__ch_footer"] .ch-mob`). Ce script verifie, pour chaque URL, en 430x932 :

  1. aucun `.ch-mob` hors pied ne porte de padding-bottom ;
  2. la barre `[data-ch-barre]` (ou `.ch-pan-barre` sur le panier) est `fixed` ;
  3. le pied porte la reserve et la peint au fond du pied ;
  4. avec le bandeau cookies affiche (profil neuf), le centre de la barre est bien la barre ;
  5. en bas de course, la derniere ligne du pied n'est pas sous la barre ;
  6. sur le Massif, la case `.ch-bump` porte sa bordure terracotta (regle jadis avalee).

Usage :
    python3 verif_reserve_barre.py https://chateliers.com/products/le-massif [autres URLs]
Sort en code 1 si un controle echoue. Un Chrome neuf par URL (le rechargement dans un
meme profil se fait throttler par Shopify).
"""
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

JS_ETAT = r"""
(() => {
  const R = e => { const r = e.getBoundingClientRect(); return {t: Math.round(r.top + scrollY), b: Math.round(r.bottom + scrollY)}; };
  const mobs = [...document.querySelectorAll('.ch-root .ch-mob')].filter(e => getComputedStyle(e).display !== 'none');
  const pied = document.querySelector('[id$="__ch_footer"] .ch-mob');
  const horsPied = mobs.filter(e => e !== pied).map(e => getComputedStyle(e).paddingBottom);
  const b = document.querySelector('[data-ch-barre], .ch-pan-barre');
  const ban = document.querySelector('#shopify-pc__banner');
  let centre = null;
  if (b) { const r = b.getBoundingClientRect();
    const el = document.elementFromPoint(Math.round(r.left + r.width / 2), Math.round(r.top + r.height / 2));
    centre = el ? (el.closest('[data-ch-barre], .ch-pan-barre') ? 'BARRE' : (el.closest('#shopify-pc__banner') ? 'BANDEAU' : el.tagName)) : null; }
  const bump = document.querySelector('.ch-bump');
  return JSON.stringify({
    reservesHorsPied: horsPied,
    barre: b ? {pos: getComputedStyle(b).position, bottom: getComputedStyle(b).bottom} : null,
    pied: pied ? {pb: getComputedStyle(pied).paddingBottom, bg: getComputedStyle(pied).backgroundColor} : null,
    bandeau: ban ? Math.round(ban.getBoundingClientRect().height) : 0,
    centreBarre: centre,
    bump: bump ? getComputedStyle(bump).borderTopColor : null,
  });
})()
"""
JS_SCROLL = "document.scrollingElement.scrollTop = document.scrollingElement.scrollHeight"
JS_FIN = r"""
(() => { const b = document.querySelector('[data-ch-barre], .ch-pan-barre'); const rb = b ? b.getBoundingClientRect() : null;
  const f = [...document.querySelectorAll('[id$="__ch_footer"] .ch-mob *')].filter(e => !e.children.length && (e.textContent || '').trim());
  const d = f[f.length - 1]; const r = d ? d.getBoundingClientRect() : null;
  return JSON.stringify({barreHaut: rb ? Math.round(rb.top) : null, dernierBas: r ? Math.round(r.bottom) : null, recouvert: (rb && r) ? r.bottom > rb.top : null}); })()
"""

TERRACOTTA = "rgb(180, 83, 42)"
SOMBRE = "rgb(43, 31, 20)"


def controler(url):
    prof = "/tmp/cdp-reserve-barre"
    shutil.rmtree(prof, ignore_errors=True)
    c = Chrome(port=9810, profile=prof)
    try:
        c.emulate(430, 932, dpr=2, mobile=True)
        c.goto(url, wait=9.0)
        etat = json.loads(c.js(JS_ETAT))
        for _ in range(3):
            c.js(JS_SCROLL)
            time.sleep(1.5)
        fin = json.loads(c.js(JS_FIN))
    finally:
        c.close()
    ko = []
    if any(p not in ("0px", "") for p in etat["reservesHorsPied"]):
        ko.append(f"reserve hors pied : {etat['reservesHorsPied']}")
    if not etat["barre"] or etat["barre"]["pos"] != "fixed":
        ko.append(f"barre non fixee : {etat['barre']}")
    if not etat["pied"] or etat["pied"]["pb"] in ("0px", "") or etat["pied"]["bg"] != SOMBRE:
        ko.append(f"pied sans reserve peinte : {etat['pied']}")
    if etat["bandeau"] and etat["centreBarre"] != "BARRE":
        ko.append(f"barre sous le bandeau ({etat['bandeau']} px) : centre = {etat['centreBarre']}")
    if fin["recouvert"]:
        ko.append(f"derniere ligne du pied sous la barre : {fin}")
    if etat["bump"] and etat["bump"] != TERRACOTTA:
        ko.append(f"bump sans bordure terracotta : {etat['bump']}")
    return ko, etat, fin


def main():
    urls = [a for a in sys.argv[1:] if a.startswith("http")]
    if not urls:
        print(__doc__)
        sys.exit(2)
    echec = False
    for u in urls:
        ko, etat, fin = controler(u)
        nom = u.split("/")[-1].split("?")[0] or "/"
        if ko:
            echec = True
            print(f"KO  {nom}")
            for k in ko:
                print(f"     - {k}")
        else:
            print(f"OK  {nom}  barre {etat['barre']['pos']} bottom {etat['barre']['bottom']}  "
                  f"pied {etat['pied']['pb']}  bandeau {etat['bandeau']} px  marge {fin['barreHaut'] - fin['dernierBas']} px")
    sys.exit(1 if echec else 0)


if __name__ == "__main__":
    main()
