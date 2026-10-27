#!/usr/bin/env python3
"""Tests de catalogue.py : résumé d'un catalogue Shopify et classement des erreurs.

Lancer : python3 _Scripts/chasse_niche/test_catalogue.py
"""

import io
import sys
import urllib.error
from email.message import Message
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import catalogue as cat  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_resume():
    print("resume")
    res = cat.resume([{"title": "Miroir arche doré", "product_type": "Miroir"}, {"title": "Miroir rond", "product_type": "Miroir"},
                      {"title": "Crochet", "product_type": ""}])
    check("compte", res["nb"] == 3)
    check("type le plus fréquent d'abord", res["types"][0] == ["Miroir", 2], res["types"])
    check("type vide -> ?", ["?", 1] in res["types"])
    check("titres", res["titres"] == ["Miroir arche doré", "Miroir rond", "Crochet"])
    check("titre coupé à 60", len(cat.resume([{"title": "x" * 80}])["titres"][0]) == 60)
    check("catalogue vide", cat.resume([]) == {"nb": 0, "types": [], "titres": []})


def test_erreurs():
    print("classe_erreur")
    check("429 sans signe de Shopify -> bloque", cat.classe_erreur(429) == "bloque")
    check("429 local_rate_limited -> frein", cat.classe_erreur(429, Message(), b"local_rate_limited") == "frein")
    shopify = Message()
    shopify["Powered-By"] = "Shopify"
    check("429 powered-by Shopify -> frein", cat.classe_erreur(429, shopify, b"") == "frein")
    check("404 -> pas-shopify", cat.classe_erreur(404) == "pas-shopify")
    check("403 -> pas-shopify", cat.classe_erreur(403) == "pas-shopify")
    check("réseau -> autre", cat.classe_erreur(None) == "autre")
    check("Frein est une exception", issubclass(cat.Frein, Exception))


def _erreur_http(code, entetes=None, corps=b""):
    hdrs = Message()
    for nom, valeur in (entetes or {}).items():
        hdrs[nom] = valeur
    return urllib.error.HTTPError("https://x/", code, "erreur", hdrs, io.BytesIO(corps))


def _lire_boutique(erreur):
    """lire_boutique avec un site qui répond toujours par cette erreur."""
    def lire(url):
        raise erreur
    cat._lire, avant = lire, cat._lire
    try:
        return cat.lire_boutique("site.fr")
    finally:
        cat._lire = avant


def test_lire_boutique_429():
    print("lire_boutique sur un 429")
    # Cas de lampesonline.fr (2026-10-28) : le défi anti-robot de Vercel a arrêté les catalogues de toute la passe.
    vercel = _erreur_http(429, {"Server": "Vercel", "X-Vercel-Mitigated": "challenge"}, b"<html>challenge</html>")
    try:
        res = _lire_boutique(vercel)
        check("défi anti-robot d'un autre hébergeur : ce site seul est bloqué", res == {"shopify": False, "titre": None, "erreur": "bloque"}, res)
    except cat.Frein:
        check("défi anti-robot d'un autre hébergeur : ce site seul est bloqué", False, "Frein levé")
    for nom, erreur in (("corps local_rate_limited", _erreur_http(429, {}, b"local_rate_limited")),
                        ("entête Powered-By Shopify", _erreur_http(429, {"Powered-By": "Shopify"}))):
        try:
            _lire_boutique(erreur)
            check(f"frein de Shopify ({nom}) : Frein", False, "pas de Frein")
        except cat.Frein:
            check(f"frein de Shopify ({nom}) : Frein", True)


def main():
    test_resume()
    test_erreurs()
    test_lire_boutique_429()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
