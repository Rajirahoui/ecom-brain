# -*- coding: utf-8 -*-
"""Garde des images de bande : poids, noms, alts, et concordance avec la copy.

Une bande de fiche porte son image servie depuis Files, plafonnee a 250 Ko :
`televerser_images.televerser` refuse au-dela, et un refus au milieu du lot
laisserait la moitie des bandes sans image.

Aucun reseau. Lancable sans pytest.
"""
import json
import tempfile
from pathlib import Path

import bandes_mural5

CONTENU = json.loads(
    (Path(__file__).parent / "mural5_contenu.json").read_text(encoding="utf-8"))


def test_les_six_noms_sont_distincts():
    noms = [n for _s, n in bandes_mural5.A_DERIVER]
    assert len(noms) == len(set(noms)) == 6


def test_chaque_derive_a_son_alt():
    for _src, nom in bandes_mural5.A_DERIVER:
        assert bandes_mural5.ALTS[nom].strip(), f"{nom} sans alt"


def test_les_noms_couvrent_exactement_ce_que_la_copy_demande():
    """Une bande qui pointe une image non derivee rend un trou dans la page."""
    demandes = {b["src"] for cle in ("clair", "noir")
                for b in CONTENU[cle]["bandes"] if "src" in b}
    produits = {n for _s, n in bandes_mural5.A_DERIVER}
    assert demandes == produits, f"manquants {demandes - produits}, inutiles {produits - demandes}"


def test_chaque_source_vient_du_dossier_de_son_coloris():
    for src, nom in bandes_mural5.A_DERIVER:
        coloris = "clair" if "-clair-" in nom else "noir"
        assert f"mural5-{coloris}/" in src, f"{nom} derive de {src}, un autre coloris"


def test_chaque_derive_tient_sous_250_ko():
    """Le seuil est celui de televerser_images, qui refuse au-dela."""
    manquantes = [s for s, _n in bandes_mural5.A_DERIVER
                  if not (bandes_mural5.ASSETS / s).exists()]
    if manquantes:
        raise AssertionError(f"sources absentes, generer les slides d'abord : {manquantes}")
    with tempfile.TemporaryDirectory() as d:
        for src, nom in bandes_mural5.A_DERIVER:
            out = bandes_mural5.deriver(src, Path(d) / f"{nom}.webp")
            assert out.stat().st_size <= 250 * 1024, f"{nom} : {out.stat().st_size} octets"


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
