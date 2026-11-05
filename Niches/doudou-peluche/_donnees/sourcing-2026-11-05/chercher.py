#!/usr/bin/env python3
"""Recherche AliExpress FR pour completer les collections peluche lapin, renard, chien.

Pourquoi ce script et pas la main : le releve du 16/10 a ete coupe par un soft-ban a
la 52e recherche. Ici une seule page par requete, 25 s de pause, et une requete de
controle banale au debut et a la fin (memoire : 0 resultat n'est pas une categorie
vide, c'est peut-etre le ban).

Usage : python3 chercher.py "peluche renard" "peluche chien" ...
        python3 chercher.py --controle      (juste la requete de controle)
"""
import json, re, sys, time, urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "_Scripts"))
from cdp_headless import Chrome

ICI = Path(__file__).parent
CONTROLE = "phone case"
PAUSE = 25


def url_recherche(q):
    return ("https://fr.aliexpress.com/w/wholesale-"
            + urllib.parse.quote(q.replace(" ", "-")) + ".html?SortType=total_tranpro_desc")


JS_EXTRAIT = r"""
(() => {
  // partir des cartes, pas des ancres : une ancre remonte par closest() a un
  // conteneur enorme et la carte voisine se perd dans la deduplication.
  const cartes = document.querySelectorAll(
    '.card-out-wrapper, [class*="search-item-card-wrapper"], [class*="list--gallery"] > div');
  const vus = new Map();
  for (const carte of cartes) {
    const a = carte.querySelector('a[href*="/item/"]');
    if (!a) continue;
    const m = a.href.match(/\/item\/(\d+)\.html/);
    if (!m) continue;
    const txt = (carte.innerText || '').replace(/\s+/g, ' ').trim();
    const img = carte.querySelector('img');
    const prix = (txt.match(/(\d+[.,]\d{2})\s*€/) || [])[1] || null;
    const ventes = (txt.match(/([\d\s.,]+(?:mille)?)\s*(?:vendus|commandes|sold)/i) || [])[1] || null;
    const titre = (carte.querySelector('h3, [class*="title"]')?.innerText
                   || txt.split('€')[0] || '').replace(/\s+/g, ' ').trim();
    if (!vus.has(m[1])) {
      vus.set(m[1], {id: m[1], titre: titre.slice(0, 180), prix, ventes,
                     image: img ? img.src : null, texte: txt.slice(0, 260)});
    }
  }
  return {
    captcha: /curseur|slider|robot|punish/i.test(document.body.innerText.slice(0, 400)) ||
             !!document.querySelector('iframe[src*="punish"], .nc-container'),
    titre_page: document.title,
    n_cartes: vus.size,
    articles: [...vus.values()],
  };
})()
"""


def une_requete(ch, q):
    ch.goto(url_recherche(q), wait=7.0)
    # la grille est en chargement differe : sans defilement, une seule carte est rendue
    for y in range(1, 9):
        ch.js(f"window.scrollTo(0, {y * 900}); 1")
        time.sleep(1.2)
    ch.js("window.scrollTo(0, 0); 1")
    time.sleep(1.5)
    r = ch.js(JS_EXTRAIT)
    r["requete"] = q
    print(f"{q:<28} {r['n_cartes']:3d} cartes  captcha={r['captcha']}  « {r['titre_page'][:50]} »")
    return r


def main(argv):
    requetes = [CONTROLE] if argv == ["--controle"] else argv
    ch = Chrome(port=9374, profile=f"/tmp/cdp-sourcing-{int(time.time())}", visible=True)
    sortie, ban = [], False
    try:
        ctrl = une_requete(ch, CONTROLE)
        if ctrl["captcha"] or ctrl["n_cartes"] == 0:
            print("Controle en echec AVANT la premiere requete : ban ou blocage, rien n'est releve.")
            return 1
        sortie.append(ctrl)
        for q in requetes:
            if q == CONTROLE:
                continue
            time.sleep(PAUSE)
            r = une_requete(ch, q)
            sortie.append(r)
            if r["captcha"] or r["n_cartes"] == 0:
                time.sleep(PAUSE)
                if une_requete(ch, CONTROLE)["n_cartes"] == 0:
                    print(f"Soft-ban confirme par le controle apres « {q} » : arret.")
                    ban = True
                    break
                print(f"Controle OK : « {q} » est vraiment vide, ce n'est pas le ban.")
    finally:
        ch.close() if hasattr(ch, "close") else ch.proc.terminate()
    f = ICI / f"recherches-{time.strftime('%H%M%S')}.json"
    f.write_text(json.dumps({"date": time.strftime("%Y-%m-%d %H:%M"), "soft_ban": ban,
                             "pause_s": PAUSE, "lots": sortie}, ensure_ascii=False, indent=1))
    print("ecrit :", f)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
