"""Catalogue d'une boutique : products.json si c'est du Shopify, sinon le titre de la page d'accueil.

Shopify freine par adresse IP pour toutes ses boutiques à la fois : 10 s entre deux boutiques, à la charge de l'appelant.
"""

from __future__ import annotations

import collections
import json
import re
import urllib.error
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36"}


class Frein(Exception):
    """Shopify (ou le site) répond 429 : on arrête de lire les boutiques pour cette passe."""


def resume(produits: list[dict]) -> dict:
    types = collections.Counter((p.get("product_type") or "").strip() or "?" for p in produits)
    return {"nb": len(produits), "types": [[t, n] for t, n in types.most_common(6)], "titres": [(p.get("title") or "")[:60] for p in produits[:12]]}


def classe_erreur(code: int | None) -> str:
    if code == 429:
        return "frein"
    if code in (403, 404):
        return "pas-shopify"
    return "autre"


def _lire(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as reponse:
        return reponse.read()


def lire_boutique(domaine: str) -> dict:
    try:
        return {"shopify": True, **resume(json.loads(_lire(f"https://{domaine}/products.json?limit=250")).get("products", []))}
    except urllib.error.HTTPError as e:
        erreur = classe_erreur(e.code)
    except (urllib.error.URLError, OSError, ValueError, AttributeError):
        erreur = "autre"
    if erreur == "frein":
        raise Frein(domaine)
    titre = None
    try:
        trouve = re.search(rb"<title[^>]*>(.*?)</title>", _lire(f"https://{domaine}/"), re.S | re.I)
        titre = trouve.group(1).decode("utf-8", "ignore").strip()[:140] if trouve else None
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise Frein(domaine) from e
    except (urllib.error.URLError, OSError, ValueError):
        pass
    return {"shopify": False, "titre": titre, "erreur": erreur}
