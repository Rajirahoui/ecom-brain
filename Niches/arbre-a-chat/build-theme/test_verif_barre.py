#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le harnais du prix barre, sur fixtures.

Un barre ment s'il apparait sur un produit non eligible, s'il annonce un
montant faux, s'il survit a l'echeance, ou si les donnees structurees suivent
le prix remise au lieu du prix produit que le flux Google porte.
"""
import datetime as dt

from verif_barre import barres, controles_barre, prix_jsonld


def _fin(h):
    return (dt.datetime.now().astimezone() + dt.timedelta(hours=h)).isoformat(timespec="seconds")


def _page(fin, barre="229,00 €", actuel="209,00 €", ld="229.00", avec_barre=True):
    b = (f'<s class="ch-prix-barre" data-ch-seuil="20000" data-ch-montant="2000" '
         f'data-ch-fin="{fin}" data-ch-seul="22900" style="x">{barre}</s>'
         f'<span class="ch-prix-actuel" style="y">{actuel}</span>') if avec_barre else (
         '<span style="font-size: 21px;">229,00 €</span>')
    return (f'<div data-ch-bloc="prix">{b}</div>'
            f'<script type="application/ld+json">{{"@type":"Product","offers":{{"price":"{ld}"}}}}</script>')


def test_lit_le_barre_et_le_prix_d_a_cote():
    fin = _fin(3)
    assert barres(_page(fin)) == [{"barre": "229,00 €", "actuel": "209,00 €", "fin": fin,
                                   "seuil": 20000, "montant": 2000}]


def test_lit_le_prix_des_donnees_structurees():
    assert prix_jsonld(_page(_fin(3))) == ["229.00"]


def test_produit_eligible_barre_juste():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin), True, 22900, 2000, fin))
    assert all(res.values()), res


def test_montant_faux_vu():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, actuel="219,00 €"), True, 22900, 2000, fin))
    assert res["le prix a cote du barre vaut le prix moins le montant"] is False


def test_barre_qui_n_est_pas_le_prix_produit_vu():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, barre="249,00 €"), True, 22900, 2000, fin))
    assert res["le barre est le prix produit"] is False


def test_donnees_structurees_au_prix_remise_vues():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, ld="209.00"), True, 22900, 2000, fin))
    assert res["les donnees structurees gardent le prix produit"] is False


def test_produit_non_eligible_ne_doit_pas_etre_barre():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin), False, 22900, 2000, fin))
    assert res["produit non eligible, aucun barre"] is False


def test_produit_non_eligible_sans_barre_vert():
    res = dict(controles_barre(_page(_fin(3), avec_barre=False), False, 22900, 2000, None))
    assert all(res.values()), res


def test_eligible_mais_barre_absent_vu():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, avec_barre=False), True, 22900, 2000, fin))
    assert res["un barre est rendu"] is False


def test_date_du_barre_differente_de_l_offre_vue():
    fin, autre = _fin(3), _fin(5)
    res = dict(controles_barre(_page(autre), True, 22900, 2000, fin))
    assert res["la date du barre est celle de l'offre"] is False
