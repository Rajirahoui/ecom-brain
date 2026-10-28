"""Note de passe : la liste rendue à Raji, au format qu'il a validé le 2026-10-27."""

from __future__ import annotations

from datetime import date

from regle import AFFICHAGES_MIN, JOURS_MIN

PLANCHER = "2023-03-01"  # date la plus ancienne que Transparency affiche pour la France


def _nombre(n: int) -> str:
    return f"{n:,}".replace(",", " ")


def _depuis(debut: str | None) -> str:
    if not debut:
        return "?"
    if debut == PLANCHER:
        return "au moins 03-2023"
    a, m, j = debut.split("-")
    return f"{j}-{m}-{a}"


def _affichages(aff_min: int | None, aff_max: int | None) -> str:
    if aff_min is not None and aff_max is not None:
        return f"{_nombre(aff_min)} à {_nombre(aff_max)}"
    if aff_max is not None:
        return f"jusqu'à {_nombre(aff_max)}"
    if aff_min is not None:
        return f"plus de {_nombre(aff_min)}"
    return "?"


def nom_fichier(passe: int, aujourdhui: date) -> str:
    return f"{aujourdhui.isoformat()} — Chasse sites de niche FR (passe {passe}).md"


def rendre_note(sites: list[dict], passe: int, aujourdhui: date) -> str:
    jour = aujourdhui.strftime("%d-%m-%Y")
    lignes = [
        "---", "type: recherche", f"date: {aujourdhui.isoformat()}", "tags: [chasse-niche, google-shopping, transparency]", "---", "",
        f"# Chasse aux sites de niche FR, passe {passe} ({jour})", "",
        "Hub : [[00_Cerveau NICHE]].", "",
        f"Règle de Raji : une même annonce produit Shopping tourne en France depuis au moins {JOURS_MIN} jours, tourne encore cette semaine "
        f"et a au moins {_nombre(AFFICHAGES_MIN)} affichages en France. Chaque lien ouvre l'annonce qui le prouve sur le Centre de transparence publicitaire.", "",
        f"{len(sites)} sites.", "",
        "| Site | Niche | Vendeur | Pub Shopping en France depuis | Affichages en France | Lien de l'annonce | Déjà vu |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in sorted(sites, key=lambda s: (s["niche"], s["domaine"])):
        lignes.append(f"| [{s['domaine']}](https://{s['domaine']}) | {s['niche']} | {s['vendeur']} | {_depuis(s['debut'])} | "
                      f"{_affichages(s['aff_min'], s['aff_max'])} | [annonce]({s['lien']}) | {'oui' if s['deja_vu'] else 'non'} |")
    return "\n".join(lignes) + "\n"
