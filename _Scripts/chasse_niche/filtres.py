"""Filtres de la chasse : graphie des domaines, extensions étrangères, grandes enseignes, noms d'annonceurs."""

from __future__ import annotations

import re
from pathlib import Path

ETRANGERES = set("de nl be it es pl pt gr hu ro lt lv ee cz sk at ch uk ie dk se no fi us ca au nz ru ua tr hr si bg rs".split())

_MOTIFS = [l.strip() for l in Path(__file__).with_name("grandes_enseignes.txt").read_text(encoding="utf-8").splitlines()
           if l.strip() and not l.startswith("#")]
_ENSEIGNE = re.compile("|".join(_MOTIFS), re.I)

# Formes juridiques retirées d'un nom d'annonceur, après passage en minuscules et ponctuation -> espaces.
_FORMES_LONGUES = [["entreprise", "individuelle"], ["micro", "entreprise"], ["sp", "z", "o", "o"], ["s", "à", "r", "l"],
                   ["s", "a", "r", "l"], ["s", "r", "l"], ["b", "v"], ["s", "l"]]
_FORMES = set("sas sasu sarl eurl sa snc ltd limited llc inc gmbh kg co bv srl sl ei".split())


def normalise_domaine(d: str) -> str:
    d = re.sub(r"^[a-z]+://", "", d.strip().lower())
    d = re.split(r"[/?#]", d, maxsplit=1)[0].rstrip(".")
    return d[4:] if d.startswith("www.") else d


def est_etranger(domaine: str) -> bool:
    return normalise_domaine(domaine).rsplit(".", 1)[-1] in ETRANGERES


def est_grande_enseigne(texte: str) -> bool:
    return bool(_ENSEIGNE.search(texte or ""))


def nom_nettoye(nom: str) -> str:
    mots = re.sub(r"[^\w]+", " ", (nom or "").lower()).split()
    for forme in _FORMES_LONGUES:
        n = len(forme)
        i = 0
        while i <= len(mots) - n:
            if mots[i:i + n] == forme:
                del mots[i:i + n]
            else:
                i += 1
    return " ".join(m for m in mots if m not in _FORMES)
