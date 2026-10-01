#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le catalogue Google Ads dit exactement ce que publie la spec § 3.
Se lance seul : python3 test_google_ads_catalogue.py"""
import sys

from google_ads_catalogue import ECARTES, FICHES

# handle : (plafond CPC, coupe, ROAS point mort), recopie de la spec § 3
SPEC = {
    "parcours-mural-5-elements": (1.13, 226, 1.32),
    "parcours-mural-3-elements": (0.82, 165, 1.44),
    "ensemble-mural-chat-5-pieces-noir": (0.75, 149, 1.99),
    "ensemble-mural-chat-5-pieces-bois-clair": (0.75, 149, 1.99),
    "le-massif": (1.22, 243, 1.88),
    "arbre-a-chat-170-cm-multi-niveaux": (1.25, 251, 1.59),
    "arbre-a-chat-compact-2-configurations": (0.82, 165, 1.56),
}


def test_sept_fiches_quatre_muraux_trois_arbres():
    assert len(FICHES) == 7
    assert sum(f["groupe"] == "Muraux" for f in FICHES) == 4
    assert sum(f["groupe"] == "Arbres" for f in FICHES) == 3


def test_valeurs_de_la_spec():
    for f in FICHES:
        assert (f["plafond"], f["coupe"], f["roas_pm"]) == SPEC[f["handle"]], f["handle"]


def test_aucune_fiche_ecartee():
    assert not {f["handle"] for f in FICHES} & set(ECARTES)
    assert len(ECARTES) == 4


def test_marge_positive_et_sous_prix_moins_cout():
    for f in FICHES:
        assert 0 < f["marge"] < f["prix"] - f["cout"], f["handle"]


def test_identifiants_uniques():
    for cle in ("handle", "produit", "variante", "sku"):
        valeurs = [f[cle] for f in FICHES]
        assert len(set(valeurs)) == len(valeurs), cle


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
