"""Base publique du Centre de transparence publicitaire (Espace économique européen, mise à jour chaque jour).

5 000 fichiers JSON d'environ 171 Mo, une annonce par ligne. On les lit en flux, sans rien écrire sur le disque,
et on ne garde que les annonces qui passent la règle de Raji pour un pays.
"""

from __future__ import annotations

import http.client
import json
import time
import urllib.request
from datetime import date
from typing import Iterable

from regle import ligne_base

URL = "https://storage.googleapis.com/ads-transparency-center/api-data/creative-stats/data-{:012d}.json"
NB_FICHIERS = 5000
ESSAIS_RESEAU = 4
PAUSE_RESEAU = 60


def lire_lignes(lignes: Iterable, aujourdhui: date, pays: str = "FR") -> tuple[list[dict], int]:
    gardees, illisibles = [], 0
    for brut in lignes:
        try:
            ligne = json.loads(brut)
            preuve = ligne_base(ligne, aujourdhui, pays) if isinstance(ligne, dict) else None
        except (ValueError, TypeError, KeyError):
            illisibles += 1
            continue
        if not isinstance(ligne, dict):
            illisibles += 1
        elif preuve:
            gardees.append(preuve)
    return gardees, illisibles


def lire_fichier(i: int, aujourdhui: date, pays: str = "FR", ouvrir=urllib.request.urlopen, attendre=time.sleep) -> list[dict]:
    # Un réseau lent coupe parfois la lecture en cours (« The read operation timed out ») : on relit le fichier entier.
    for essai in range(1, ESSAIS_RESEAU + 1):
        try:
            with ouvrir(URL.format(i), timeout=300) as reponse:
                return lire_lignes(reponse, aujourdhui, pays)[0]
        except (OSError, http.client.HTTPException):
            if essai == ESSAIS_RESEAU:
                raise
            attendre(PAUSE_RESEAU)


def prochains_fichiers(reg: dict, n: int) -> list[int]:
    # « base_lue » : fichiers lus d'avance pendant un frein, dont les domaines restent à trouver sur Transparency.
    lus = set(reg.get("fichiers_base", [])) | {int(i) for i in reg.get("base_lue", {})}
    return [i for i in range(NB_FICHIERS) if i not in lus][:n]
