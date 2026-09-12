# -*- coding: utf-8 -*-
"""Derivations de la declinaison couleur du poteau : handles, SKU, regles de copy.

Aucun reseau : ces tests ne touchent ni Shopify ni ChatGPT.
"""
import json
from pathlib import Path

import pytest

import couleurs_poteau as cp

CONTENU = Path(__file__).parent / "couleurs_contenu.json"


def contenu():
    return json.loads(CONTENU.read_text(encoding="utf-8"))


def test_handles():
    assert cp.handle_de("vert") == "poteau-sisal-de-rechange-vert"
    assert cp.handle_de("brun") == "poteau-sisal-de-rechange-brun"
    assert cp.handle_de("jute") == "poteau-jute-de-rechange"
    assert cp.handle_de("ecru") == "poteau-sisal-de-rechange"


def test_skus():
    assert cp.sku_de("vert", 1) == "CHAT-P1-POTEAU-VERT"
    assert cp.sku_de("vert", 2) == "CHAT-P1-POTEAU-VERT-X2"
    assert cp.sku_de("jute", 4) == "CHAT-P1-POTEAU-JUTE-X4"


def test_le_jute_ne_se_vend_jamais_pour_du_sisal():
    """Le jute PEUT se comparer au sisal, il ne peut jamais se presenter comme du sisal."""
    c = contenu()["jute"]
    assert c["fibre"] == "jute"
    assert "sisal" not in c["gaine"].lower()
    assert "sisal" not in c["matieres"].split(".")[0].lower()
    for champ in ("titre", "h1", "seo_titre"):
        assert "sisal" not in c[champ].lower()


def test_les_autres_couleurs_disent_sisal():
    d = contenu()
    for cle in ("vert", "brun"):
        assert d[cle]["fibre"] == "sisal"
        assert "sisal" in d[cle]["titre"].lower()


def test_copy_sans_tiret_cadratin_ni_asterisque():
    brut = CONTENU.read_text(encoding="utf-8")
    assert "—" not in brut
    assert "*" not in brut


def test_copy_sans_blocs_bannis():
    brut = CONTENU.read_text(encoding="utf-8").lower()
    assert "ce qu'il a" not in brut
    assert "ce que nous ne savons pas encore" not in brut


def test_verifie_copy_leve_sur_bloc_banni():
    with pytest.raises(SystemExit):
        cp.verifie_copy("<p>Ce qu'il a de mieux</p>", "test")


def test_verifie_copy_leve_sur_tiret_cadratin():
    with pytest.raises(SystemExit):
        cp.verifie_copy("un poteau — vraiment", "test")


def test_verifie_copy_laisse_passer_une_copy_propre():
    texte = "<p>Le sisal s'use, l'arbre reste.</p>"
    assert cp.verifie_copy(texte, "test") == texte


def test_trois_couleurs_a_creer():
    assert sorted(cp.A_CREER) == ["brun", "jute", "vert"]


def test_quatre_couleurs_au_selecteur():
    assert cp.TOUTES == ["ecru", "vert", "brun", "jute"]


def test_chaque_couleur_a_sa_teinte_de_pastille():
    d = contenu()
    for cle in cp.TOUTES:
        hexa = d[cle]["hex"]
        assert hexa.startswith("#") and len(hexa) == 7


def test_les_prix_sont_identiques_sur_toutes_les_couleurs():
    assert cp.PRIX == {1: "14.90", 2: "27.90", 4: "49.90"}
