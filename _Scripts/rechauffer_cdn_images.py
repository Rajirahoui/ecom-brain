#!/usr/bin/env python3
"""Prechauffe le CDN d'images d'un store Shopify : chaque taille servie par le theme
est fabriquee d'avance, avant qu'un client ne la demande.

Usage :
    python3 _Scripts/rechauffer_cdn_images.py https://estrora.com [--dry-run]

Pourquoi (mesure du 2026-09-27 sur estrora.com) : Shopify fabrique chaque taille
d'image a la premiere demande, depuis les Etats-Unis (en-tete `x-dc: gcp-us-east1`).
Une taille jamais demandee met 0,5 a 1,2 s a sortir ; une fois en cache chez
Cloudflare, 0,1 s. Le cache est separe par famille de navigateurs : Chrome et Firefox
partagent le leur, Safari a le sien. Un store peu visite sert donc souvent des tailles
froides, et le client voit le fond du cadre avant la photo.

Ce que fait le script : il lit la page d'accueil, les collections et chaque fiche
produit, releve toutes les adresses d'images que le theme y ecrit (src, srcset,
attributs data-, JSON), puis demande chacune en HEAD avec l'en-tete Accept de Chrome
puis de Safari. Un HEAD suffit a remplir le cache, sans telecharger l'image.

Limite : Cloudflare garde son cache par point de presence. Lance d'ici, le script
rechauffe le noeud le plus proche (Bruxelles le 2026-09-27), pas celui d'un client a
Marseille. Le prechargement dans le theme reste la protection de tous les clients ;
ce script sert apres un changement d'images ou de theme, et pour les tests de Raji.

Danger : Shopify limite les connexions trop bavardes. Le 2026-09-27, la premiere
version (8 requetes en parallele, 3 468 en 4 min 30) a fait renvoyer des 503
« Un probleme est survenu lors du chargement de ce site » (Retry-After ~2 min) a
toute la connexion de Raji : il ne voyait plus son site depuis son telephone, en
wifi a la maison. Le reste du monde n'etait pas touche. D'ou : une requete a la
fois, une pause d'une seconde entre deux, et arret net au premier 503 ou 429.
Le site entier prend donc pres d'une heure : le lancer quand Raji ne travaille pas
sur le store depuis la meme connexion.
"""

import argparse
import collections
import json
import re
import sys
import time
import urllib.error
import urllib.request

ACCEPTS = {
    "chrome": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
    "safari": ("image/webp,image/avif,image/jxl,image/heic,image/heic-sequence,video/*;q=0.8,"
               "image/png,image/svg+xml,image/*;q=0.8,*/*;q=0.5"),
}
AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) rechauffer_cdn_images"

_URL = re.compile(
    r"(?:https?:)?//[^\s\"'<>(),]+?/(?:cdn/shop/(?:files|products)|s/files/[^\s\"'<>(),]*?files)/"
    r"[^\s\"'<>(),]+")
_EXTENSIONS_IMAGE = re.compile(r"\.(?:png|jpe?g|webp|gif|avif)$", re.I)


def extraire_urls_images(html):
    """Adresses absolues des images produit ecrites dans une page, sans doublon."""
    texte = (html.replace("\\/", "/").replace("\\u0026", "&").replace("&amp;", "&"))
    urls = set()
    # Le motif ne retient que /cdn/shop/files, /cdn/shop/products et cdn.shopify.com :
    # les fichiers du theme (/cdn/shop/t/...) n'y entrent jamais.
    for brute in _URL.findall(texte):
        if not _EXTENSIONS_IMAGE.search(brute.split("?", 1)[0]):
            continue
        urls.add("https:" + brute if brute.startswith("//") else brute)
    return urls


def requete_head(url, accept, delai=20, ouvrir=urllib.request.urlopen):
    """Statut du cache Cloudflare pour cette adresse (HIT, MISS...) apres un HEAD.
    503 et 429 valent LIMITE : Shopify demande de ralentir."""
    req = urllib.request.Request(url, method="HEAD", headers={"Accept": accept, "User-Agent": AGENT})
    try:
        with ouvrir(req, timeout=delai) as rep:
            return rep.headers.get("cf-cache-status") or "?"
    except urllib.error.HTTPError as e:
        if e.code in (429, 503):
            return "LIMITE"
        return "HTTP %d" % e.code


def rechauffer(urls, requete=requete_head, pause=1.0, dormir=time.sleep):
    """Demande chaque adresse une fois par famille de navigateurs, une a la fois, avec
    une pause entre deux. Renvoie le bilan des statuts du cache. Une erreur reseau
    est comptee et n'arrete rien ; une LIMITE arrete tout, sur-le-champ."""
    bilan = collections.Counter()
    taches = [(u, a) for u in urls for a in ACCEPTS.values()]
    for n, (url, accept) in enumerate(taches):
        if n:
            dormir(pause)
        try:
            statut = requete(url, accept)
        except Exception:
            statut = "ERREUR"
        bilan[statut] += 1
        if statut == "LIMITE":
            break
    return dict(bilan)


def _lire(url, delai=30):
    req = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(req, timeout=delai) as rep:
        return rep.read().decode("utf-8", "replace")


def pages_du_store(base):
    """Accueil, collections et fiches produit publiees, lues par les JSON publics."""
    pages = [base + "/"]
    for h in json.loads(_lire(base + "/collections.json?limit=250")).get("collections", []):
        pages.append(base + "/collections/" + h["handle"])
    for p in json.loads(_lire(base + "/products.json?limit=250")).get("products", []):
        pages.append(base + "/products/" + p["handle"])
    return pages


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("base", help="adresse du store, ex. https://estrora.com")
    ap.add_argument("--dry-run", action="store_true", help="relever les adresses sans les demander")
    ap.add_argument("--pause", type=float, default=1.0, help="secondes entre deux requetes (defaut 1)")
    args = ap.parse_args()
    base = args.base.rstrip("/")

    urls = set()
    pages = pages_du_store(base)
    for page in pages:
        time.sleep(args.pause)
        try:
            urls |= extraire_urls_images(_lire(page))
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                print("Shopify limite cette connexion (HTTP %d) : arret. Reessayer plus tard." % e.code)
                return 1
            print("page illisible : %s (HTTP %d)" % (page, e.code), file=sys.stderr)
        except Exception as e:
            print("page illisible : %s (%s)" % (page, e), file=sys.stderr)
    print("%d pages lues, %d adresses d'images" % (len(pages), len(urls)))
    if args.dry_run:
        return 0

    bilan = rechauffer(sorted(urls), pause=args.pause)
    print("%d demandes (x%d familles de navigateurs) : %s" % (
        sum(bilan.values()), len(ACCEPTS),
        ", ".join("%s %d" % (k, v) for k, v in sorted(bilan.items()))))
    print("MISS = taille fabriquee a l'instant (elle etait froide) ; HIT = deja prete.")
    if bilan.get("LIMITE"):
        print("Arret sur LIMITE : Shopify demande de ralentir. Reessayer plus tard, pause plus longue.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
