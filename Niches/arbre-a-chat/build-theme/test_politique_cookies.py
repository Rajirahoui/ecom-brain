#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rubrique cookies inseree dans les deux documents de confidentialite.
Se lance seul : python3 test_politique_cookies.py"""
import sys

from politique_cookies import ANCRE, DATE_APRES, DATE_AVANT, SECTION, corriger_contact, inserer

COLLE = "nous envoyer un e-mail à l’adressecontact@chateliers.com ou nous contacter"
JUSTE = "nous envoyer un e-mail à l’adresse contact@chateliers.com ou nous contacter"


def test_contact_colle_repare():
    neuf, n = corriger_contact(f"<p>{COLLE}</p>")
    assert n == 1
    assert neuf == f"<p>{JUSTE}</p>"


def test_contact_juste_intact():
    neuf, n = corriger_contact(f"<p>{JUSTE}</p>")
    assert n == 0
    assert neuf == f"<p>{JUSTE}</p>"


def test_point_manquant_apres_france_repare():
    colle = "178 Chemin des Postes, 59120 Loos, France Aux fins de la législation applicable"
    neuf, n = corriger_contact(f"<p>{colle}</p>")
    assert n == 1
    assert "France. Aux fins de la législation" in neuf
    deux, n2 = corriger_contact(neuf)
    assert n2 == 0 and deux == neuf

DOC = (
    "<div>\n"
    f"  <p>{DATE_AVANT}</p>\n"
    "  <p>Chateliers exploite cette boutique.</p>\n"
    "  <h2>Sécurité et conservation de vos informations</h2>\n"
    "  <p>Conservation.</p>\n"
    f"  {ANCRE}\n"
    "  <p>En fonction de votre lieu de résidence.</p>\n"
    "</div>"
)


def leve(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return True
    return False


def test_rubrique_juste_avant_vos_droits():
    neuf, statut = inserer(DOC)
    assert statut == "pose"
    assert neuf.count(SECTION) == 1
    assert neuf.index(SECTION) < neuf.index(ANCRE)
    assert SECTION + ANCRE in neuf


def test_date_mise_a_jour():
    neuf, _ = inserer(DOC)
    assert DATE_AVANT not in neuf
    assert neuf.count(DATE_APRES) == 1


def test_rien_d_autre_ne_bouge():
    neuf, _ = inserer(DOC)
    assert neuf.replace(SECTION, "").replace(DATE_APRES, DATE_AVANT) == DOC


def test_deuxieme_passage_ne_double_pas():
    une, _ = inserer(DOC)
    deux, statut = inserer(une)
    assert statut == "deja"
    assert deux == une


def test_rubrique_differente_deja_la_arrete():
    autre = DOC.replace(ANCRE, '<h2 id="cookies">Ancienne rubrique</h2>\n  ' + ANCRE)
    assert leve(inserer, autre)


def test_ancre_absente_arrete():
    assert leve(inserer, DOC.replace(ANCRE, "<h2>Autre titre</h2>"))


def test_date_deja_a_jour_acceptee():
    neuf, statut = inserer(DOC.replace(DATE_AVANT, DATE_APRES))
    assert statut == "pose"
    assert neuf.count(DATE_APRES) == 1 and neuf.count(SECTION) == 1


def test_date_absente_arrete():
    assert leve(inserer, DOC.replace(DATE_AVANT, "Mise à jour récente"))


def test_contenu_exact_et_sans_tiret_cadratin():
    for attendu in ['id="cookies"', "Gérer les cookies", "Google Analytics", "Google Ads",
                    "Google Merchant Center", "Microsoft Clarity", "SHA-256", "14 mois",
                    "13 mois au plus", "90 jours", "Data Privacy Framework", "contact@chateliers.com",
                    "Refuser est aussi simple qu'accepter"]:
        assert attendu in SECTION, attendu
    assert "—" not in SECTION and "–" not in SECTION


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
