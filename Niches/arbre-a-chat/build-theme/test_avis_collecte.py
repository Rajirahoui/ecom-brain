#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La pagination du releve d'avis. Se lance seul ou sous pytest.

Le 20/09, le bloc avis passe de trois a six cartes sans la moindre reserve dans
le texte. Deux fiches n'ont pas suivi : le nid ferme n'offrait que deux avis
exploitables sur vingt, le hamac mural un seul sur sept. Vingt, c'est une page.
Le fournisseur en a d'autres. Ces tests tiennent la fusion des pages.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from avis_collecte import fusionner  # noqa: E402


def avis(texte, pays="FR"):
    return {"texte": texte, "pays": pays, "date": "01 janv. 2026",
            "etoiles": 5, "photos": [], "traduit": pays != "FR"}


def test_les_pages_se_suivent_dans_l_ordre():
    """Page 1 d'abord : le fournisseur classe par pertinence, on ne rebat pas."""
    out = fusionner([[avis("un"), avis("deux")], [avis("trois")]])
    assert [a["texte"] for a in out] == ["un", "deux", "trois"]


def test_un_avis_repete_d_une_page_a_l_autre_ne_compte_qu_une_fois():
    """Le fournisseur repete un avis d'une page sur l'autre. Publie tel quel,
    il occuperait deux des six cartes et la selection se verrait."""
    out = fusionner([[avis("meme texte")], [avis("meme texte"), avis("neuf")]])
    assert [a["texte"] for a in out] == ["meme texte", "neuf"]


def test_le_doublon_se_reconnait_malgre_la_casse_et_les_espaces():
    """Meme cle que avis_utiles : espaces reduits, casse ignoree."""
    out = fusionner([[avis("Tres bon produit")], [avis("tres  bon produit ")]])
    assert len(out) == 1


def test_aucune_page_donne_une_liste_vide():
    assert fusionner([]) == []


def test_la_fusion_ne_modifie_pas_les_avis_recus():
    """Un avis est une citation : il traverse la fusion mot pour mot."""
    a = avis("Il est arrive avant la date prevue, tres bien emballe.")
    out = fusionner([[a]])
    assert out[0]["texte"] == "Il est arrive avant la date prevue, tres bien emballe."
    assert out[0] is a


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
