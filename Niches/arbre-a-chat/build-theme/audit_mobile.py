#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit mobile des elements d'offre, sur les pages reellement servies.

80 % du trafic est mobile. Un minuteur qui deborde, un bandeau coupe ou une
pastille qui mange le titre ne se voient pas en desktop.

Precautions apprises :
  profil Chrome NEUF a chaque lancement, sinon un ancien profil epingle un
  apercu et on mesure un autre theme que le client ;
  UNE seule navigation par page, Shopify throttle les rechargements headless et
  sert alors une page de 8 Ko sans erreur ;
  mesure sur l'URL reelle, jamais sur un harnais local : sans les polices
  auto-hebergees les largeurs sont fausses.

Usage : python3 audit_mobile.py [largeur]
"""
import json
import shutil
import sys
import tempfile

sys.path.insert(0, "/Users/rajirahoui/Documents/Ecom Brain/_Scripts")
from cdp_headless import Chrome  # noqa: E402

PAGES = [
    ("fiche", "https://chateliers.com/products/le-massif"),
    ("collection", "https://chateliers.com/collections/arbres-a-chat"),
    ("accueil", "https://chateliers.com/"),
]

SONDE = r"""
(function () {
  function box(el) {
    var r = el.getBoundingClientRect();
    var s = getComputedStyle(el);
    return {
      t: (el.textContent || '').trim().slice(0, 46),
      x: Math.round(r.left), y: Math.round(r.top),
      w: Math.round(r.width), h: Math.round(r.height),
      visible: r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none',
      coupe: el.scrollWidth > el.clientWidth + 1,
      fs: s.fontSize,
      hors: Math.round(r.right) > window.innerWidth + 1 || Math.round(r.left) < -1
    };
  }
  function tous(sel) { return [].slice.call(document.querySelectorAll(sel)).map(box); }
  var doc = document.documentElement;
  return {
    largeur: window.innerWidth,
    debordement: Math.round(doc.scrollWidth - window.innerWidth),
    bandeau: tous('.ch-hd-bandeau'),
    messages: tous('.ch-bandeau-msg'),
    minuteurs: tous('.ch-minuteur'),
    chiffres: tous('.ch-minuteur-chiffres'),
    pastilles: [].slice.call(document.querySelectorAll('span')).filter(function (e) {
      return /ECONOMISEZ|ÉCONOMISEZ|OFFERT|DE REMISE/.test(e.textContent || '')
        && getComputedStyle(e).borderRadius.indexOf('999') === 0;
    }).map(box).slice(0, 6)
  };
})()
"""


def audit(largeur=390):
    profil = tempfile.mkdtemp(prefix="cdp-audit-")
    c = Chrome(port=9341, profile=profil)
    out = {}
    try:
        c.emulate(largeur, 844, dpr=3, mobile=True)
        for nom, url in PAGES:
            c.goto(url, wait=6.0)
            poids = c.js("document.documentElement.outerHTML.length")
            if not poids or poids < 20000:
                out[nom] = {"erreur": f"{poids} octets, throttle ou page de verification"}
                continue
            out[nom] = json.loads(c.js(f"JSON.stringify({SONDE})"))
    finally:
        c.close()
        shutil.rmtree(profil, ignore_errors=True)
    return out


def rapport(res, largeur):
    for nom, d in res.items():
        print(f"\n=== {nom} a {largeur} px")
        if "erreur" in d:
            print("  ", d["erreur"])
            continue
        print(f"  debordement horizontal du document : {d['debordement']} px")
        for b in d["bandeau"]:
            print(f"  bandeau : {b['h']} px de haut, police {b['fs']}")
        for m in d["messages"]:
            etat = "VISIBLE" if m["visible"] else "cache"
            drapeau = " COUPE" if m["coupe"] else ""
            drapeau += " HORS CADRE" if m["hors"] else ""
            print(f"    {etat:7} l={m['w']:>4} px  {m['fs']:>7}{drapeau}  {m['t']}")
        for mi, ch in zip(d["minuteurs"], d["chiffres"] or d["minuteurs"]):
            drapeau = " HORS CADRE" if mi["hors"] else ""
            vide = " CHIFFRES VIDES" if ch["w"] == 0 else ""
            print(f"  minuteur : l={mi['w']} h={mi['h']} visible={mi['visible']}{drapeau}{vide}  {mi['t']}")
        for p in d["pastilles"]:
            drapeau = " HORS CADRE" if p["hors"] else ""
            print(f"  pastille : l={p['w']} x={p['x']} {p['fs']}{drapeau}  {p['t']}")


if __name__ == "__main__":
    largeur = int(sys.argv[1]) if sys.argv[1:] else 390
    rapport(audit(largeur), largeur)
