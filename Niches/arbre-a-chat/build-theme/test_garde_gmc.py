#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Garde fou garde_gmc.py : vers un theme « GMC minimal », un fichier qui porte
formules ou bump est refuse ; vers tout autre theme, rien ne change.
Se lance seul (python3 test_garde_gmc.py) ou sous pytest."""
import sys

from garde_gmc import est_theme_gmc, fichiers_interdits, MARQUEURS


def test_seul_un_theme_gmc_minimal_est_garde():
    assert est_theme_gmc("GMC minimal 2026-09-14")
    assert not est_theme_gmc("Chantiers fiche 2026-09-12")
    assert not est_theme_gmc(None)
    assert not est_theme_gmc("")


def test_les_trois_marqueurs_bloquent_vers_un_theme_gmc():
    fichiers = [("sections/a.liquid", 'x data-ch-bloc="formules" y'),
                ("sections/b.liquid", 'x class="ch-bump" y'),
                ("sections/c.liquid", "x {%- render 'ch-formules', product: product -%} y"),
                ("sections/d.liquid", "propre")]
    assert fichiers_interdits("GMC minimal 2026-09-14", fichiers) == [
        "sections/a.liquid", "sections/b.liquid", "sections/c.liquid"]


def test_rien_ne_bloque_vers_un_autre_theme():
    fichiers = [("sections/a.liquid", 'data-ch-bloc="formules"')]
    assert fichiers_interdits("Chantiers fiche 2026-09-12", fichiers) == []


def test_trois_marqueurs_exactement():
    assert len(MARQUEURS) == 3


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
