#!/usr/bin/env python3
"""Tests de catalogue.py : produits lus dans le plan du site et classement des erreurs.

Lancer : python3 _Scripts/chasse_niche/test_catalogue.py
"""

import http.client
import io
import ssl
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
        check("défi anti-robot d'un autre hébergeur : ce site seul est bloqué", res == {"shopify": False, "nb": 0, "titres": [], "titre": None, "erreur": "bloque"}, res)
    except cat.Frein:
        check("défi anti-robot d'un autre hébergeur : ce site seul est bloqué", False, "Frein levé")
    for nom, erreur in (("corps local_rate_limited", _erreur_http(429, {}, b"local_rate_limited")),
                        ("entête Powered-By Shopify", _erreur_http(429, {"Powered-By": "Shopify"}))):
        try:
            _lire_boutique(erreur)
            check(f"frein de Shopify ({nom}) : Frein", False, "pas de Frein")
        except cat.Frein:
            check(f"frein de Shopify ({nom}) : Frein", True)


def _avec_site(pages):
    """lire_boutique sur un site dont seules ces adresses répondent ; toute autre adresse répond 404."""
    def lire(url):
        if url in pages:
            return pages[url]
        raise _erreur_http(404)
    cat._lire, avant = lire, cat._lire
    try:
        return cat.lire_boutique("site.fr")
    finally:
        cat._lire = avant


ACCUEIL = b'<html><head><title>Volets &amp; stores | Site</title></head><body><a href="/contact">Contact</a></body></html>'


def test_plan_shopify():
    print("lire_boutique : plan du site d'une boutique Shopify")
    index = (b'<sitemapindex><sitemap><loc>https://site.fr/sitemap_pages_1.xml</loc></sitemap>'
             b'<sitemap><loc>https://site.fr/sitemap_products_1.xml?from=1&amp;to=9</loc></sitemap></sitemapindex>')
    produits = (b'<urlset><url><loc>https://site.fr/</loc></url><url><loc>https://site.fr/products/tipi-renard-ours</loc>'
                b'<image:image><image:title>Tipi</image:title></image:image></url><url><loc>https://site.fr/products/tipi</loc></url></urlset>')
    res = _avec_site({"https://site.fr/sitemap.xml": index, "https://site.fr/sitemap_products_1.xml?from=1&to=9": produits})
    check("boutique Shopify reconnue", res.get("shopify") is True, res)
    check("compte les produits, pas l'accueil", res.get("nb") == 2, res)
    check("titres tirés des adresses, mot seul compris", res.get("titres") == ["tipi renard ours", "tipi"], res)


