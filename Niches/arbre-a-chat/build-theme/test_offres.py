#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests du moteur d'offres tournantes.

La regle que ces tests protegent : ce qui tourne toutes les 24 heures ne
touche jamais au prix d'un produit. Une baisse de prix se refere au prix le
plus bas des 30 jours precedents ; repetee chaque jour, elle ne laisserait
plus rien a barrer au bout de trois jours.
"""
import datetime as dt

from offres import ROTATION, fin_de_journee, offre_du_jour


def test_la_rotation_a_trois_creneaux():
    assert len(ROTATION) == 3


def test_chaque_creneau_a_une_cle_unique():
    cles = [o["cle"] for o in ROTATION]
    assert len(set(cles)) == len(cles)


def test_le_jour_choisit_le_creneau_par_modulo():
    a = offre_du_jour(dt.date(2026, 10, 1))
    b = offre_du_jour(dt.date(2026, 10, 2))
    c = offre_du_jour(dt.date(2026, 10, 3))
    d = offre_du_jour(dt.date(2026, 10, 4))
    assert {a["cle"], b["cle"], c["cle"]} == {o["cle"] for o in ROTATION}
    assert d["cle"] == a["cle"]


def test_deux_appels_le_meme_jour_rendent_la_meme_offre():
    # idempotence : relancer le script ne doit pas empiler une seconde remise.
    j = dt.date(2026, 10, 7)
    assert offre_du_jour(j) == offre_du_jour(j)


def test_la_fin_est_minuit_du_jour_meme():
    fin = fin_de_journee(dt.datetime(2026, 10, 1, 14, 30))
    assert fin.day == 1
    assert fin.hour == 23
    assert fin.minute == 59


def test_la_fin_reste_dans_la_journee_meme_a_une_seconde_pres():
    fin = fin_de_journee(dt.datetime(2026, 10, 1, 23, 58, 59))
    assert fin.day == 1
    assert fin > dt.datetime(2026, 10, 1, 23, 58, 59)


def test_aucune_offre_ne_touche_au_prix_du_produit_principal():
    # la regle qui tient tout l'edifice.
    for o in ROTATION:
        assert o["type"] in ("cadeau", "panier", "second_article")
        assert "prix_produit" not in o


def test_chaque_offre_porte_son_texte_de_bandeau_et_son_badge():
    # le texte est ecrit par la commande qui pose la remise, jamais a la main.
    for o in ROTATION:
        assert o["bandeau"].strip()
        assert o["badge"].strip()
        assert o["bandeau"] == o["bandeau"].upper()


def test_aucun_tiret_cadratin_dans_les_textes_clients():
    # regle de Raji : zero tiret cadratin dans tout ce qui s'ecrit.
    for o in ROTATION:
        for champ in ("titre", "badge", "bandeau"):
            assert "—" not in o[champ], f"{o['cle']} porte un cadratin dans {champ}"
