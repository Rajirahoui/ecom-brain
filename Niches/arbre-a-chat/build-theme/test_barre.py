#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le registre du prix barre.

Le prix barre doit etre le plus bas prix des 30 jours precedents (code de la
consommation, art. L112-1-1). Chaque test fixe une facon de le violer : barrer
un produit monte depuis moins de 30 jours, ou barrer deux fois de suite le meme
produit alors que le prix remise du premier passage est devenu la reference.
"""
import datetime as dt

from barre import a_marquer, libre, libre_apres_hausse, montes

FIN = "2026-10-03T22:14:00+02:00"
AUJ = dt.date(2026, 10, 2)


def _p(handle, prix_max, libre_des=None, barre_fin=None):
    return {"id": f"gid://shopify/Product/{handle}", "handle": handle,
            "prix_max": prix_max, "libre_des": libre_des, "barre_fin": barre_fin}


def test_sans_date_le_produit_est_libre():
    assert libre(None, AUJ) is True


def test_avant_la_date_le_produit_n_est_pas_libre():
    assert libre("2026-10-31", AUJ) is False


def test_le_jour_meme_le_produit_est_libre():
    assert libre("2026-10-31", dt.date(2026, 10, 31)) is True


def test_un_produit_libre_au_dessus_du_seuil_est_marque_pour_30_jours():
    m = a_marquer([_p("le-massif", 229)], 200, FIN, AUJ)
    assert m == [("gid://shopify/Product/le-massif", FIN, "2026-11-02")]


def test_sous_le_seuil_rien():
    assert a_marquer([_p("arbre-170", 199)], 200, FIN, AUJ) == []


def test_egal_au_seuil_marque():
    assert len(a_marquer([_p("x", 200)], 200, FIN, AUJ)) == 1


def test_un_produit_monte_il_y_a_moins_de_30_jours_n_est_pas_marque():
    assert a_marquer([_p("arbre-184", 199, libre_des="2026-10-31")], 120, FIN, AUJ) == []


def test_un_produit_barre_il_y_a_moins_de_30_jours_n_est_pas_remarque():
    deja = _p("le-massif", 229, libre_des="2026-11-01", barre_fin="2026-10-02T22:14:00+02:00")
    assert a_marquer([deja], 200, FIN, AUJ) == []


def test_la_repose_de_la_meme_offre_reporte_la_marque():
    # Relance le meme jour : l'offre remplacee avait marque ce produit. Il garde
    # son barre sur la nouvelle fin, sans consommer un second passage.
    ancienne = "2026-10-03T21:00:00+02:00"
    deja = _p("le-massif", 229, libre_des="2026-11-02", barre_fin=ancienne)
    m = a_marquer([deja], 200, FIN, AUJ, fin_remplacee=ancienne)
    assert m == [("gid://shopify/Product/le-massif", FIN, "2026-11-02")]


def test_montes_compare_variante_par_variante():
    avant = {"a": {"v1": 169.0}, "b": {"v2": 89.9, "v3": 19.9}, "c": {"v4": 229.0}}
    apres = {"a": {"v1": 199.0}, "b": {"v2": 90.9, "v3": 19.9}, "c": {"v4": 229.0}}
    assert montes(avant, apres) == ["a", "b"]


def test_une_baisse_n_est_pas_une_hausse():
    assert montes({"m": {"v": 249.0}}, {"m": {"v": 229.0}}) == []


def test_un_produit_absent_du_releve_n_est_pas_compte_monte():
    assert montes({}, {"neuf": {"v": 50.0}}) == []


def test_apres_une_hausse_le_barre_attend_30_jours():
    assert libre_apres_hausse(dt.date(2026, 10, 1)) == "2026-10-31"
