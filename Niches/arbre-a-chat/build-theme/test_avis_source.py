#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parseur des reponses d'avis fournisseur. Se lance seul ou sous pytest."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from avis_source import avis_utiles, statistiques  # noqa: E402

FIXTURE = json.loads((Path(__file__).parent / "tests-fixtures" / "avis-170.json").read_text())


def test_le_nombre_de_notes_n_est_pas_le_nombre_d_avis_ecrits():
    """Le piege : totalNum compte les avis ECRITS, l'etoile porte sur les NOTES."""
    s = statistiques(FIXTURE)
    assert s["notes"] == 361
    assert s["ecrits"] == 360
    assert s["notes"] != s["ecrits"]


def test_la_note_est_celle_du_fournisseur_jamais_recalculee():
    assert statistiques(FIXTURE)["note"] == 4.9


def test_la_ventilation_ne_separe_pas_une_et_deux_etoiles():
    """Le fournisseur ne publie pas le partage : on ne l'invente pas."""
    s = statistiques(FIXTURE)
    v = s["ventilation"]
    assert v["5"] == 342 and v["4"] == 13 and v["3"] == 3 and v["12"] == 3
    assert sum(v.values()) == s["notes"]


def test_un_avis_porte_son_texte_son_pays_et_sa_date():
    a = avis_utiles(FIXTURE)[0]
    assert a["texte"] and a["pays"] and a["date"]
    assert 1 <= a["etoiles"] <= 5


def test_aucun_nom_d_acheteur_ne_sort_du_parseur():
    """Les noms sont anonymises a la source, et on ne les propage pas."""
    for a in avis_utiles(FIXTURE):
        assert "nom" not in a and "buyerName" not in a


def test_un_avis_traduit_est_signale_comme_tel():
    fr = [a for a in avis_utiles(FIXTURE) if a["pays"] == "FR"]
    autres = [a for a in avis_utiles(FIXTURE) if a["pays"] != "FR"]
    assert fr and not fr[0]["traduit"]
    assert autres and autres[0]["traduit"]


def test_les_avis_faibles_sont_ecartes_du_rendu_pas_du_comptage():
    """On ne montre que 4 et 5 etoiles, mais la ventilation garde tout."""
    assert all(a["etoiles"] >= 4 for a in avis_utiles(FIXTURE, mini_etoiles=4))
    assert statistiques(FIXTURE)["ventilation"]["12"] == 3


def test_un_avis_sans_texte_ne_sort_pas():
    """Une note sans mot ecrit compte dans l'etoile, mais n'est pas citable."""
    muet = json.loads(json.dumps(FIXTURE))
    for a in muet["data"]["evaViewList"]:
        a["buyerTranslationFeedback"] = ""
        a["buyerFeedback"] = "   "
    assert avis_utiles(muet) == []
    assert statistiques(muet)["notes"] == 361


def test_un_texte_identique_ne_sort_qu_une_fois():
    """Un meme acheteur poste parfois deux fois, ou la source renvoie le doublon.
    Publie tel quel, l'avis apparait deux fois sur la meme fiche : vu le 18/09
    sur le poteau de rechange vert, ou « Bonjour, bonjour, bonjour... » occupait
    deux des trois cartes."""
    double = json.loads(json.dumps(FIXTURE))
    lst = double["data"]["evaViewList"]
    lst[1] = json.loads(json.dumps(lst[0]))
    textes = [a["texte"] for a in avis_utiles(double)]
    assert len(textes) == len(set(textes))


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
