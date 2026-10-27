"""Registre de la chasse : domaines vérifiés et rendus, annonceurs vus, mots cherchés, fichiers de la base lus, réponses de Raji."""

from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path

from filtres import normalise_domaine
from regle import annonce_valide

CHEMIN = Path(__file__).resolve().parents[2] / "04_CERVEAU_NICHE_ET_SOURCING" / "Recherches" / "_registre-chasse-niche.json"


def _vide() -> dict:
    return {"domaines": {}, "annonceurs": {}, "mots": {}, "fichiers_base": [], "niches_exclues": [], "derniere_passe": 0}


def charger(chemin: Path = CHEMIN) -> dict:
    chemin = Path(chemin)
    return json.loads(chemin.read_text(encoding="utf-8")) if chemin.exists() else _vide()


def sauver(reg: dict, chemin: Path = CHEMIN) -> None:
    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    temporaire = chemin.with_suffix(".tmp")
    temporaire.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(temporaire, chemin)


def a_verifier(reg: dict, domaine: str, aujourdhui: date, jours: int = 30) -> bool:
    entree = reg["domaines"].get(normalise_domaine(domaine))
    return entree is None or (aujourdhui - date.fromisoformat(entree["verifie"])).days >= jours


def noter_verification(reg: dict, domaine: str, valide: bool, preuve: dict | None, aujourdhui: date) -> None:
    d = normalise_domaine(domaine)
    ancienne = reg["domaines"].get(d, {})
    reg["domaines"][d] = {"verifie": aujourdhui.isoformat(), "valide": valide, "preuve": preuve,
                          "rendu": ancienne.get("rendu"), "passe": ancienne.get("passe"), "reponse": ancienne.get("reponse")}
    if "decision" in ancienne:
        reg["domaines"][d]["decision"] = ancienne["decision"]


def deja_rendu(reg: dict, domaine: str) -> bool:
    return bool(reg["domaines"].get(normalise_domaine(domaine), {}).get("rendu"))


def noter_rendu(reg: dict, domaines: list[str], passe: int, aujourdhui: date) -> None:
    for domaine in domaines:
        entree = reg["domaines"].setdefault(normalise_domaine(domaine), {"verifie": aujourdhui.isoformat(), "valide": True,
                                                                         "preuve": None, "rendu": None, "passe": None, "reponse": None})
        entree["rendu"], entree["passe"] = aujourdhui.isoformat(), passe


def noter_reponse(reg: dict, domaine: str, texte: str) -> None:
    reg["domaines"][normalise_domaine(domaine)]["reponse"] = texte


def exclure_niche(reg: dict, mot: str) -> None:
    if not niche_exclue(reg, mot):
        reg["niches_exclues"].append(mot.lower())


def niche_exclue(reg: dict, mot: str) -> bool:
    return mot.lower() in reg["niches_exclues"]


def _entier(valeur) -> int | None:
    return None if valeur in (None, "") else int(valeur)


def importer_essai(reg: dict, controles: dict, deja_vus: list[str], aujourdhui: date) -> int:
    """Données de l'essai du 2026-10-27 (format fr.json) -> registre, en réappliquant la règle de Raji."""
    valides = 0
    for domaine, controle in controles.items():
        preuve = None
        for a in controle.get("annonces") or []:
            aff_min, aff_max = _entier(a.get("affMin")), _entier(a.get("affMax"))
            if annonce_valide(a.get("debutFR"), a.get("finFR"), aff_min, aff_max, aujourdhui):
                preuve = {"lien": a.get("lien"), "debut": a["debutFR"], "fin": a["finFR"], "aff_min": aff_min, "aff_max": aff_max,
                          "annonceur": a.get("annonceur")}
                break
        noter_verification(reg, domaine, preuve is not None, preuve, aujourdhui)
        valides += preuve is not None
    noter_rendu(reg, deja_vus, 0, aujourdhui)
    return valides