def test_plan_du_site():
    print("lire_boutique : plan du site annoncé dans robots.txt")
    index = (b'<?xml version="1.0"?><sitemapindex><sitemap><loc>https://site.fr/sitemap-pages.xml</loc></sitemap>'
             b'<sitemap><loc>https://site.fr/sitemap-produits.xml</loc></sitemap></sitemapindex>')
    produits = (b'<urlset><url><loc>https://site.fr/produit/moustiquaire-enroulable-blanche</loc></url>'
                b'<url><loc>https://site.fr/12-moustiquaire-plissee.html</loc></url>'
                b'<url><loc>https://site.fr/fr/moustiquaire-fenetre-sur-mesure-p-45.html</loc></url></urlset>')
    res = _avec_site({"https://site.fr/robots.txt": b"User-agent: *\nSitemap: https://site.fr/plan.xml\n",
                      "https://site.fr/plan.xml": index, "https://site.fr/sitemap-produits.xml": produits})
    check("pas Shopify", res.get("shopify") is False, res)
    check("compte les pages produit", res.get("nb") == 3, res)
    check("titres tirés des adresses", res.get("titres") == ["moustiquaire enroulable blanche", "moustiquaire plissee",
                                                             "moustiquaire fenetre sur mesure"], res)
    plat = (b'<urlset><url><loc>https://site.fr/contact</loc></url><url><loc>https://site.fr/conditions-generales</loc></url>'
            b'<url><loc>https://site.fr/paillasson-coco-naturel</loc></url><url><loc>https://site.fr/paillasson-welcome</loc></url></urlset>')
    seul = _avec_site({"https://site.fr/sitemap.xml": plat})
    check("plan sans index : pages de service écartées", seul.get("titres") == ["paillasson coco naturel", "paillasson welcome"], seul)
    # Cas de cotepaillasson.com (PrestaShop) : adresses en CDATA ; cas d'avosdim.com : un même produit en plusieurs adresses.
    presta = (b'<sitemapindex><sitemap><loc>https://www.site.fr/1_fr_0_sitemap.xml</loc></sitemap></sitemapindex>')
    pages = (b'<urlset><url><loc><![CDATA[https://www.site.fr/contactez-nous]]></loc></url>'
             b'<url><loc><![CDATA[https://www.site.fr/securite-des-sols/397-tapis-d-evier-versa-lite-79x158-cm.html]]></loc></url>'
             b'<url><loc><![CDATA[https://www.site.fr/attaches-souples-volet-12.html]]></loc></url>'
             b'<url><loc><![CDATA[https://www.site.fr/attaches-souples-volet-13.html]]></loc></url></urlset>')
    res = _avec_site({"https://site.fr/1_index_sitemap.xml": presta, "https://www.site.fr/1_fr_0_sitemap.xml": pages})
    check("adresses en CDATA lues, doublons fusionnés", res.get("titres") == ["tapis evier versa lite 79x158 cm", "attaches souples volet"]
          and res.get("nb") == 2, res)


def test_sans_plan():
    print("lire_boutique : site sans plan lisible")
    res = _avec_site({"https://site.fr/": ACCUEIL})
    check("aucun produit, titre de l'accueil décodé", res == {"shopify": False, "nb": 0, "titres": [], "titre": "Volets & stores | Site",
                                                              "erreur": "sans-plan"}, res)


def test_certificat_www():
    print("lire_boutique : certificat valable pour www seulement")
    # Cas d'avospas.com et bocca-sacs.com (2026-10-29) : sans « www. », le certificat ne correspond pas au nom.
    plat = (b'<urlset><url><loc>https://www.site.fr/spa-couverture-isolante</loc></url>'
            b'<url><loc>https://www.site.fr/spa-filtre-cartouche</loc></url></urlset>')
    pages = {"https://www.site.fr/sitemap.xml": plat, "https://www.site.fr/": ACCUEIL}

    def lire(url):
        if url.startswith("https://site.fr/"):
            raise urllib.error.URLError(ssl.SSLCertVerificationError(1, "Hostname mismatch"))
        if url in pages:
            return pages[url]
        raise _erreur_http(404)
    cat._lire, avant = lire, cat._lire
    try:
        res = cat.lire_boutique("site.fr")
        del pages["https://www.site.fr/sitemap.xml"]
        seul = cat.lire_boutique("site.fr")
    finally:
        cat._lire = avant
    check("plan du site lu sur www", res.get("titres") == ["spa couverture isolante", "spa filtre cartouche"], res)
    check("sans plan : titre de l'accueil lu sur www", seul.get("titre") == "Volets & stores | Site", seul)


class _CorpsTronque(io.BytesIO):
    """Corps plus court que son Content-Length : la lecture s'arrête avant la fin annoncée."""
    def read(self, *args):
        raise http.client.IncompleteRead(self.getvalue(), 6)


