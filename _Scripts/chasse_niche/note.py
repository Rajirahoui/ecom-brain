"""Note de passe : la liste rendue à Raji, au format qu'il a validé le 2026-10-27."""

from __future__ import annotations

import html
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


def nom_fichier(passe: int | str, aujourdhui: date) -> str:
    return f"{aujourdhui.isoformat()} — Chasse sites de niche FR (passe {passe}).md"


def nom_page(passe: int | str, aujourdhui: date) -> str:
    return f"{aujourdhui.isoformat()} — Chasse sites de niche FR (passe {passe}) — liens à vérifier.html"


def _ordre(sites: list[dict]) -> list[dict]:
    return sorted(sites, key=lambda s: (s["niche"], s["domaine"]))


def rendre_page(sites: list[dict], passe: int | str, aujourdhui: date) -> str:
    """Page à ouvrir dans le navigateur : le site et l'annonce qui le prouve, un clic chacun (Raji, 2026-10-28)."""
    e = html.escape
    lien = lambda url, texte: f'<a href="{e(url)}" target="_blank" rel="noopener">{e(texte)}</a>'
    lignes = "\n".join(f"<tr><td>{i}</td><td>{e(s['niche'])}</td><td>{lien('https://' + s['domaine'], s['domaine'])}</td>"
                       f"<td>{lien(s['lien'], 'voir la pub')}</td></tr>" for i, s in enumerate(_ordre(sites), 1))
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Passe {passe} : liens à vérifier</title>
<style>
body {{ font: 15px/1.4 -apple-system, sans-serif; margin: 24px; }}
table {{ border-collapse: collapse; }}
th, td {{ padding: 6px 12px; border-bottom: 1px solid #ddd; text-align: left; }}
th {{ position: sticky; top: 0; background: #fff; }}
td:first-child {{ color: #888; }}
a:visited {{ color: #7a3e9d; }}
</style></head><body>
<h1>Passe {passe} : {len(sites)} sites, liens à vérifier</h1>
<p>Note du {aujourdhui.strftime("%d-%m-%Y")}. Chaque lien s'ouvre dans un nouvel onglet. « voir la pub » ouvre l'annonce qui prouve le site, chiffres pour la France. Un lien déjà ouvert change de couleur.</p>
<table><thead><tr><th>#</th><th>Niche</th><th>Site</th><th>Pub Transparency</th></tr></thead><tbody>
{lignes}
</tbody></table></body></html>
"""


def rendre_note(sites: list[dict], passe: int | str, aujourdhui: date) -> str:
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
    for s in _ordre(sites):
        lignes.append(f"| [{s['domaine']}](https://{s['domaine']}) | {s['niche']} | {s['vendeur']} | {_depuis(s['debut'])} | "
                      f"{_affichages(s['aff_min'], s['aff_max'])} | [annonce]({s['lien']}) | {'oui' if s['deja_vu'] else 'non'} |")
    return "\n".join(lignes) + "\n"
