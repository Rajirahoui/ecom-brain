# -*- coding: utf-8 -*-
"""Le nettoyeur de copy ne doit jamais toucher a du code : le 2026-09-10 on a retrouve
dans le theme live deux commentaires CSS en `/ ... /`, un selecteur universel et deux
`*=` manges, parce que `nettoyer` retire toutes les etoiles sans regarder ce qu'il tient."""
import pytest

from nettoyer_copy import nettoyer


def test_retire_les_etoiles_de_la_copy():
    assert nettoyer("Garanti 2 ans*") == "Garanti 2 ans"


def test_refuse_un_bloc_style():
    with pytest.raises(ValueError, match="code"):
        nettoyer("<style>.ch-root summary:hover *{color:#2B1F14}</style>")


def test_refuse_un_bloc_script():
    with pytest.raises(ValueError, match="code"):
        nettoyer("<script>var total = a * b;</script>")


def test_refuse_un_commentaire_css_nu():
    with pytest.raises(ValueError, match="code"):
        nettoyer("/* La barre d'achat mobile etait sticky */ .ch-bump{border:0}")


def test_refuse_du_liquid():
    with pytest.raises(ValueError, match="code"):
        nettoyer("{% if product.available %}Disponible*{% endif %}")


def test_laisse_passer_la_prose_avec_une_barre_oblique():
    # une date ou une fraction ne sont pas du code
    assert nettoyer("Livraison 5/7 jours ouvres*") == "Livraison 5/7 jours ouvres"
