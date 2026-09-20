#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La selection d'avis affiches. Se lance seul ou sous pytest.

Elle est figee dans un fichier plutot que recalculee : le choix des six avis
d'une fiche s'est fait phrase par phrase, en jugeant le SENS de chaque reserve,
ce qu'aucun tri ne sait faire. Ce qui doit tenir ici, c'est que rien ne derive
entre ce fichier et le releve dont il cite les avis.
"""
import json
import sys
from pathlib import Path

RACINE = Path(__file__).parent
SELECTION = json.loads((RACINE / "avis" / "selection-2026-09-20.json").read_text())
RELEVE = json.loads((RACINE / "avis" / "releve-2026-09-20.json").read_text())


def test_chaque_texte_est_identique_au_releve_caractere_pour_caractere():
    """Le seul controle qui compte : une citation amputee est une fausse citation.

    Le 20/09, une recopie d'agent avait remplace une espace insecable par une
    espace normale dans un avis du 184. Invisible a l'oeil, attrape ici.
    """
    for handle, cartes in SELECTION.items():
        pool = RELEVE["produits"][handle]["avis"]
        for c in cartes:
            assert c["texte"] == pool[c["index"]]["texte"], f"{handle}[{c['index']}]"


def test_aucune_fiche_ne_depasse_six_cartes():
    for handle, cartes in SELECTION.items():
        assert 1 <= len(cartes) <= 6, f"{handle} : {len(cartes)} cartes"


def test_aucun_avis_ne_revient_deux_fois_sur_une_fiche():
    for handle, cartes in SELECTION.items():
        index = [c["index"] for c in cartes]
        assert len(index) == len(set(index)), handle


def test_toutes_les_fiches_du_releve_sont_couvertes():
    assert set(SELECTION) == set(RELEVE["produits"])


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
