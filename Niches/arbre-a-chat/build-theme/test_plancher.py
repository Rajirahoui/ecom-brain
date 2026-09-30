#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests du plafond de remise, borne par le plancher de marge.

Les chiffres viennent du releve de sourcing du 2026-08-30 et de ses
corrections : ils ne sont pas inventes pour faire passer un test.
"""
from plancher import pire_variante, plafond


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


def v(prix, cout):
    return {"price": prix, "inventoryItem": {"unitCost": {"amount": cout} if cout else None}}


def test_la_pire_variante_decide_pas_la_premiere():
    # une remise produit s'applique a TOUTES les variantes : c'est la moins bien
    # margee qui commande. Les poteaux : unite, lot de 2, lot de 4.
    vs = [v("19.90", "6.00"), v("27.90", "12.00"), v("49.90", "24.00")]
    prix, cout = pire_variante(vs)
    assert (prix, cout) == (49.90, 24.00)  # x2,08, le pire des trois


def test_la_pire_variante_ignore_celles_sans_cout():
    # une variante sans cout releve ne vaut pas un cout de zero, qui la ferait
    # passer pour infiniment rentable et masquerait les autres.
    vs = [v("19.90", None), v("27.90", "12.00")]
    assert pire_variante(vs) == (27.90, 12.00)


def test_aucune_variante_avec_cout_rend_rien():
    assert pire_variante([v("19.90", None)]) == (19.90, None)
