#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests de la passe de prix qui ramene le catalogue au multiplicateur cible."""
import pytest

from prix_marge import CIBLE, arrondi_commercial, nouveau_prix


def test_arrondi_sous_cent_euros_finit_en_quatre_vingt_dix():
    assert arrondi_commercial(65.23) == 65.90
    assert arrondi_commercial(68.02) == 68.90


def test_arrondi_deja_en_quatre_vingt_dix_ne_bouge_pas():
    assert arrondi_commercial(65.90) == 65.90


def test_arrondi_au_dessus_de_cent_euros_finit_en_entier():
    assert arrondi_commercial(186.05) == 187.00
    assert arrondi_commercial(239.38) == 240.00


def test_l_arrondi_ne_descend_jamais_sous_la_valeur_demandee():
    # arrondir vers le bas ferait repasser le produit sous la cible, ce que
    # toute la passe cherche a eviter.
    for v in (65.23, 68.02, 186.05, 239.38, 152.30, 99.01):
        assert arrondi_commercial(v) >= v


def test_un_produit_deja_au_dessus_de_la_cible_ne_bouge_pas():
    # Le Massif : 229 pour 97,33, x2,35. Au-dessus de 2,25, on n'y touche pas.
    assert nouveau_prix(229.00, 97.33) is None


def test_un_produit_sous_la_cible_remonte_juste_au_dessus():
    # planche lot de 2 : 59,90 pour 28,99, x2,07.
    p = nouveau_prix(59.90, 28.99)
    assert p is not None
    assert p / 28.99 >= CIBLE


def test_un_produit_sans_cout_ne_bouge_pas():
    assert nouveau_prix(59.90, None) is None
    assert nouveau_prix(59.90, 0) is None
