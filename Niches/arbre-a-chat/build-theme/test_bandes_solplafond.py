# -*- coding: utf-8 -*-
"""Garde des images de bande des trois fiches sol-plafond.

Une bande ne porte aucun texte dans son image (decision de Raji du 27/09) : la
colonne d'a cote dit deja tout. Les sources sont donc les versions « -nu » des
slides, et le packshot pour la bande des cotes.

Aucun reseau. Lancable sans pytest.
"""
import json
import tempfile
from pathlib import Path

import bandes_solplafond as b
import carrousel_solplafond as c

CONTENU = json.loads((Path(__file__).parent / "solplafond_contenu.json").read_text(encoding="utf-8"))
DOSSIERS = {"beige": "chat-a8-beige256/", "vert": "chat-a7-palmier/", "brun": "chat-a9-champignon/"}


def test_neuf_noms_distincts():
    noms = [n for _s, n in b.A_DERIVER]
    assert len(noms) == len(set(noms)) == 9


def test_les_noms_couvrent_exactement_ce_que_la_copy_demande():
    demandes = {x["src"] for cle in CONTENU for x in CONTENU[cle]["bandes"] if "src" in x}
    produits = {n for _s, n in b.A_DERIVER}
    assert demandes == produits, (demandes - produits, produits - demandes)


def test_aucune_source_ne_porte_de_gravure():
    graves = {f for _k, f, _s, t, _v, _sc in c.SLIDES if t}
    for src, nom in b.A_DERIVER:
        assert src.split("/")[-1] not in graves, (nom, src)


def test_chaque_source_vient_du_dossier_de_son_coloris():
    for src, nom in b.A_DERIVER:
        cle = nom.split("-")[2]
        assert src.startswith(DOSSIERS[cle]), (nom, src)


def test_l_alt_vient_de_la_copy():
    alts = {x["src"]: x["alt"] for cle in CONTENU for x in CONTENU[cle]["bandes"] if "src" in x}
    for _src, nom in b.A_DERIVER:
        assert b.alt(nom) == alts[nom]


def test_chaque_derive_tient_sous_250_ko():
    manquantes = [s for s, _n in b.A_DERIVER if not (b.ASSETS / s).exists()]
    if manquantes:
        raise AssertionError(f"sources absentes, finir les rendus d'abord : {manquantes}")
    with tempfile.TemporaryDirectory() as d:
        for src, nom in b.A_DERIVER:
            out = b.deriver(src, Path(d) / f"{nom}.webp")
            assert out.stat().st_size <= 250 * 1024, (nom, out.stat().st_size)


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
