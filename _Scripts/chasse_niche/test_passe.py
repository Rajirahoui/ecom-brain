#!/usr/bin/env python3
"""Tests de passe.py : enchaînement d'une passe, reprise après frein, décisions de Claude -> note.

Lancer : python3 _Scripts/chasse_niche/test_passe.py
Le client Transparency et les lectures réseau sont remplacés par des faux : aucun appel réel.
"""

import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import passe as ps  # noqa: E402
import registre as rg  # noqa: E402

FAILED = []
J = date(2026, 10, 27)
ANNONCE_OK = {"lien": "L", "debut": "2026-07-23", "fin": "2026-10-27", "affMin": 200000, "affMax": "225000", "annonceur": "AR1", "nom": "W"}
LIGNE_BASE_AR9 = {"annonceur": "AR9", "nom": "SYBILLE ACCESSOIRES", "localisation": "FR", "lien": "L9",
                  "debut": "2025-01-01", "fin": "2026-10-26", "aff_min": 2000, "aff_max": 3000}


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def vide():
    return rg.charger(Path(tempfile.mkdtemp()) / "registre.json")


class FauxClient:
    def __init__(self, freine_au=None, illisible_au=None):
        self.appels, self.freine_au, self.illisible_au = [], freine_au, illisible_au

    def __call__(self, sous_commande, elements):
        self.appels.append(sous_commande)
        if sous_commande == self.freine_au:
            raise ps.Frein([])
        if sous_commande == self.illisible_au:
            raise ps.Illisible([])
        if sous_commande == "suggestions":
            if elements == ["sybille accessoires"]:
                return [{"mot": elements[0], "domaines": ["petitemendigote.fr", "horloge.nl"], "annonceurs": []}]
            return [{"mot": m, "domaines": ["beaumiroir.fr", "horloge.nl", "leroymerlin.fr"], "annonceurs": []} for m in elements]
        if sous_commande == "controle":
            return [{"domaine": d, "actives7j": 3, "annonces": [ANNONCE_OK]} for d in elements]
        if sous_commande == "annonceur":
            return [{"annonceur": elements[0], "domaine": d, "correspond": d == "petitemendigote.fr"} for d in elements[1:]]
        raise AssertionError(sous_commande)


def faux_catalogue(domaine):
    return {"shopify": True, "nb": 10, "types": [["Miroir", 10]], "titres": ["Miroir"]}


def sans_pause(secondes):
    return None


def test_mots_a_chercher():
    print("mots_a_chercher")
    reg = {"mots": {"pouf": "2026-10-27"}, "niches_exclues": ["hamacs"]}
    obtenu = ps.mots_a_chercher(reg, ["miroir", "pouf", "hamac"])
    check("mot + pluriel, sans les déjà cherchés ni la niche exclue", obtenu == ["miroir", "miroirs", "poufs"], obtenu)


def test_dedoublonne():
    print("dedoublonne")
    c = ps.dedoublonne([{"domaine": "WWW.a.fr", "preuve": {"debut": "2026-05-01"}}, {"domaine": "a.fr", "preuve": {"debut": "2025-01-01"}}])
    check("un seul a.fr, preuve la plus ancienne", len(c) == 1 and c[0]["domaine"] == "a.fr" and c[0]["preuve"]["debut"] == "2025-01-01", c)


def test_source_mots():
    print("collecte, source mots")
    reg = vide()
    sites = ps.collecte(reg, ["miroir"], 0, J, FauxClient(), lire_fichier=None, lire_boutique=faux_catalogue, dormir=sans_pause)
    check("étranger et enseigne écartés", [s["domaine"] for s in sites] == ["beaumiroir.fr"], sites)
    check("preuve en entiers", sites and sites[0]["preuve"]["aff_max"] == 225000, sites)
    check("catalogue joint", sites and sites[0]["catalogue"]["nb"] == 10)
    check("mots notés cherchés", "miroir" in reg["mots"] and "miroirs" in reg["mots"])
    check("domaine vérifié noté", reg["domaines"]["beaumiroir.fr"]["valide"] is True)
    encore = ps.collecte(reg, ["miroir"], 0, J, FauxClient(), None, faux_catalogue, sans_pause)
    check("relance : le site non rendu revient, sans nouvel appel", [s["domaine"] for s in encore] == ["beaumiroir.fr"])


