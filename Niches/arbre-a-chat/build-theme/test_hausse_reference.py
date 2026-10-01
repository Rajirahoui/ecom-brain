#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests de la hausse qui constitue le prix de reference.

Le barre du 2 novembre ne sera licite que si le prix haut a ete reellement
pratique les 30 jours precedents. Ces tests protegent la table des tranches et
le plafond qui empeche une hausse absurde sur un petit article.
"""
from hausse_reference import PLAFOND_PCT, hausse, prix_haut


def test_au_dessus_de_cent_cinquante_euros_la_hausse_est_de_trente():
    assert hausse(229.00) == 30
    assert hausse(150.00) == 30


def test_entre_quatre_vingts_et_cent_cinquante_la_hausse_est_de_vingt():
    assert hausse(119.00) == 20
    assert hausse(80.00) == 20
    assert hausse(149.99) == 20


def test_sous_quatre_vingts_euros_la_hausse_est_de_dix():
    assert hausse(68.90) == 10
    assert hausse(50.90) == 10


def test_le_prix_haut_est_arrondi_commercialement():
    # 119 + 20 = 139, deja entier au-dessus de cent.
    assert prix_haut(119.00) == 139.00
    # 50,90 + 10 = 60,90, on garde le ,90 sous cent euros.
    assert prix_haut(50.90) == 60.90


def test_la_hausse_ne_depasse_jamais_le_plafond_en_pourcentage():
    # l'herbe a chat a 9,90 : +10 ferait +101 %, absurde pour le client qui
    # compare. Le plafond la ramene a une hausse credible.
    haut = prix_haut(9.90)
    assert haut <= 9.90 * (1 + PLAFOND_PCT) + 0.95
    assert haut > 9.90


def test_le_prix_haut_est_toujours_au_dessus_du_prix_actuel():
    for p in (9.90, 19.90, 50.90, 68.90, 90.90, 119.00, 153.00, 229.00, 240.00):
        assert prix_haut(p) > p, f"{p} ne monte pas"
