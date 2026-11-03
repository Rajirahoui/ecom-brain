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
ESSAIS_RESEAU = 6
PAUSE_RESEAU = 30
TRANCHE = 16 * 1024 * 1024
BLOC = 256 * 1024
DELAI_TRANCHE = 90  # 16 Mo en 90 s = 180 Ko/s ; une tranche saine arrive en 8 à 15 s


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


def _lire_avant(reponse, horloge) -> bytes:
    # Une connexion qui goutte (1 Ko/s) n'est jamais muette assez longtemps pour le délai du socket : on borne la durée.
    debut, morceaux = horloge(), []
    while morceau := reponse.read(BLOC):
        morceaux.append(morceau)
        if horloge() - debut > DELAI_TRANCHE:
            raise TimeoutError(f"tranche plus lente que {DELAI_TRANCHE} s")
    return b"".join(morceaux)


def _tranche(url: str, debut: int, fin: int, ouvrir, attendre, horloge) -> tuple[bytes, int]:
    """Lit les octets debut..fin ; rend aussi la taille totale du fichier. Une tranche coupée ou trop lente est relue seule,
    sur une nouvelle connexion."""
    for essai in range(1, ESSAIS_RESEAU + 1):
        try:
            requete = urllib.request.Request(url, headers={"Range": f"bytes={debut}-{fin}"})
            with ouvrir(requete, timeout=120) as reponse:
                donnees = _lire_avant(reponse, horloge)
                plage = reponse.headers.get("Content-Range")
            # Sans Content-Range, le serveur a ignoré la plage et envoyé le fichier entier.
            return donnees, int(plage.rsplit("/", 1)[1]) if plage else debut + len(donnees)
        except (OSError, http.client.HTTPException):
            if essai == ESSAIS_RESEAU:
                raise
            attendre(PAUSE_RESEAU)


def _lignes_par_tranches(url: str, ouvrir, attendre, tranche: int, horloge):
    # Le 2026-11-03, un fichier demandé d'un seul bloc stagnait sous 1 Ko/s puis la connexion tombait, alors qu'une
    # tranche de 20 Mo arrivait en 8 s : on lit donc par tranches, en recollant la ligne coupée entre deux tranches.
    debut, total, reste = 0, None, b""
    while total is None or debut < total:
        donnees, total = _tranche(url, debut, debut + tranche - 1, ouvrir, attendre, horloge)
        if not donnees:
            break
        debut += len(donnees)
        *lignes, reste = (reste + donnees).split(b"\n")
        yield from lignes
    if reste:
        yield reste


def lire_fichier(i: int, aujourdhui: date, pays: str = "FR", ouvrir=urllib.request.urlopen, attendre=time.sleep,
                 tranche: int = TRANCHE, horloge=time.monotonic) -> list[dict]:
    return lire_lignes(_lignes_par_tranches(URL.format(i), ouvrir, attendre, tranche, horloge), aujourdhui, pays)[0]


def prochains_fichiers(reg: dict, n: int) -> list[int]:
    # « base_lue » : fichiers lus d'avance pendant un frein, dont les domaines restent à trouver sur Transparency.
    lus = set(reg.get("fichiers_base", [])) | {int(i) for i in reg.get("base_lue", {})}
    return [i for i in range(NB_FICHIERS) if i not in lus][:n]