def test_corps_tronque():
    print("lire_boutique : réponse coupée avant la fin annoncée")
    # Cas de la passe 7 (2026-10-30) : une page d'erreur de 36 470 octets sur 36 476 annoncés a arrêté toute la passe.
    erreur = urllib.error.HTTPError("https://x/", 404, "erreur", Message(), _CorpsTronque(b"<html>404"))
    try:
        res = _lire_boutique(erreur)
        check("page d'erreur coupée : ce site seul reste sans plan", res == {"shopify": False, "nb": 0, "titres": [], "titre": None,
                                                                            "erreur": "sans-plan"}, res)
    except Exception as e:
        check("page d'erreur coupée : ce site seul reste sans plan", False, repr(e))
    try:
        _lire_boutique(urllib.error.HTTPError("https://x/", 429, "erreur", Message(), _CorpsTronque(b"local_rate_limited")))
        check("429 de Shopify coupé : Frein, lu sur la partie reçue", False, "pas de Frein")
    except cat.Frein:
        check("429 de Shopify coupé : Frein, lu sur la partie reçue", True)
    except Exception as e:
        check("429 de Shopify coupé : Frein, lu sur la partie reçue", False, repr(e))

    def lire(url):
        if url == "https://site.fr/":
            return ACCUEIL
        if url == "https://site.fr/sitemap.xml":
            raise http.client.IncompleteRead(b"<urlset>")
        raise _erreur_http(404)
    cat._lire, avant = lire, cat._lire
    try:
        res = cat.lire_boutique("site.fr")
        check("plan du site coupé : page illisible, le site continue", res.get("titre") == "Volets & stores | Site", res)
    except Exception as e:
        check("plan du site coupé : page illisible, le site continue", False, repr(e))
    finally:
        cat._lire = avant


def test_lire_plans():
    print("lire_plans : boutiques Shopify une par une avec pause, les autres en parallèle")
    pauses, lus = [], []
    def lire(d):
        lus.append(d)
        return {"shopify": d.startswith("s"), "nb": 1, "titres": [d]}
    heb = {"s1.fr": "shopify", "s2.fr": "shopify", "a.fr": "autre", "b.fr": "autre", "m.fr": "mort"}.get
    res, freine = cat.lire_plans(["s1.fr", "a.fr", "s2.fr", "b.fr", "m.fr"], pauses.append, lire=lire, hebergeur=heb)
    check("chaque domaine a son plan", sorted(res) == ["a.fr", "b.fr", "m.fr", "s1.fr", "s2.fr"], res)
    check("site mort : pas lu, noté mort", "m.fr" not in lus and res.get("m.fr", {}).get("erreur") == "mort", res.get("m.fr"))
    check("10 s de pause après chaque boutique Shopify, aucune après les autres", pauses == [10, 10], pauses)
    check("pas de frein", freine is False)
    def freinee(d):
        if d == "s1.fr":
            raise cat.Frein(d)
        return lire(d)
    lus.clear()
    res, freine = cat.lire_plans(["s1.fr", "s2.fr", "a.fr"], pauses.append, lire=freinee, hebergeur=heb)
    check("frein de Shopify : signalé, les boutiques suivantes attendent", freine is True and "s1.fr" not in res and "s2.fr" not in res, res)
    check("frein de Shopify : les autres sites sont lus quand même", "a.fr" in res, res)


def test_lire_plans_sans_shopify():
    print("lire_plans après un frein de Shopify : les boutiques Shopify attendent, les autres sites sont lus")
    pauses, lus = [], []
    def lire(d):
        lus.append(d)
        return {"shopify": False, "nb": 1, "titres": [d]}
    heb = {"s1.fr": "shopify", "a.fr": "autre"}.get
    res, freine = cat.lire_plans(["s1.fr", "a.fr"], pauses.append, lire=lire, hebergeur=heb, shopify=False)
    check("boutique Shopify : ni lue ni notée", "s1.fr" not in lus and "s1.fr" not in res, (lus, res))
    check("autre site lu", res.get("a.fr", {}).get("nb") == 1, res)
    check("aucune pause sans boutique Shopify lue", pauses == [], pauses)
    check("pas de nouveau frein", freine is False)


def main():
    test_erreurs()
    test_lire_boutique_429()
    test_plan_shopify()
    test_plan_du_site()
    test_sans_plan()
    test_certificat_www()
    test_corps_tronque()
    test_lire_plans()
    test_lire_plans_sans_shopify()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
