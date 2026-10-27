#!/usr/bin/env python3
"""Tests de filtres.py : domaines, extensions étrangères, grandes enseignes, noms d'annonceurs.

Lancer : python3 _Scripts/chasse_niche/test_filtres.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import filtres as f  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_domaines():
    print("domaines")
    check("graphies -> un domaine", f.normalise_domaine("https://WWW.Beaumiroir.FR./x?y") == "beaumiroir.fr", f.normalise_domaine("https://WWW.Beaumiroir.FR./x?y"))
    check("espaces", f.normalise_domaine("  casemira.com ") == "casemira.com")
    check("punycode gardé", f.normalise_domaine("xn--coussins-tha-ugb.fr") == "xn--coussins-tha-ugb.fr")
    check(".nl étranger", f.est_etranger("horloge.nl"))
    check(".fr et .com français", not f.est_etranger("beaumiroir.fr") and not f.est_etranger("casemira.com"))


def test_enseignes():
    print("grandes enseignes")
    check("enseigne par domaine", f.est_grande_enseigne("www.leroymerlin.fr"))
    check("enseigne par nom", f.est_grande_enseigne("Amazon Europe Core S.à r.l."))
    check("petit site", not f.est_grande_enseigne("beaumiroir.fr"))
    check("petit annonceur", not f.est_grande_enseigne("WENCHENG ECOMMERCE EMPIRE LTD"))
    for faux in ["papierpeint-shop.fr", "pierres-naturelles.fr", "bijoux-pierre.fr", "oeil-de-tigre.fr", "butterfly-deco.fr",
                 "pouf-ottoman.fr", "jwebertapissier.com", "debut-deco.fr", "Pierre Martin EI", "Hugo Lefevre EI",
                 "Tatiana Couture SAS", "RINALDI SARL"]:
        check(f"pas une enseigne : {faux}", not f.est_grande_enseigne(faux))
    for vrai in ["leroymerlin.fr", "ikea.com", "but.fr", "amazon.fr", "www.cdiscount.com", "maisonsdumonde.com", "hugoboss.com"]:
        check(f"enseigne : {vrai}", f.est_grande_enseigne(vrai))


def test_noms():
    print("noms d'annonceurs")
    for brut, attendu in [("Timeora – Entreprise individuelle", "timeora"),
                          ("WENCHENG ECOMMERCE EMPIRE LTD", "wencheng ecommerce empire"),
                          ("SAS ARTAPISSERIE", "artapisserie"),
                          ("Personeo Sp. z o.o.", "personeo"),
                          ("effect Bilderrahmen GmbH & Co. KG", "effect bilderrahmen"),
                          ("BENOIT MICRO ENTREPRISE", "benoit")]:
        obtenu = f.nom_nettoye(brut)
        check(f"{brut} -> {attendu}", obtenu == attendu, repr(obtenu))


def main():
    test_domaines()
    test_enseignes()
    test_noms()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
