#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fonctions pures de veilleur_bascule.py : le verdict sur le theme MAIN, et les
ecarts au dela des cinq fichiers attendus.
Se lance seul (python3 test_veilleur_bascule.py) ou sous pytest."""
import sys

from veilleur_bascule import ecarts_inattendus, verdict


def test_verdict():
    assert verdict("2", "2", "1") == "bascule"
    assert verdict("1", "2", "1") == "attente"
    assert verdict("9", "2", "1") == "inattendu"


def test_ecarts_ignore_les_fichiers_attendus():
    attendus = ["sections/a.liquid", "sections/b.liquid"]
    assert ecarts_inattendus(["sections/a.liquid", "sections/b.liquid"], [], [], attendus) == []


def test_ecarts_liste_tout_le_reste_dans_l_ordre():
    attendus = ["sections/a.liquid", "sections/b.liquid"]
    e = ecarts_inattendus(["sections/a.liquid", "sections/z.liquid"], ["x.json"], ["y.json"], attendus)
    assert e == ["modifie : sections/z.liquid", "seulement ancien : x.json", "seulement GMC : y.json"]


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
