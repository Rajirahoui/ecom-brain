#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lecture du signal gcs et verdicts des trois moments du consentement.
Se lance seul : python3 test_verif_consent_google.py"""
import sys

from verif_consent_google import (ad_storage, est_requete_pub, lire_gcs,
                                  verdict_accepte, verdict_avant, verdict_refuse)

PUB = "https://googleads.g.doubleclick.net/pagead/viewthroughconversion/18457515678/?gcs={}&gcd=13r3r3r3r5l1"
PUB_SANS_GCD = "https://www.google.com/pagead/1p-user-list/18457515678/?gcs={}"
PUB_SANS_GCS = "https://googleads.g.doubleclick.net/pagead/viewthroughconversion/18457515678/?x=1"
AUTRE = "https://chateliers.com/cdn/shop/files/a.jpg"


def test_lecture_gcs():
    assert lire_gcs(PUB.format("G100")) == "G100"
    assert lire_gcs(PUB_SANS_GCS) is None


def test_ad_storage():
    assert ad_storage("G100") is False
    assert ad_storage("G101") is False
    assert ad_storage("G110") is True
    assert ad_storage("G111") is True
    assert ad_storage("G1--") is None
    assert ad_storage(None) is None


def test_requete_publicitaire():
    assert est_requete_pub(PUB.format("G100"))
    assert est_requete_pub("https://www.google.com/ccm/collect?gcs=G100")
    assert not est_requete_pub(AUTRE)


def test_avant_refus_par_defaut_conforme():
    assert verdict_avant([PUB.format("G100"), AUTRE], ["_shopify_y"]) == []


def test_avant_sans_requete_google_conforme():
    """Balise retenue jusqu'au choix : strict, donc conforme."""
    assert verdict_avant([AUTRE], []) == []


def test_avant_accord_ou_absence_de_signal_echoue():
    assert verdict_avant([PUB.format("G111")], [])
    assert verdict_avant([PUB.format("G1--")], [])
    assert verdict_avant([PUB_SANS_GCS], [])


def test_avant_cookie_gcl_echoue():
    assert verdict_avant([], ["_gcl_au"])


def test_accepte_conforme():
    assert verdict_accepte([PUB.format("G111")]) == []


def test_accepte_sans_aucune_requete_echoue():
    """Point de vigilance 5 : une page vide ne doit jamais passer."""
    assert verdict_accepte([AUTRE]) == ["aucune requete Google vue apres acceptation"]


def test_accepte_sans_accord_ou_sans_gcd_echoue():
    assert verdict_accepte([PUB.format("G100")]) == ["aucune requete avec ad_storage accorde"]
    assert verdict_accepte([PUB_SANS_GCD.format("G111")]) == ["aucun parametre gcd : signaux v2 absents"]


def test_refuse():
    assert verdict_refuse([PUB.format("G100")], []) == []
    assert verdict_refuse([PUB.format("G111")], [])
    assert verdict_refuse([], ["_gcl_au"])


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
