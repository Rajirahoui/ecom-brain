"""Catalogue d'une boutique, lu dans son plan du site (sitemap) : les adresses des pages produit en donnent les noms.
Règle de Raji (2026-10-29) : juger la niche sur les produits, jamais sur le seul nom du site. Sans plan lisible, il ne
reste que le titre de la page d'accueil.

Shopify freine par adresse IP pour toutes ses boutiques à la fois : 10 s entre deux boutiques, à la charge de l'appelant.
Un 429 d'un autre hébergeur (défi anti-robot de Vercel ou de Cloudflare) ne bloque que ce site.
"""

from __future__ import annotations

import concurrent.futures
import html
import http.client
import ipaddress
import json
import re
import socket
import ssl
import urllib.error
import urllib.parse
import urllib.request

# Pages qui ne sont pas des rubriques de produits : menu de compte, pages légales, aide.
SERVICE = re.compile(r"contact|panier|compte|connexion|identifi|mentions|cgv|conditions|confidentialit|cookie|faq|livraison"
                     r"|retour|blog|accueil|aide|qui sommes|propos|plan du site|newsletter|recrutement|avis|politique|connecter", re.I)
PLANS = ("/sitemap.xml", "/sitemap_index.xml", "/1_index_sitemap.xml")
MAX_PLANS = 6  # plans lus au plus par site, robots.txt compris
SHOPIFY = ipaddress.ip_network("23.227.38.0/24")  # adresses des boutiques Shopify
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36"}


class Frein(Exception):
    """Shopify répond 429 : on arrête de lire les boutiques pour cette passe."""


def classe_erreur(code: int | None, entetes=None, corps: bytes = b"") -> str:
    if code == 429:
        de_shopify = b"local_rate_limited" in corps or ((entetes or {}).get("powered-by") or "").lower() == "shopify"
        return "frein" if de_shopify else "bloque"
    if code in (403, 404):
        return "pas-shopify"
    return "autre"


