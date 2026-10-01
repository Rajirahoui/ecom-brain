#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""evaluer() voit chaque defaut connu, publication_google() refuse l'ambiguite.
Se lance seul : python3 test_verif_flux_google_ads.py"""
import sys

from verif_flux_google_ads import evaluer, publication_google

ATTENDU = {"variante": 58302478745983, "prix": 149.00}


def noeud(**change):
    n = {"status": "ACTIVE", "onlineStoreUrl": "https://chateliers.com/products/x",
         "publishedOnPublication": True,
         "variants": {"nodes": [{"id": "gid://shopify/ProductVariant/58302478745983",
                                 "price": "149.00", "compareAtPrice": None}]}}
    n.update(change)
    return n


def test_fiche_conforme():
    assert evaluer(noeud(), ATTENDU) == []


def test_fiche_introuvable():
    assert evaluer(None, ATTENDU) == ["fiche introuvable"]


def test_non_publiee_sur_le_canal():
    assert "non publiee sur le canal Google" in evaluer(noeud(publishedOnPublication=False), ATTENDU)


def test_brouillon():
    assert any(e.startswith("statut DRAFT") for e in evaluer(noeud(status="DRAFT"), ATTENDU))


def test_prix_different():
    n = noeud()
    n["variants"]["nodes"][0]["price"] = "139.00"
    assert any(e.startswith("prix 139.00") for e in evaluer(n, ATTENDU))


def test_prix_barre_sous_le_prix():
    """Le cas reel du cactus : le cout (39,30) saisi en prix barre."""
    n = noeud()
    n["variants"]["nodes"][0]["compareAtPrice"] = "39.30"
    assert any(e.startswith("prix barre") for e in evaluer(n, ATTENDU))


def test_mauvaise_variante():
    n = noeud()
    n["variants"]["nodes"][0]["id"] = "gid://shopify/ProductVariant/1"
    assert any(e.startswith("variante") for e in evaluer(n, ATTENDU))


def test_publication_unique():
    noeuds = [{"id": "gid://a", "name": "Online Store"}, {"id": "gid://g", "name": "Google & YouTube"}]
    assert publication_google(noeuds) == "gid://g"


def test_publication_absente_ou_ambigue():
    for noeuds in ([{"id": "a", "name": "Online Store"}],
                   [{"id": "g1", "name": "Google & YouTube"}, {"id": "g2", "name": "Google"}]):
        try:
            publication_google(noeuds)
        except SystemExit:
            continue
        raise AssertionError(f"aurait du refuser : {noeuds}")


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
