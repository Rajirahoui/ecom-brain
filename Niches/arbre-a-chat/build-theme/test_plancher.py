#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests du plafond de remise, borne par le plancher de marge.

Les chiffres viennent du releve de sourcing du 2026-08-30 et de ses
corrections : ils ne sont pas inventes pour faire passer un test.
"""
from plancher import plafond


def test_marge_confortable_autorise_vingt_pourcent():
    # hamac : 49,90 pour 18,19 de cout, x2,74. A -20 % il reste x2,19.
    assert plafond(49.90, 18.19) == 20


def test_marge_juste_plafonne_sous_vingt():
    # Le Massif : 229 pour 108,35, x2,11. Il ne supporte que -5 %.
    assert plafond(229.00, 108.35) == 5


def test_produit_deja_sous_le_plancher_est_exclu():
    # planche lot de 2 : 39,90 pour 28,99, x1,38. Aucune remise possible.
    assert plafond(39.90, 28.99) is None


def test_produit_juste_au_plancher_est_exclu():
    # exactement x2 : aucune marge a donner sans passer dessous.
    assert plafond(60.46, 30.23) is None


def test_cout_absent_exclut_le_produit():
    # un cout non releve ne vaut pas un cout de zero : on exclut, on n'invente pas.
    assert plafond(99.00, None) is None


def test_cout_zero_exclut_le_produit():
    assert plafond(99.00, 0) is None


def test_le_plancher_est_parametrable():
    # a x2,5 le hamac ne peut plus descendre a -20 %.
    assert plafond(49.90, 18.19, plancher=2.5) == 8
