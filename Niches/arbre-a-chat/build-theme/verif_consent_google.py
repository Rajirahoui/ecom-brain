#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Consent Mode v2 prouve sur chateliers.com, en deux parcours et profils neufs.

Parcours ACCEPTER : avant tout choix, aucun cookie _gcl_ et chaque requete
publicitaire Google porte ad_storage refuse (gcs=G10x). Apres clic sur
Accepter puis ouverture d'une fiche, au moins une requete publicitaire porte
ad_storage accorde (gcs=G11x) et le parametre gcd (signaux v2).
Parcours REFUSER : apres clic sur Refuser puis ouverture d'une fiche, aucune
requete ne porte ad_storage accorde et aucun cookie _gcl_ n'existe.

Le script refuse de conclure si la boutique repond par sa page de
verification (429), si le bandeau ou l'un de ses deux boutons est
introuvable (visiteur hors UE, selecteurs changes), ou si aucune requete
Google n'est vue apres acceptation (balise muette, ou iframe hors processus
que ce client ne suit pas : controler alors au Tag Assistant).

Clics par hit-test et Input.dispatchMouseEvent : .click() en JS ment.

Usage : python3 verif_consent_google.py
"""
import json
import os
import sys
import tempfile
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

ACCUEIL = "https://chateliers.com/"
FICHE = "https://chateliers.com/products/parcours-mural-5-elements"
BTN_ACCEPTER = "#shopify-pc__banner__btn-accept"
BTN_REFUSER = "#shopify-pc__banner__btn-decline"
HOTES_PUB = ("googleadservices.com", "doubleclick.net", "google.com/pagead",
             "google.com/ccm", "google.fr/pagead")


def est_requete_pub(url):
    return any(h in url for h in HOTES_PUB)


def lire_gcs(url):
    return parse_qs(urlparse(url).query).get("gcs", [None])[0]


def ad_storage(gcs):
    """gcs = G1 + ad_storage + analytics_storage. True, False, ou None (absent ou '-')."""
    if not gcs or len(gcs) < 4 or not gcs.startswith("G1"):
        return None
    return {"1": True, "0": False}.get(gcs[2])


def a_gcd(url):
    return "gcd" in parse_qs(urlparse(url).query)


def verdict_avant(urls, cookies):
    ecarts = [f"cookie {c} avant tout choix" for c in cookies if c.startswith("_gcl")]
    ecarts += [f"requete sans refus par defaut : {u[:120]}"
               for u in urls if est_requete_pub(u) and ad_storage(lire_gcs(u)) is not False]
    return ecarts


def verdict_accepte(urls):
    pubs = [u for u in urls if est_requete_pub(u)]
    if not pubs:
        return ["aucune requete Google vue apres acceptation"]
    accordees = [u for u in pubs if ad_storage(lire_gcs(u)) is True]
    if not accordees:
        return ["aucune requete avec ad_storage accorde"]
    if not any(a_gcd(u) for u in accordees):
        return ["aucun parametre gcd : signaux v2 absents"]
    return []


def verdict_refuse(urls, cookies):
    ecarts = [f"cookie {c} malgre le refus" for c in cookies if c.startswith("_gcl")]
    ecarts += [f"ad_storage accorde malgre le refus : {u[:120]}"
               for u in urls if est_requete_pub(u) and ad_storage(lire_gcs(u)) is True]
    return ecarts


class Navigateur(Chrome):
    """Chrome headless, profil neuf, qui garde l'URL de chaque requete vue."""

    def __init__(self, port):
        super().__init__(port=port, profile=tempfile.mkdtemp(prefix="consent-"))
        self.urls = []

    def cmd(self, method, **params):
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("method") == "Network.requestWillBeSent":
                self.urls.append(msg["params"]["request"]["url"])
            if msg.get("id") == self.id:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg.get("result", {})

    def attendre(self, secondes):
        """Laisse vivre la page en continuant de lire les evenements reseau."""
        self.js(f"new Promise(r => setTimeout(r, {int(secondes * 1000)}))")

    def cookies(self):
        return [c["name"] for c in self.cmd("Network.getAllCookies")["cookies"]]

    def cliquer(self, selecteur):
        """Hit-test puis vrai clic souris ; False si le bouton est absent, masque ou recouvert."""
        point = self.js(f"""(() => {{
            const b = document.querySelector('{selecteur}');
            if (!b) return null;
            const r = b.getBoundingClientRect();
            if (!r.width || !r.height) return null;
            const x = r.left + r.width / 2, y = r.top + r.height / 2;
            const e = document.elementFromPoint(x, y);
            return (e === b || b.contains(e)) ? [x, y] : null; }})()""")
        if not point:
            return False
        for t in ("mousePressed", "mouseReleased"):
            self.cmd("Input.dispatchMouseEvent", type=t, x=point[0], y=point[1],
                     button="left", clickCount=1)
        return True


def parcours(port, bouton):
    n = Navigateur(port)
    try:
        n.cmd("Network.enable")
        n.goto(ACCUEIL, wait=1)
        n.attendre(8)
        if "Verifying your connection" in (n.js("document.body.innerText") or ""):
            raise SystemExit("boutique en 429 (page de verification) : aucune conclusion")
        avant_urls, avant_cookies = list(n.urls), n.cookies()
        presents = n.js(f"[!!document.querySelector('{BTN_ACCEPTER}'), "
                        f"!!document.querySelector('{BTN_REFUSER}')]")
        if presents != [True, True]:
            vus = n.js("[...document.querySelectorAll('#shopify-pc__banner button')]"
                       ".map(b => b.id + ' | ' + b.textContent.trim())")
            raise SystemExit(f"bandeau ou boutons introuvables {presents} : {vus}")
        if not n.cliquer(bouton):
            raise SystemExit(f"clic impossible sur {bouton} (masque ou recouvert)")
        n.attendre(4)
        n.urls.clear()
        n.goto(FICHE, wait=1)
        n.attendre(8)
        return avant_urls, avant_cookies, list(n.urls), n.cookies()
    finally:
        n.close()


def main():
    avant_urls, avant_cookies, accepte_urls, _ = parcours(9341, BTN_ACCEPTER)
    _, _, refuse_urls, refuse_cookies = parcours(9342, BTN_REFUSER)
    resultats = {
        "avant tout choix": verdict_avant(avant_urls, avant_cookies),
        "apres Accepter": verdict_accepte(accepte_urls),
        "apres Refuser": verdict_refuse(refuse_urls, refuse_cookies),
    }
    vues = sum(est_requete_pub(u) for u in avant_urls + accepte_urls + refuse_urls)
    print(f"{vues} requete(s) publicitaire(s) Google vue(s) sur les deux parcours")
    for moment, ecarts in resultats.items():
        print(f"{'ok   ' if not ecarts else 'ECHEC'} {moment}")
        for e in ecarts:
            print("      ", e)
    return 1 if any(resultats.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
