#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le code de relance du mois : 10 %, une fois par client, non cumulable.

La date de fin est vraie et l'email la cite : une heure fausse au changement
d'heure serait une echeance mensongere.
"""
from code_relance import exclus, fin_code, nom_code, payload, titre


def test_le_nom_porte_le_mois_en_clair():
    assert nom_code(2026, 10) == "OCTOBRE10"


def test_le_nom_n_a_pas_d_accent():
    assert nom_code(2027, 2) == "FEVRIER10"
    assert nom_code(2027, 8) == "AOUT10"
    assert nom_code(2026, 12) == "DECEMBRE10"


def test_le_titre_admin_est_date():
    assert titre(2026, 10) == "CH-RELANCE-2026-10"


def test_la_fin_est_le_7_du_mois_suivant_en_heure_d_hiver():
    assert fin_code(2026, 10) == "2026-11-07T23:59:00+01:00"


def test_la_fin_est_le_7_du_mois_suivant_en_heure_d_ete():
    assert fin_code(2026, 3) == "2026-04-07T23:59:00+02:00"


def test_decembre_passe_a_janvier_suivant():
    assert fin_code(2026, 12) == "2027-01-07T23:59:00+01:00"


CAT = {
    "large": {"prix": 225.0, "cout": 100.0},    # x2,25 : garde
    "juste": {"prix": 222.3, "cout": 100.0},    # x2,223 : garde, 10 % laisse x2,0007
    "court": {"prix": 222.0, "cout": 100.0},    # x2,22 : 10 % ferait x1,998
    "sans-cout": {"prix": 50.0, "cout": None},  # cout non releve : hors perimetre
}


def test_exclut_ce_qui_passerait_sous_le_plancher_et_ce_qui_n_a_pas_de_cout():
    assert exclus(CAT) == ["court", "sans-cout"]


def test_le_code_est_de_10_pour_cent_une_fois_par_client():
    p = payload(2026, 10, "2026-10-02T20:00:00+02:00")
    assert p["code"] == "OCTOBRE10"
    assert p["customerGets"]["value"] == {"percentage": 0.1}
    assert p["appliesOncePerCustomer"] is True
    assert p["endsAt"] == "2026-11-07T23:59:00+01:00"


def test_le_code_ne_se_cumule_ni_avec_l_offre_ni_avec_les_familles():
    c = payload(2026, 10, "2026-10-02T20:00:00+02:00")["combinesWith"]
    assert c["orderDiscounts"] is False
    assert c["productDiscounts"] is False


def test_le_code_vaut_pour_tous_les_clients():
    assert payload(2026, 10, "x")["context"] == {"all": "ALL"}


def test_sans_exclus_le_code_vaut_sur_tout():
    assert payload(2026, 10, "x")["customerGets"]["items"] == {"all": True}


def test_avec_exclus_le_code_ne_vise_que_les_eligibles():
    p = payload(2026, 10, "x", eligibles=["gid://shopify/Product/1"])
    assert p["customerGets"]["items"] == {"products": {"productsToAdd": ["gid://shopify/Product/1"]}}
