#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""aligner() ramene le palier « seul » au prix reel de la variante, et rien d'autre.
Se lance seul : python3 test_aligner_paliers_mural5.py"""
import copy
import sys

from aligner_paliers_mural5 import aligner

H = "ensemble-mural-chat-5-pieces-noir"


def paliers(prix=149.0):
    return [{"cle": "seul", "nom": "L'ensemble seul", "sous_titre": "Les cinq pièces, montage libre",
             "composants": [{"handle": H, "variante": None, "prix": prix}],
             "barre": None, "prix": prix, "economie": 0.0, "offerts": ["guide", "chevilles"]}]


def test_prix_perime_corrige():
    neuf, change = aligner(paliers(149.0), H, 153.0)
    assert change is True
    assert neuf[0]["prix"] == 153.0 and neuf[0]["composants"][0]["prix"] == 153.0


def test_deja_juste_ne_change_rien():
    avant = paliers(153.0)
    neuf, change = aligner(copy.deepcopy(avant), H, 153.0)
    assert change is False and neuf == avant


def test_ne_touche_pas_le_reste():
    neuf, _ = aligner(paliers(149.0), H, 153.0)
    assert neuf[0]["nom"] == "L'ensemble seul" and neuf[0]["offerts"] == ["guide", "chevilles"]
    assert neuf[0]["barre"] is None and neuf[0]["economie"] == 0.0


def test_entree_non_modifiee():
    avant = paliers(149.0)
    aligner(avant, H, 153.0)
    assert avant[0]["prix"] == 149.0


def test_refuse_une_structure_inattendue():
    """Un pack, un barre ou un second composant : on ne devine pas, on refuse."""
    for casse in (paliers() + paliers(),
                  [dict(paliers()[0], cle="duo")],
                  [dict(paliers()[0], barre=199.0)],
                  [dict(paliers()[0], composants=paliers()[0]["composants"] * 2)],
                  [dict(paliers()[0], composants=[{"handle": "autre", "variante": None, "prix": 149.0}])]):
        try:
            aligner(casse, H, 153.0)
        except ValueError:
            continue
        raise AssertionError(f"aurait du refuser : {casse}")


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