def _lire(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as reponse:
        return reponse.read(5_000_000)


def _classe(e: urllib.error.HTTPError) -> str:
    try:
        corps = e.read()
    except http.client.IncompleteRead as coupe:  # corps plus court que son Content-Length (passe 7, 2026-10-30)
        corps = coupe.partial
    except (OSError, ValueError, AttributeError, http.client.HTTPException):
        corps = b""
    return classe_erreur(e.code, e.headers, corps or b"")


def _propre(brut: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", brut)).split())


def _titre_adresse(url: str) -> str:
    """« https://site.fr/12-moustiquaire-plissee.html » -> « moustiquaire plissee »."""
    segment = urllib.parse.unquote(urllib.parse.urlsplit(url).path.rstrip("/").rsplit("/", 1)[-1])
    segment = re.sub(r"\.(html?|php)$", "", segment, flags=re.I)
    return " ".join(m for m in re.split(r"[-_]+", segment) if len(m) > 1 and not m.isdigit())


def lire_boutique(domaine: str) -> dict:
    """{"shopify", "nb", "titres"} des pages produit du plan du site ; sans produit, le titre de l'accueil et l'erreur."""
    erreurs: list[str] = []
    # Certains sites n'ont de certificat que pour « www. » (avospas.com, 2026-10-29) : on les lit alors sur www.
    hote = [domaine]

    def lire(url: str) -> bytes | None:
        url = url.replace(f"://{domaine}/", f"://{hote[0]}/", 1)
        try:
            return _lire(url)
        except urllib.error.HTTPError as e:
            classe = _classe(e)
            if classe == "frein":
                raise Frein(domaine) from e
            erreurs.append(classe)
        except urllib.error.URLError as e:
            if isinstance(e.reason, ssl.SSLError) and hote[0] == domaine and not domaine.startswith("www."):
                hote[0] = f"www.{domaine}"
                return lire(url)
            erreurs.append("autre")
        except (OSError, ValueError, http.client.HTTPException):  # IncompleteRead n'est pas une OSError
            erreurs.append("autre")
        return None

    a_lire = [f"https://{domaine}{chemin}" for chemin in PLANS]
    lus: set[str] = set()
    robots_lu, shopify = False, False
    while len(lus) < MAX_PLANS:
        if not a_lire:
            if robots_lu:
                break
            robots_lu = True
            lus.add("robots")
            robots = lire(f"https://{domaine}/robots.txt") or b""
            a_lire = [a.decode("utf-8", "ignore") for a in re.findall(rb"(?im)^\s*sitemap:\s*(\S+)", robots)]
            continue
        url = a_lire.pop(0)
        if url in lus:
            continue
        lus.add(url)
        brut = lire(url)
        if not brut:
            continue
        shopify = shopify or b"sitemap_products_" in brut
        # PrestaShop met ses adresses en CDATA.
        adresses = [_propre(re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", a.decode("utf-8", "ignore"), flags=re.S))
                    for a in re.findall(rb"<loc>(.*?)</loc>", brut, re.S | re.I)]
        if b"<sitemapindex" in brut.lower():
            produits = [a for a in adresses if re.search(r"produ|product", a, re.I)]
            a_lire = (produits or adresses) + a_lire
            continue
        des_produits = bool(re.search(r"produ|product", url, re.I))
        titres = list(dict.fromkeys(t for t in map(_titre_adresse, adresses) if t and (des_produits or (" " in t and not SERVICE.search(t)))))
        if titres:
            return {"shopify": shopify, "nb": len(titres), "titres": [t[:60] for t in titres[:12]]}
    titre = None
    page = lire(f"https://{domaine}/")
    if page:
        trouve = re.search(r"<title[^>]*>(.*?)</title>", page.decode("utf-8", "ignore"), re.S | re.I)
        titre = _propre(trouve.group(1))[:140] if trouve else None
    return {"shopify": shopify, "nb": 0, "titres": [], "titre": titre, "erreur": "bloque" if "bloque" in erreurs else "sans-plan"}


def hebergeur_du(domaine: str) -> str:
    """« shopify » si le domaine pointe sur Shopify, « mort » s'il ne résout plus, sinon « autre ». Sans requête HTTP :
    Shopify ne voit rien passer."""
    try:
        adresses = {a[4][0] for a in socket.getaddrinfo(domaine, 443, proto=socket.IPPROTO_TCP)}
    except (OSError, UnicodeError):
        return "mort"
    return "shopify" if any(":" not in a and ipaddress.ip_address(a) in SHOPIFY for a in adresses) else "autre"


def lire_plans(domaines: list[str], dormir, lire=None, hebergeur=None, pause: float = 10, travailleurs: int = 8,
               shopify: bool = True) -> tuple[dict, bool]:
    """Plans de plusieurs sites. Les boutiques Shopify passent une par une, `pause` secondes après chacune ; les autres
    sites sont lus en parallèle pendant ce temps. Rend (plans, freine) : au premier frein de Shopify, les boutiques
    restantes ne sont pas lues. Avec shopify=False (Shopify freine déjà), seuls les autres sites sont lus."""
    lire, hebergeur = lire or lire_boutique, hebergeur or hebergeur_du
    plans: dict[str, dict] = {}
    freine = False
    with concurrent.futures.ThreadPoolExecutor(travailleurs) as pool:
        classes = dict(zip(domaines, pool.map(hebergeur, domaines)))
        for d in domaines:
            if classes[d] == "mort":
                plans[d] = {"shopify": False, "nb": 0, "titres": [], "titre": None, "erreur": "mort"}
        autres = {pool.submit(lire, d): d for d in domaines if classes[d] == "autre"}
        for d in (x for x in domaines if shopify and classes[x] == "shopify"):
            try:
                plans[d] = lire(d)
            except Frein:
                freine = True
                break
            dormir(pause)
        for fait in concurrent.futures.as_completed(autres):
            try:
                plans[autres[fait]] = fait.result()
            except Frein:  # boutique Shopify cachée derrière un autre hébergeur
                freine = True
    return plans, freine
