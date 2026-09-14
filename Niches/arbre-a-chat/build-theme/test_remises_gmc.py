#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gardes pures de remises_gmc.py : l'ensemble exact des quatre titres, le
statut attendu par action. Aucun appel API ici.
Se lance seul (python3 test_remises_gmc.py) ou sous pytest."""
import sys
from contextlib import contextmanager

from remises_gmc import verifier_titres, TITRES, statut_attendu


@contextmanager
def raises(exc, match=None):
    try:
        yield
    except exc as e:
        assert match is None or match in str(e), f"message {str(e)!r} sans {match!r}"
        return
    raise AssertionError(f"{exc.__name__} attendue, rien leve")


def test_les_quatre_titres_exacts_passent():
    verifier_titres(set(TITRES))


def test_un_titre_en_trop_arrete():
    with raises(ValueError, match="CH-REMISE-X"):
        verifier_titres(set(TITRES) | {"CH-REMISE-X"})


def test_un_titre_manquant_arrete():
    with raises(ValueError, match="CH-REMISE-PIECES"):
        verifier_titres(set(TITRES) - {"CH-REMISE-PIECES"})


def test_une_remise_hors_prefixe_est_ignoree():
    verifier_titres(set(TITRES) | {"Livraison offerte"})


def test_statut_attendu_par_action():
    assert statut_attendu("desactiver") == "EXPIRED"  # Shopify ne connait pas INACTIVE
    assert statut_attendu("reactiver") == "ACTIVE"
    with raises(KeyError):
        statut_attendu("supprimer")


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
