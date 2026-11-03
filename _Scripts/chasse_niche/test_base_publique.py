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


class Horloge:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


class Tranche:
    """Réponse HTTP 206 factice : read(n) rend la tranche par morceaux de 4 octets, ou lève l'erreur prévue.
    Une tranche « lente » fait avancer l'horloge d'une minute à chaque morceau (une connexion qui goutte)."""

    def __init__(self, donnees, debut, total, erreur=None, horloge=None, lente=False):
        self.donnees, self.erreur, self.horloge, self.lente, self.pos = donnees, erreur, horloge, lente, 0
        self.headers = {"Content-Range": f"bytes {debut}-{debut + len(donnees) - 1}/{total}"}

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self, n=-1):
        if self.erreur:
            raise self.erreur
        if self.lente:
            self.horloge.t += 60
        morceau = self.donnees[self.pos:self.pos + 4]
        self.pos += len(morceau)
        return morceau


def serveur(contenu: bytes, erreurs=None, lents=(), horloge=None):
    """Cloud Storage factice qui répond aux en-têtes Range ; erreurs = {numéro d'appel: exception}, lents = numéros d'appel lents."""
    erreurs, appels = erreurs or {}, []

    def ouvrir(requete, timeout):
        appels.append(requete.get_header("Range"))
        a, b = (int(x) for x in requete.get_header("Range").removeprefix("bytes=").split("-"))
        erreur = erreurs.get(len(appels))
        if isinstance(erreur, ConnectionResetError):
            raise erreur
        return Tranche(contenu[a:b + 1], a, len(contenu), erreur, horloge, len(appels) in lents)
    return ouvrir, appels


FICHIER = LIGNE_OK_JSON + b"\n" + LIGNE_DE_JSON.encode() + b"\n" + LIGNE_OK_JSON + b"\n"


def test_tranches():
    print("lecture par tranches (2026-11-03 : un fichier demandé d'un bloc stagne sous 1 Ko/s, une tranche de 20 Mo arrive en 8 s)")
    ouvrir, appels = serveur(FICHIER)
    lignes = bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=lambda s: None, tranche=40)
    check("les lignes coupées entre deux tranches sont recollées", len(lignes) == 2, lignes)
    check("une requête Range par tranche", len(appels) == -(-len(FICHIER) // 40) and appels[0] == "bytes=0-39", appels)


def test_reprises_reseau():
    print("reprises réseau (02:34 le 2026-11-03 : « The read operation timed out » arrêtait la passe)")
    pauses = []
    ouvrir, appels = serveur(FICHIER, {2: TimeoutError("The read operation timed out")})
    lignes = bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=pauses.append, tranche=40)
    check("tranche coupée en cours : seule cette tranche est relue", len(lignes) == 2 and appels[1] == appels[2], (lignes, appels))
    check("une pause avant la relecture", pauses == [bp.PAUSE_RESEAU], pauses)

    ouvrir, appels = serveur(FICHIER, {1: ConnectionResetError("reset")})
    check("connexion refusée puis rétablie : lu", len(bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=lambda s: None, tranche=40)) == 2)

    ouvrir, appels = serveur(FICHIER, {k: TimeoutError("The read operation timed out") for k in range(2, 20)})
    try:
        bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=lambda s: None, tranche=40)
        leve = None
    except TimeoutError as e:
        leve = e
    check("réseau toujours coupé : l'erreur remonte après ESSAIS_RESEAU essais de la même tranche",
          leve is not None and len(appels) == 1 + bp.ESSAIS_RESEAU, (leve, len(appels)))

    # 03:30 le 2026-11-03 : certaines connexions gouttent à 1 Ko/s sans jamais rester muettes 300 s ; le délai du
    # socket ne se déclenche pas et la passe attend des heures. Une tranche plus longue que DELAI_TRANCHE est relue.
    horloge = Horloge()
    ouvrir, appels = serveur(FICHIER, lents={1}, horloge=horloge)
    lignes = bp.lire_fichier(7, J, ouvrir=ouvrir, attendre=lambda s: None, tranche=40, horloge=horloge)
    check("tranche qui goutte : abandonnée puis relue sur une nouvelle connexion",
          len(lignes) == 2 and appels[0] == appels[1], (lignes, appels))


def main():
    test_lire_lignes()
    test_fichiers()
    test_tranches()
    test_reprises_reseau()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
