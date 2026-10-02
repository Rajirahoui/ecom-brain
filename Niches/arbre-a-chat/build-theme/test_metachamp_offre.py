#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le metachamp offre.courante porte le montant et le seuil.

Sans eux, l'encart de la fiche ne peut pas calculer le prix au panier : il
devrait les deviner dans le texte, et un texte qui change ferait mentir le prix.
"""
from offres import ROTATION, completer_metachamp, valeur_metachamp

FIN = "2026-10-02T22:14:00+02:00"


def test_le_metachamp_porte_montant_et_seuil():
    v = valeur_metachamp(ROTATION[0], FIN)
    assert v["montant"] == ROTATION[0]["montant"]
    assert v["seuil"] == ROTATION[0]["seuil"]


def test_le_metachamp_garde_les_champs_que_le_theme_lit_deja():
    v = valeur_metachamp(ROTATION[0], FIN)
    for cle in ("cle", "titre", "bandeau", "bandeau_court", "badge", "cible", "fin"):
        assert v[cle], cle
    assert v["fin"] == FIN
    assert v["badge"] == f"{ROTATION[0]['montant']} € DE REMISE"


def test_completer_retrouve_l_offre_par_sa_cle_et_garde_la_fin():
    ancien = {"cle": "vingt-des-deux-cents", "titre": "x", "fin": FIN}
    v = completer_metachamp(ancien)
    assert v["montant"] == 20 and v["seuil"] == 200
    assert v["fin"] == FIN


def test_completer_refuse_une_cle_inconnue():
    assert completer_metachamp({"cle": "inconnue", "fin": FIN}) is None


def test_completer_refuse_un_metachamp_sans_fin():
    assert completer_metachamp({"cle": ROTATION[0]["cle"]}) is None
