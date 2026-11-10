#!/usr/bin/env python3
"""Tests de _Scripts/rechauffer_cdn_images.py — prechauffage du CDN d'images Shopify.

Lancer : python3 _Scripts/test_rechauffer_cdn_images.py
Zero dependance externe : ce vault ne porte pas de venv de test.

Ce que le module doit savoir faire, et rien de plus :
  - relever dans le HTML d'une page toutes les adresses d'images produit, telles
    que le navigateur les demandera (srcset, attributs data-, JSON echappe) ;
  - laisser de cote les fichiers du theme et ce qui n'est pas une image ;
  - demander chaque adresse en HEAD, une fois par famille de navigateurs : le
    cache de Cloudflare separe Chrome/Firefox de Safari (mesure du 2026-09-27) ;
  - aller doucement, une requete a la fois avec une pause, et s'arreter net au
    premier 503 ou 429 : le 2026-09-27, 3 468 requetes en 4 min 30 ont fait
    limiter par Shopify la connexion de Raji, qui ne voyait plus son site.
Le reseau n'est jamais appele : la fonction de requete est injectee.
"""

import sys
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import rechauffer_cdn_images as rc  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_srcset_et_src():
    print("extraire_urls_images : src et srcset")
    html = ('<img src="//estrora.com/cdn/shop/files/a.png?v=1&width=800" '
            'srcset="//estrora.com/cdn/shop/files/a.png?v=1&amp;width=800 800w, '
            '//estrora.com/cdn/shop/files/a.png?v=1&amp;width=1400 1400w">')
    urls = rc.extraire_urls_images(html)
    check("deux tailles, adresses absolues, &amp; decode",
          urls == {"https://estrora.com/cdn/shop/files/a.png?v=1&width=800",
                   "https://estrora.com/cdn/shop/files/a.png?v=1&width=1400"}, urls)


def test_attribut_data_separe_par_espaces():
    print("extraire_urls_images : attribut data- a plusieurs adresses")
    html = ('<section data-vignettes-panier="//estrora.com/cdn/shop/files/b.png?crop=center&height=220&v=2&width=220 '
            '//estrora.com/cdn/shop/files/c.png?crop=center&height=220&v=3&width=220">')
    urls = rc.extraire_urls_images(html)
    check("les deux vignettes du panier",
          urls == {"https://estrora.com/cdn/shop/files/b.png?crop=center&height=220&v=2&width=220",
                   "https://estrora.com/cdn/shop/files/c.png?crop=center&height=220&v=3&width=220"}, urls)


def test_json_echappe():
    print("extraire_urls_images : JSON echappe dans un script")
    html = '<script>var x = "\\/\\/estrora.com\\/cdn\\/shop\\/files\\/d.png?v=4\\u0026width=500";</script>'
    urls = rc.extraire_urls_images(html)
    check("slashs et & desechappes",
          urls == {"https://estrora.com/cdn/shop/files/d.png?v=4&width=500"}, urls)


def test_cdn_shopify_com():
    print("extraire_urls_images : adresse cdn.shopify.com")
    html = '<img src="https://cdn.shopify.com/s/files/1/1077/5065/4282/files/e.png?v=5&width=600">'
    urls = rc.extraire_urls_images(html)
    check("gardee telle quelle",
          urls == {"https://cdn.shopify.com/s/files/1/1077/5065/4282/files/e.png?v=5&width=600"}, urls)


def test_ignore_theme_et_non_images():
    print("extraire_urls_images : fichiers du theme et documents ignores")
    html = ('<link href="//estrora.com/cdn/shop/t/12/assets/estrora.css?v=9">'
            '<img src="//estrora.com/cdn/shop/t/12/assets/logo.png?v=9">'
            '<a href="//estrora.com/cdn/shop/files/guide.pdf?v=3">guide</a>'
            '<img src="//estrora.com/cdn/shop/files/F.JPG?v=6&width=240">')
    urls = rc.extraire_urls_images(html)
    check("seule l'image produit reste",
          urls == {"https://estrora.com/cdn/shop/files/F.JPG?v=6&width=240"}, urls)


def test_rechauffer_head_par_famille_de_navigateurs():
    print("rechauffer : HEAD, une fois par famille de navigateurs")
    appels = []

    def fausse_requete(url, accept):
        appels.append((url, accept))
        return "HIT" if url.endswith("1") else "MISS"

    bilan = rc.rechauffer(["https://x/1", "https://x/2"], requete=fausse_requete, dormir=lambda s: None)
    check("quatre appels (2 adresses x 2 familles)", len(appels) == 4, appels)
    check("chaque adresse avec chaque Accept",
          {(u, a) for u, a in appels} == {(u, a) for u in ("https://x/1", "https://x/2") for a in rc.ACCEPTS.values()},
          appels)
    check("bilan compte les statuts", bilan == {"HIT": 2, "MISS": 2}, bilan)


def test_rechauffer_compte_les_erreurs():
    print("rechauffer : une erreur reseau ne l'arrete pas")

    def requete_qui_casse(url, accept):
        raise OSError("coupure")

    bilan = rc.rechauffer(["https://x/1"], requete=requete_qui_casse, dormir=lambda s: None)
    check("erreurs comptees", bilan == {"ERREUR": 2}, bilan)


def test_rechauffer_s_arrete_a_la_limite():
    print("rechauffer : arret net au premier 503/429")
    appels = []

    def requete_limitee(url, accept):
        appels.append(url)
        return "HIT" if len(appels) == 1 else "LIMITE"

    bilan = rc.rechauffer(["https://x/1", "https://x/2", "https://x/3"], requete=requete_limitee,
                          dormir=lambda s: None)
    check("plus aucune requete apres la limite", len(appels) == 2, appels)
    check("la limite figure au bilan", bilan == {"HIT": 1, "LIMITE": 1}, bilan)


def test_rechauffer_marque_une_pause():
    print("rechauffer : une pause entre deux requetes")
    pauses = []
    rc.rechauffer(["https://x/1", "https://x/2"], requete=lambda u, a: "HIT", pause=1.5,
                  dormir=pauses.append)
    check("trois pauses pour quatre requetes", pauses == [1.5, 1.5, 1.5], pauses)


def test_requete_head_traduit_503_et_429():
    print("requete_head : 503 et 429 deviennent LIMITE")

    def ouvrir_qui_refuse(code):
        def ouvrir(req, timeout=None):
            raise urllib.error.HTTPError(req.full_url, code, "refus", {}, None)
        return ouvrir

    check("503", rc.requete_head("https://x/1", "image/*", ouvrir=ouvrir_qui_refuse(503)) == "LIMITE")
    check("429", rc.requete_head("https://x/1", "image/*", ouvrir=ouvrir_qui_refuse(429)) == "LIMITE")
    check("404 n'arrete rien",
          rc.requete_head("https://x/1", "image/*", ouvrir=ouvrir_qui_refuse(404)) == "HTTP 404")


def main():
    test_srcset_et_src()
    test_attribut_data_separe_par_espaces()
    test_json_echappe()
    test_cdn_shopify_com()
    test_ignore_theme_et_non_images()
    test_rechauffer_head_par_famille_de_navigateurs()
    test_rechauffer_compte_les_erreurs()
    test_rechauffer_s_arrete_a_la_limite()
    test_rechauffer_marque_une_pause()
    test_requete_head_traduit_503_et_429()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
