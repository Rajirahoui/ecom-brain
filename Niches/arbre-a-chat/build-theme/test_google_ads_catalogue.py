#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le catalogue Google Ads dit exactement ce que publie la spec § 3.
Se lance seul : python3 test_google_ads_catalogue.py"""
import sys

from google_ads_catalogue import ECARTES, FICHES, marge_nette, remise_max

# handle : (plafond CPC, coupe, ROAS point mort), recopie de la spec § 3
# (prix du 01/10/2026 apres annulation de la hausse, marge au pire jour de la rotation des remises de commande)
SPEC = {
    "parcours-mural-5-elements": (1.03, 206, 1.35),
    "parcours-mural-3-elements": (0.82, 165, 1.44),
    "ensemble-mural-chat-5-pieces-noir": (0.69, 138, 2.08),
    "ensemble-mural-chat-5-pieces-bois-clair": (0.69, 138, 2.08),
    "le-massif": (1.02, 204, 2.05),
    "arbre-a-chat-170-cm-multi-niveaux": (1.16, 231, 1.64),
    "arbre-a-chat-compact-2-configurations": (0.73, 145, 1.64),
}


def test_sept_fiches_quatre_muraux_trois_arbres():
    assert len(FICHES) == 7
    assert sum(f["groupe"] == "Muraux" for f in FICHES) == 4
    assert sum(f["groupe"] == "Arbres" for f in FICHES) == 3


def test_valeurs_de_la_spec():
    for f in FICHES:
        assert (f["plafond"], f["coupe"], f["roas_pm"]) == SPEC[f["handle"]], f["handle"]


def test_remise_au_pire_jour_de_la_rotation():
    """Une commande d'une seule fiche : 10 € des 120, 20 € des 200, 35 € des 300."""
    assert remise_max(119.0) == 0
    assert remise_max(139.0) == 10
    assert remise_max(229.0) == 20
    assert remise_max(300.0) == 35


def test_marge_nette_formule():
    """Encaisse - cout - paiement (1,5 % + 0,25) - provision retours (5 % de cout + port)."""
    assert marge_nette(149.0, 31.30, 15) == 103.05
    assert marge_nette(229.0, 97.33, 30) == 101.92
    assert marge_nette(119.0, 32.11, 15) == 82.5  # sous 120 € : aucune remise


def test_aucune_fiche_ecartee():
    assert not {f["handle"] for f in FICHES} & set(ECARTES)
    assert len(ECARTES) == 4


def test_marge_positive_et_sous_encaisse_moins_cout():
    for f in FICHES:
        assert 0 < f["marge"] < f["encaisse"] - f["cout"], f["handle"]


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
