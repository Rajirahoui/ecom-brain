#!/usr/bin/env python3
"""Tests de _Scripts/regles_copy.py. Lancer : python3 _Scripts/test_regles_copy.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import maquette_store as m  # noqa: E402
import regles_copy as cj  # noqa: E402


def test_fautes_piege():
    t = "Il reste 3 pièces — le meilleur plaid, noté 4,8/5 ✨, mesurez avant de commander. Cliquez ici*"
    f = cj.fautes(t)
    for n in ("cadratin", "fausse rareté", "avis ou note chiffrée", "emoji", "aveu d'ignorance", "cta système", "superlatif sans source", "asterisque"):
        assert n in f, n


def test_autres_regles():
    assert "demi-cadratin" in cj.fautes("a – b")
    assert "avis clients" in cj.fautes("Nos avis clients")
    assert cj.fautes("Un plaid en laine bouillie, chaud dès qu'on s'enroule dedans.") == []


def test_vert_a_vide():
    assert cj.fautes("Un plaid en laine bouillie, chaud dès qu'on s'enroule dedans.") == []


def test_mot_banni_depuis_charte():
    charte = "# Charte\n\n## Mots Bannis\n\n- Cocooning\n- hygge\n\n## Autre\n- plaid\n"
    mots = cj.mots_bannis_de(charte)
    assert mots == ["Cocooning", "hygge"], mots
    assert cj.fautes("ambiance cocooning", mots) == ["mot banni"]
    assert cj.fautes("ambiance COCOONING", mots) == ["mot banni"]
    assert cj.fautes("ambiance cocoonïng", []) == []
    assert cj.mots_bannis_de("# rien") == []


def test_est_code():
    assert cj.est_code("{{ product.title }}") and cj.est_code("<style>") and not cj.est_code("Prix : 59 €")


def test_nombres_avec_unite():
    assert cj.nombres_avec_unite("130 × 170 cm, 1,2 kg, 59 €, 14 j, 3 coloris") == ["170 cm", "1,2 kg", "59 €", "14 j"]


def test_maquette_store_utilise_regles_copy():
    assert m.fautes("— test") == ["cadratin"]
    assert m.REGLES is cj.REGLES


if __name__ == "__main__":
    echecs = 0
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_") and callable(f):
            try:
                f()
                print(f"  ok   {nom}")
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print(f"  FAIL {nom} {e!r}")
    sys.exit(1 if echecs else 0)