def test_frein_et_reprise():
    print("frein puis reprise")
    reg = vide()
    try:
        ps.collecte(reg, ["pendule", "pouf"], 0, J, FauxClient(freine_au="controle"), None, faux_catalogue, sans_pause)
        check("frein -> exception", False)
    except ps.Frein:
        check("frein -> exception", True)
    check("mots faits avant le frein gardés", "pendule" in reg["mots"] and "poufs" in reg["mots"])
    check("domaines en attente gardés", reg.get("a_controler") == ["beaumiroir.fr"], reg.get("a_controler"))
    check("relance : ne recherche pas « pendule »", ps.mots_a_chercher(reg, ["pendule", "pouf"]) == [])
    client = FauxClient()
    sites = ps.collecte(reg, ["pendule", "pouf"], 0, J, client, None, faux_catalogue, sans_pause)
    check("relance : contrôle les domaines en attente", [s["domaine"] for s in sites] == ["beaumiroir.fr"] and client.appels == ["controle"], client.appels)
    check("relance : file vidée", reg["a_controler"] == [])


def test_source_base():
    print("collecte, source base publique")
    reg = vide()
    sites = ps.collecte(reg, [], 1, J, FauxClient(), lambda i, j: [LIGNE_BASE_AR9], faux_catalogue, sans_pause)
    check("domaine trouvé et validé", [s["domaine"] for s in sites] == ["petitemendigote.fr"] and sites[0]["preuve"]["annonceur"] == "AR9", sites)
    check("fichier noté lu", reg["fichiers_base"] == [0])
    check("annonceur noté avec son domaine", reg["annonceurs"]["AR9"]["domaine"] == "petitemendigote.fr")


def test_illisible():
    print("réponse illisible")
    reg = vide()
    try:
        ps.collecte(reg, ["miroir"], 0, J, FauxClient(illisible_au="controle"), None, faux_catalogue, sans_pause)
        check("illisible -> exception", False)
    except ps.Illisible:
        check("illisible -> exception", True)
    check("illisible : rien marqué non validé", reg["domaines"] == {})


def test_sites_pour_note():
    print("sites_pour_note")
    reg = vide()
    preuve = {"lien": "L", "debut": "2026-07-23", "fin": "2026-10-27", "aff_min": 1, "aff_max": 2, "annonceur": "AR1"}
    for d in ("beaumiroir.fr", "casemira.com", "x.fr"):
        rg.noter_verification(reg, d, True, preuve, J)
    rg.noter_rendu(reg, ["beaumiroir.fr"], 0, J)
    decisions = [{"domaine": "beaumiroir.fr", "garde": True, "niche": "miroirs", "vendeur": "W"},
                 {"domaine": "casemira.com", "garde": True, "niche": "tapis", "vendeur": "RaphCorp"},
                 {"domaine": "x.fr", "garde": False, "niche": "x", "vendeur": "X", "raison": "marque"}]
    sites = ps.sites_pour_note(reg, decisions)
    check("seuls les gardés", sorted(s["domaine"] for s in sites) == ["beaumiroir.fr", "casemira.com"])
    vu = {s["domaine"]: s["deja_vu"] for s in sites}
    check("déjà vu = déjà rendu avant la passe", vu == {"beaumiroir.fr": True, "casemira.com": False}, vu)
    check("preuve recopiée", sites[0]["lien"] == "L" and sites[0]["aff_max"] == 2)
    rg.noter_verification(reg, "casemira.com", False, None, J)
    check("gardé mais plus validé -> pas rendu", [s["domaine"] for s in ps.sites_pour_note(reg, decisions)] == ["beaumiroir.fr"])


def main():
    test_mots_a_chercher()
    test_dedoublonne()
    test_source_mots()
    test_frein_et_reprise()
    test_source_base()
    test_illisible()
    test_sites_pour_note()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
