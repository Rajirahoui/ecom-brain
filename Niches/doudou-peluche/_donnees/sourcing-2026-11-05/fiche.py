#!/usr/bin/env python3
"""Lit une fiche AliExpress au Chrome affiche (le headless recoit un reCAPTCHA).

Rend ce que la grille Calinuage demande et que la recherche ne donne pas : variantes et
prix par variante, stock, marquage d'age, matiere, images principales (gate HALAL :
aucune femme, aucun visage d'homme), note et anciennete du vendeur, delai France.
Usage : python3 fiche.py <id> [<id> ...]
"""
import json, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "_Scripts"))
from cdp_headless import Chrome

ICI = Path(__file__).parent
PAUSE = 35

JS = r"""
(() => {
  // window.runParams est servi vide depuis 2026 : tout se lit dans le DOM rendu.
  const t = document.body.innerText.replace(/[ \t]+/g, ' ');
  const opt = [...document.querySelectorAll('[class*="sku-item"], [data-sku-col], [class*="SkuItem"]')]
    .map(e => ({
      texte: (e.innerText || e.getAttribute('title') || '').trim().slice(0, 40),
      image: e.querySelector('img') ? e.querySelector('img').src : null,
      indispo: /disabled|soldOut|unavailable/i.test(e.className) ||
               e.getAttribute('aria-disabled') === 'true',
    })).filter(o => o.texte || o.image);
  return {
    titre: document.title,
    captcha: /curseur|slider|punish|robot/i.test(t.slice(0, 400)),
    prix: (t.match(/(\d+[.,]\d{2})\s*€/) || [])[1] || null,
    vendus: (t.match(/([\d\s.,]+)\s*vendus/) || [])[1] || null,
    note: (t.match(/(\d[.,]\d)\s*\n?\s*\d+\s*Avis/) || [])[1] || null,
    options: opt,
    n_images: document.querySelectorAll('img').length,
    images: [...document.querySelectorAll('img')].map(i => i.src)
      .filter(s => /aliexpress-media/.test(s)).slice(0, 20),
    texte: t.slice(0, 4500),
  };
})()
"""

def main(ids):
    out = {}
    for i, pid in enumerate(ids):
        if i:
            time.sleep(PAUSE)
        # un Chrome par fiche : la cible se detache apres une navigation sur la PDP
        # et le websocket tombe en ConnectionResetError au milieu de la serie.
        ch = Chrome(port=9380 + i, profile=f"/tmp/cdp-fiche-{int(time.time())}-{i}", visible=True)
        try:
            ch.goto(f"https://fr.aliexpress.com/item/{pid}.html", wait=10.0)
            ch.js("window.scrollTo(0, 1000); 1")
            time.sleep(3.0)
            r = ch.js(JS)
        finally:
            ch.proc.terminate()
        out[pid] = r
        print(f"{pid}  captcha={r.get('captcha')}  prix={r.get('prix')}  vendus={r.get('vendus')}  "
              f"note={r.get('note')}  options={len(r.get('options') or [])}", flush=True)
        print(f"   {str(r.get('titre'))[:90]}", flush=True)
    f = ICI / f"fiches-{time.strftime('%H%M%S')}.json"
    f.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("ecrit :", f)


if __name__ == "__main__":
    main(sys.argv[1:])
