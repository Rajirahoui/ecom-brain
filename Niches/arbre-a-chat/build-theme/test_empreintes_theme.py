#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fonctions pures d'empreintes_theme.py : diff de deux releves, forme du gid.
Se lance seul (python3 test_empreintes_theme.py) ou sous pytest."""
import sys
from contextlib import contextmanager

from empreintes_theme import diff, gid


@contextmanager
def raises(exc, match=None):
    try:
        yield
    except exc as e:
        assert match is None or match in str(e), f"message {str(e)!r} sans {match!r}"
        return
    raise AssertionError(f"{exc.__name__} attendue, rien leve")


def test_diff_separe_modifies_et_absents():
    a = {"x": ("m1", 1), "y": ("m2", 2), "z": ("m3", 3)}
    b = {"x": ("m1", 1), "y": ("mX", 2), "w": ("m4", 4)}
    assert diff(a, b) == (["y"], ["z"], ["w"])


def test_diff_identique_rend_trois_listes_vides():
    a = {"x": ("m1", 1)}
    assert diff(a, dict(a)) == ([], [], [])


def test_diff_ignore_la_taille_ne_lit_que_l_empreinte():
    a = {"x": ("m1", 1)}
    b = {"x": ("m1", 999)}
    assert diff(a, b) == ([], [], [])


def test_gid_accepte_id_nu_et_gid():
    assert gid("42") == "gid://shopify/OnlineStoreTheme/42"
    assert gid(42) == "gid://shopify/OnlineStoreTheme/42"
    assert gid("gid://shopify/OnlineStoreTheme/42") == "gid://shopify/OnlineStoreTheme/42"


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
