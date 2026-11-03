#!/usr/bin/env python3
"""Tests de base_publique.py : lecture en flux de la base publique Transparency.

Lancer : python3 _Scripts/chasse_niche/test_base_publique.py
"""

import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import base_publique as bp  # noqa: E402
from test_regle import ligne  # noqa: E402

FAILED = []
J = date(2026, 10, 27)
LIGNE_OK_JSON = json.dumps(ligne()).encode()
LIGNE_DE_JSON = json.dumps(ligne(region="DE"))


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_lire_lignes():
    print("lire_lignes")
    gardees, illisibles = bp.lire_lignes([LIGNE_OK_JSON, b"pas du json", LIGNE_DE_JSON, b"\n", b'{"region_stats": []}'], J)
    check("une ligne gardée", len(gardees) == 1 and gardees[0]["annonceur"] == "AR1", gardees)
    check("deux lignes illisibles comptées (texte, ligne vide)", illisibles == 2, illisibles)


def test_fichiers():
    print("fichiers")
    check("prochains fichiers : saute les lus", bp.prochains_fichiers({"fichiers_base": [0, 1, 3]}, 3) == [2, 4, 5])
    check("fin de la base", bp.prochains_fichiers({"fichiers_base": list(range(4998))}, 5) == [4998, 4999])
    check("prochains fichiers : saute aussi les lus d'avance pendant un frein",
          bp.prochains_fichiers({"fichiers_base": [0], "base_lue": {"1": [], "2": []}}, 2) == [3, 4])
    check("URL du fichier 7", bp.URL.format(7).endswith("creative-stats/data-000000000007.json"))


class Reponse:
    """Réponse HTTP factice : itère ses lignes ; une exception dans la liste est levée au moment de la lire."""

    def __init__(self, lignes):
        self.lignes = lignes

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def __iter__(self):
        for l in self.lignes:
            if isinstance(l, BaseException):
                raise l
            yield l


def ouvreur(reponses):
    appels = []

    def ouvrir(url, timeout):
        appels.append(url)
        r = reponses[min(len(appels), len(reponses)) - 1]
        if isinstance(r, BaseException):
            raise r
        return r
    return ouvrir, appels


def test_reprises_reseau():
    print("reprises réseau (02:34 le 2026-11-03 : « The read operation timed out » arrêtait la passe)")
    pauses = []
    ouvrir, appels = ouvreur([Reponse([LIGNE_OK_JSON, TimeoutError("The read operation timed out")]), Reponse([LIGNE_OK_JSON])])
    lignes = bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=pauses.append)
    check("lecture coupée en cours : le fichier est relu en entier", len(lignes) == 1 and len(appels) == 2, (lignes, appels))
    check("une pause avant la relecture", pauses == [bp.PAUSE_RESEAU], pauses)

    ouvrir, appels = ouvreur([ConnectionResetError("reset"), Reponse([LIGNE_OK_JSON])])
    check("connexion refusée puis rétablie : lu", len(bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=lambda s: None)) == 1)

    ouvrir, appels = ouvreur([TimeoutError("The read operation timed out")])
    try:
        bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=lambda s: None)
        leve = None
    except TimeoutError as e:
        leve = e
    check("réseau toujours coupé : l'erreur remonte après ESSAIS_RESEAU lectures",
          leve is not None and len(appels) == bp.ESSAIS_RESEAU, (leve, len(appels)))


def main():
    test_lire_lignes()
    test_fichiers()
    test_reprises_reseau()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
