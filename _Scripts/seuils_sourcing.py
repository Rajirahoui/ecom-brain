#!/usr/bin/env python3
"""Les seuils calcules d'une campagne de recherche produit.

Le classeur d'une campagne enregistre ce qu'on a mesure. Ce module repond a
l'autre question, celle qui decide : *quel chiffre faut-il aller chercher, et
a partir de quelle valeur la niche meurt ?*

Regles de la grille (c13/c14, rappelees c16) :
  plancher 15 000 recherches FR · butee de difficulte 35 ·
  marge x4 sur prix livre · panier >= 100 EUR ·
  grappe admise si elle pese >= 2x la tete.
"""

import math

PLANCHER = 15000
BUTEE = 35
MULTIPLE = 4
PANIER_MIN = 100
RATIO_GRAPPE = 2
BANDE_JAUNE = 0.9        # a moins de 10 % du plancher : jaune, pas rouge
NON_RELEVE = "A RELEVER"


def _nombre(valeur):
    """Rend un float, ou None si la donnee n'a pas ete relevee."""
    if isinstance(valeur, bool):
        return None
    if isinstance(valeur, (int, float)):
        return float(valeur)
    return None


def prix_achat_max(prix_vente, multiple=MULTIPLE):
    """Prix d'achat livre au-dela duquel la marge x`multiple` ne tient plus."""
    prix = _nombre(prix_vente)
    if prix is None or prix <= 0:
        return None
    return round(prix / multiple, 2)


def articles_min_panier(prix_vente, panier_min=PANIER_MIN):
    """Nombre d'articles a ce prix pour atteindre le panier plancher."""
    prix = _nombre(prix_vente)
    if prix is None or prix <= 0:
        return None
    return math.ceil(panier_min / prix)


def verdict(volume, difficulte, grappe=None,
            plancher=PLANCHER, butee=BUTEE, ratio_grappe=RATIO_GRAPPE):
    """Verdict de grille. Une donnee manquante ne produit jamais un faux vert."""
    vol = _nombre(volume)
    diff = _nombre(difficulte)
    if vol is None or diff is None:
        return NON_RELEVE

    grap = _nombre(grappe)
    # une grappe ne sauve que si elle double la tete ET franchit le plancher :
    # sans la seconde condition, une tete a 1 600 passerait avec 3 300 de grappe.
    sauvee_par_grappe = (
        vol < plancher
        and grap is not None
        and grap >= ratio_grappe * vol
        and grap >= plancher
    )
    volume_ok = vol >= plancher or sauvee_par_grappe
    difficulte_ok = diff < butee

    if not volume_ok and not difficulte_ok:
        return (f"ROUGE — deux colonnes jaunes : volume {vol:,.0f} sous le plancher "
                f"{plancher:,.0f} et difficulte {diff:.0f} a la butee {butee}"
                ).replace(",", " ")
    if not difficulte_ok:
        return f"ROUGE — difficulte {diff:.0f} contre butee {butee}"
    if volume_ok:
        if sauvee_par_grappe:
            return (f"VERTE en grappe — tete {vol:,.0f} sous le plancher mais grappe "
                    f"{grap:,.0f}, soit {grap / vol:.1f}x la tete").replace(",", " ")
        return f"VERTE — volume {vol:,.0f} et difficulte {diff:.0f}".replace(",", " ")
    if vol >= BANDE_JAUNE * plancher:
        return (f"JAUNE — {plancher - vol:,.0f} recherches sous le plancher, "
                f"grappe a mesurer").replace(",", " ")
    return f"ROUGE — volume {vol:,.0f} contre plancher {plancher:,.0f}".replace(",", " ")


# --- application au classeur d'une campagne ------------------------------

PREMIERE_LIGNE = 5          # 2 = en-tetes, 3 = exemple, 4 = titre de section
LIGNE_ENTETES = 2
NON_RELEVE_CASE = "à relever"

COLONNES = [
    "PRIX VENTE MEDIAN CONSTATE CHEZ MLC (EUR)",
    "PRIX ACHAT MAX POUR x4 (EUR)",
    "ARTICLES MIN PANIER 100 EUR",
    "VERDICT CALCULE",
    "PROCHAIN CHIFFRE A RELEVER",
    "LE SEUIL QUI TUE",
]


def premiere_colonne_libre(ws, ligne=LIGNE_ENTETES):
    """Colonne juste apres le dernier en-tete rempli de la ligne d'en-tetes."""
    derniere = 0
    for col in range(1, ws.max_column + 1):
        if ws.cell(ligne, col).value not in (None, ""):
            derniere = col
    return derniere + 1


def applique_seuils(ws, lignes, depart=None):
    """Ecrit le bloc de seuils calcules a droite des colonnes existantes.

    Aucune case n'est laissee vide : une donnee non relevee s'ecrit.
    Rend (premiere_colonne, nombre_de_colonnes).
    """
    debut = depart or premiere_colonne_libre(ws)

    for i, entete in enumerate(COLONNES):
        ws.cell(LIGNE_ENTETES, debut + i, entete)

    for n, ligne in enumerate(lignes):
        r = PREMIERE_LIGNE + n
        prix = ligne.get("prix_vente")
        calculs = [
            prix,
            prix_achat_max(prix),
            articles_min_panier(prix),
            verdict(ligne.get("volume"), ligne.get("difficulte"), ligne.get("grappe")),
            ligne.get("prochain"),
            ligne.get("seuil_tue"),
        ]
        for i, valeur in enumerate(calculs):
            if valeur in (None, "", "-", "—"):
                valeur = NON_RELEVE_CASE
            ws.cell(r, debut + i, valeur)

    return debut, len(COLONNES)


def applique_au_classeur(chemin_json, chemin_xlsx, feuille="🔍 Recherche Produit"):
    """Ajoute le bloc de seuils au classeur d'une campagne, en place."""
    import json

    import openpyxl
    from openpyxl.utils import get_column_letter

    with open(chemin_json, encoding="utf-8") as f:
        donnees = json.load(f)
    lignes = donnees["lignes"]

    wb = openpyxl.load_workbook(chemin_xlsx)
    ws = wb[feuille]
    debut, nb = applique_seuils(ws, lignes)

    for i in range(nb):
        ws.column_dimensions[get_column_letter(debut + i)].width = 34
    wb.save(chemin_xlsx)

    vides = sum(
        1
        for r in range(PREMIERE_LIGNE, PREMIERE_LIGNE + len(lignes))
        for c in range(debut, debut + nb)
        if ws.cell(r, c).value in (None, "")
    )
    return len(lignes), get_column_letter(debut), get_column_letter(debut + nb - 1), vides


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        sys.exit("Usage : python3 _Scripts/seuils_sourcing.py <seuils.json> <classeur.xlsx>")
    n, prem, der, vides = applique_au_classeur(sys.argv[1], sys.argv[2])
    print(f"{sys.argv[2]} : {n} lignes, colonnes {prem}-{der} ajoutees, {vides} case(s) vide(s)")
