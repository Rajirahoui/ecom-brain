# -*- coding: utf-8 -*-
"""Derives d'images de bande du cactus : poids servi et sources presentes.

Aucun reseau. Lancable sans pytest (`python3 test_bandes_cactus.py`), pytest
n'etant pas installe sur ce poste.
"""
import tempfile
from pathlib import Path

import bandes_cactus


def test_chaque_derive_tient_sous_250_ko():
    """Le theme sert les images de bande depuis Files, plafonnees a 250 Ko."""
    with tempfile.TemporaryDirectory() as tmp:
        for src, nom in bandes_cactus.A_DERIVER:
            out = bandes_cactus.deriver(src, Path(tmp) / f"{nom}.webp")
            assert out.stat().st_size <= 250 * 1024, f"{nom} : {out.stat().st_size} octets"


def test_les_six_sources_existent():
    for src, _nom in bandes_cactus.A_DERIVER:
        assert (bandes_cactus.ASSETS / src).exists(), src


def test_les_deux_coloris_ont_chacun_leurs_quatre_images():
    noms = [n for _s, n in bandes_cactus.A_DERIVER]
    assert len([n for n in noms if "-vert-" in n]) == 4
    assert len([n for n in noms if "-jute-" in n]) == 4
    assert len(set(noms)) == len(noms)


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
