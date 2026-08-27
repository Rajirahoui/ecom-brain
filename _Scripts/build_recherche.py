#!/usr/bin/env python3
"""Construit le classeur Recherche.xlsx d'une campagne à partir du template ECOM BOSS.

Règle Raji (2026-08-15, rappelée le 2026-08-24) : structure EXACTE du template — 4 onglets,
colonnes A-Q de « Recherche Produit » intactes. On peut AJOUTER des colonnes (R+), jamais
modifier les existantes. Toutes les cases se remplissent : une donnée non relevée s'écrit
« à relever », jamais un tiret ni du vide.

Usage :
    python3 _Scripts/build_recherche.py <rows.json> <sortie.xlsx>

Deux colonnes standard (décision 2026-08-27, veille concurrentielle La Meute) sont ajoutées
d'office si absentes : « MARCHÉ PRINCIPAL % » (un concurrent à 80 % de trafic hors France
n'est pas un concurrent français) et « DATE LANCEMENT SITE » (une boutique de 3 mois qui
chiffre prouve que le canal reste ouvert).

Le JSON : {"titre": "...", "colonnes_ajoutees": ["SD UBERSUGGEST", ...],
           "lignes": [{"A": "...", "B": "...", ..., "Y": "..."}],
           "top5": [{"rang": "#1", "nom": "...", "pourquoi": "...", "ordre": "..."}]}
"""
import json
import sys
from copy import copy
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter

VAULT = Path(__file__).resolve().parent.parent
TEMPLATE = VAULT / "04_CERVEAU_NICHE_ET_SOURCING/Recherches/_Template ECOM BOSS (original de Raji, intact).xlsx"
FEUILLE = "🔍 Recherche Produit"
PREMIERE_LIGNE = 5          # 2 = en-têtes, 3 = exemple, 4 = titre de section
NON_RELEVE = "à relever"
COLONNES_STANDARD = ["MARCHÉ PRINCIPAL %", "DATE LANCEMENT SITE"]
BASE = list("ABCDEFGHIJKLMNOPQ")


def style_depuis(cellule_source, cellule_cible):
    cellule_cible.font = copy(cellule_source.font)
    cellule_cible.fill = copy(cellule_source.fill)
    cellule_cible.border = copy(cellule_source.border)
    cellule_cible.alignment = copy(cellule_source.alignment)
    cellule_cible.number_format = cellule_source.number_format


def build(donnees, sortie):
    wb = openpyxl.load_workbook(TEMPLATE)
    ws = wb[FEUILLE]

    ajoutees = donnees.get("colonnes_ajoutees", [])
    ajoutees += [c for c in COLONNES_STANDARD if c not in ajoutees]
    modele_entete = ws.cell(2, 17)                      # Q2, l'en-tête à imiter
    for i, nom in enumerate(ajoutees):
        col = 18 + i                                    # R, S, T...
        cellule = ws.cell(2, col, nom)
        style_depuis(modele_entete, cellule)
        ws.column_dimensions[get_column_letter(col)].width = 34

    # ligne 4 : titre de section (le template l'utilise pour le mois) — reste fusionnée A4:Q4
    ws.cell(4, 1, donnees["titre"])
    style_depuis(ws.cell(3, 1), ws.cell(4, 1))

    # le template pose un séparateur de mois fusionné tous les 9 rangs : on libère
    # ceux qui tombent dans la plage de données, sinon les cases sont en lecture seule
    derniere = PREMIERE_LIGNE + len(donnees["lignes"]) - 1
    for plage in [str(r) for r in ws.merged_cells.ranges]:
        bornes = openpyxl.utils.range_boundaries(plage)
        if bornes[1] >= PREMIERE_LIGNE and bornes[1] <= derniere:
            ws.unmerge_cells(plage)

    colonnes = BASE + [get_column_letter(18 + i) for i in range(len(ajoutees))]
    modele = {lettre: ws.cell(3, openpyxl.utils.column_index_from_string(lettre)) for lettre in BASE}

    for n, ligne in enumerate(donnees["lignes"]):
        r = PREMIERE_LIGNE + n
        for lettre in colonnes:
            idx = openpyxl.utils.column_index_from_string(lettre)
            if lettre == "F":
                valeur = f'=IFERROR(E{r}-D{r},"")'
            elif lettre == "G":
                valeur = f'=IFERROR((F{r}/E{r}),"")'
            else:
                valeur = ligne.get(lettre)
                if valeur in (None, "", "-", "—"):
                    valeur = NON_RELEVE
            cellule = ws.cell(r, idx, valeur)
            if lettre in modele:
                style_depuis(modele[lettre], cellule)
            ws.row_dimensions[r].height = 30

    # onglet Top 5
    top = wb["⭐ Top 5 à lancer"]
    for i, entree in enumerate(donnees.get("top5", [])[:5]):
        r = 4 + i
        top.cell(r, 2, entree.get("nom", NON_RELEVE))
        top.cell(r, 3, entree.get("marge", NON_RELEVE))
        top.cell(r, 4, entree.get("volume", NON_RELEVE))
        top.cell(r, 5, entree.get("concurrence", NON_RELEVE))
        top.cell(r, 6, entree.get("note", NON_RELEVE))
        top.cell(r, 7, entree.get("pourquoi", NON_RELEVE))
        top.cell(r, 8, entree.get("ordre", NON_RELEVE))

    Path(sortie).parent.mkdir(parents=True, exist_ok=True)
    wb.save(sortie)
    vides = sum(
        1
        for r in range(PREMIERE_LIGNE, PREMIERE_LIGNE + len(donnees["lignes"]))
        for lettre in colonnes
        if ws.cell(r, openpyxl.utils.column_index_from_string(lettre)).value in (None, "")
    )
    return len(donnees["lignes"]), len(colonnes), vides


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        donnees = json.load(f)
    lignes, cols, vides = build(donnees, sys.argv[2])
    print(f"{sys.argv[2]} : {lignes} lignes × {cols} colonnes, {vides} case(s) vide(s)")
