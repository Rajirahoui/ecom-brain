#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose du lien « Gérer les cookies » dans le pied de page, et verdict du controle en ligne.
Se lance seul : python3 test_lien_cookies.py"""
import sys

from lien_cookies import ANCRE, LIEN, poser_lien
from verif_lien_cookies import verdict

COLONNE = (
    '          <a href="/pages/mentions-legales" style="color: inherit;">Mentions légales</a>\n'
    '          <a href="/pages/plan-du-site" style="color: inherit;">Plan du site</a>\n'
    f"          {ANCRE}\n"
    "        </div>\n"
)
# Le pied de page porte la colonne INFORMATIONS deux fois : ordinateur, puis mobile.
PIED = COLONNE + "        <!-- mobile -->\n" + COLONNE


def leve(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return True
    return False


def test_pose_apres_chaque_confidentialite():
    neuf, statut = poser_lien(PIED)
    assert statut == "pose"
    assert neuf.count(LIEN) == 2
    assert neuf.count(f"{ANCRE}\n          {LIEN}\n        </div>") == 2


def test_rien_d_autre_ne_bouge():
    neuf, _ = poser_lien(PIED)
    assert neuf.replace(f"\n          {LIEN}", "") == PIED


def test_deuxieme_passage_ne_double_pas():
    une, _ = poser_lien(PIED)
    deux, statut = poser_lien(une)
    assert statut == "deja"
    assert deux == une


def test_ancre_absente_arrete():
    assert leve(poser_lien, PIED.replace(ANCRE, "<a href='/pages/autre'>Autre</a>"))


def test_une_seule_colonne_arrete():
    assert leve(poser_lien, COLONNE)


def test_trois_colonnes_arrete():
    assert leve(poser_lien, PIED + COLONNE)


def test_pose_a_moitie_arrete():
    une, _ = poser_lien(PIED)
    moitie = une.replace(f"\n          {LIEN}", "", 1)
    assert leve(poser_lien, moitie)


def test_le_lien_ouvre_les_preferences_et_retombe_sur_la_politique():
    assert ">Gérer les cookies</a>" in LIEN
    assert "window.privacyBanner.showPreferences()" in LIEN
    assert 'href="/pages/confidentialite#cookies"' in LIEN
    assert 'style="color: inherit;"' in LIEN
    assert "—" not in LIEN


ETAT_OK = {"theme_servi": "200899985791", "theme_attendu": "200899985791",
           "lien_present": True, "dialogue_avant": False, "clic": True, "dialogue_visible": True}


def test_verdict_fenetre_deja_ouverte_avant_le_clic():
    e = dict(ETAT_OK, dialogue_avant=True)
    assert any("avant le clic" in x for x in verdict(e))


def test_verdict_conforme():
    assert verdict(ETAT_OK) == []


def test_verdict_mauvais_theme():
    e = dict(ETAT_OK, theme_servi="200453063039")
    assert any("theme" in x for x in verdict(e))


def test_verdict_lien_absent():
    e = dict(ETAT_OK, lien_present=False, clic=False, dialogue_visible=False)
    assert any("lien" in x for x in verdict(e))


def test_verdict_clic_recouvert():
    e = dict(ETAT_OK, clic=False, dialogue_visible=False)
    assert any("clic" in x for x in verdict(e))


def test_verdict_dialogue_ferme():
    e = dict(ETAT_OK, dialogue_visible=False)
    assert any("preferences" in x for x in verdict(e))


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
