#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le catalogue Google Ads dit exactement ce que publie la spec § 3.
Se lance seul : python3 test_google_ads_catalogue.py"""
import sys

from google_ads_catalogue import ECARTES, FICHES, TVA_PUB, coupe, cpc_plafond, marge_nette, remise_max, roas_point_mort

# handle : (plafond CPC, coupe, ROAS point mort), recopie de la spec § 3
# (prix du 01/10/2026 apres annulation de la hausse, marge au pire jour de la rotation des remises de commande,
#  TVA de 20 % sur la depense publicitaire non recuperable : franchise en base confirmee par Raji le 01/10)
SPEC = {
    "parcours-mural-5-elements": (0.85, 171, 1.62),
    "parcours-mural-3-elements": (0.68, 137, 1.74),
    "ensemble-mural-chat-5-pieces-noir": (0.57, 114, 2.50),
    "ensemble-mural-chat-5-pieces-bois-clair": (0.57, 114, 2.50),
    "le-massif": (0.84, 169, 2.47),
    "arbre-a-chat-170-cm-multi-niveaux": (0.96, 192, 1.97),
    "arbre-a-chat-compact-2-configurations": (0.60, 120, 1.97),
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


def test_tva_sur_la_pub_et_arrondis_prudents():
    """En franchise, chaque euro de pub coute 1,20 € : les seuils se lisent en depense HT affichee.
    Plafond et coupe arrondis vers le bas, ROAS de point mort vers le haut."""
    assert TVA_PUB == 1.20
    assert cpc_plafond(82.50) == 0.68   # 0,6875 : vers le bas, jamais 0,69
    assert coupe(82.50) == 137          # 137,5 : vers le bas, jamais 138
    assert roas_point_mort(143, 68.78) == 2.50  # 2,4949 : vers le haut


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
