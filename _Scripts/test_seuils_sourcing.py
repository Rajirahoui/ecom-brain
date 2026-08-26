#!/usr/bin/env python3
"""Tests de _Scripts/seuils_sourcing.py — les seuils calcules d'une campagne.

Lancer : python3 _Scripts/test_seuils_sourcing.py
Zero dependance externe : ce vault ne porte pas de venv de test.

Ce que le module doit savoir faire, et rien de plus :
  - retourner le prix d'achat livre MAXIMUM qui tient encore la marge x4 ;
  - retourner le nombre d'articles minimum pour atteindre le panier plancher ;
  - rendre un verdict de grille a partir du volume, de la difficulte et,
    quand elle est mesuree, de la grappe.

Regles de la grille (c13/c14, rappelees c16) : plancher 15 000 recherches FR,
butee de difficulte 35, marge x4 sur prix livre, panier >= 100 EUR,
grappe admise si elle pese >= 2x la tete.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import seuils_sourcing as ss  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_prix_achat_max():
    print("prix_achat_max")
    check("x4 par defaut", ss.prix_achat_max(240) == 60.0, ss.prix_achat_max(240))
    check("multiple explicite", ss.prix_achat_max(240, multiple=3) == 80.0)
    check("arrondi au centime", ss.prix_achat_max(100) == 25.0)
    check("prix non releve -> None", ss.prix_achat_max("a relever") is None)
    check("prix nul -> None", ss.prix_achat_max(0) is None)


def test_articles_min_panier():
    print("articles_min_panier")
    check("40 EUR -> 3 articles", ss.articles_min_panier(40) == 3)
    check("120 EUR -> 1 article", ss.articles_min_panier(120) == 1)
    check("pile 100 EUR -> 1 article", ss.articles_min_panier(100) == 1)
    check("plancher explicite", ss.articles_min_panier(40, panier_min=200) == 5)
    check("prix non releve -> None", ss.articles_min_panier("a relever") is None)


def test_verdict_volume_et_difficulte():
    print("verdict — volume et difficulte")
    check("veilleuse 27100/17 -> verte", ss.verdict(27100, 17).startswith("VERTE"),
          ss.verdict(27100, 17))
    check("reducteur 8100/16 -> rouge volume",
          ss.verdict(8100, 16).startswith("ROUGE") and "volume" in ss.verdict(8100, 16),
          ss.verdict(8100, 16))
    check("coussin allaitement 33100/53 -> rouge difficulte",
          ss.verdict(33100, 53).startswith("ROUGE") and "difficulte" in ss.verdict(33100, 53),
          ss.verdict(33100, 53))
    check("jouet bois 4400/35 -> deux colonnes jaunes",
          "deux colonnes" in ss.verdict(4400, 35), ss.verdict(4400, 35))
    check("protege-matelas 14800/22 -> jaune, proche du plancher",
          ss.verdict(14800, 22).startswith("JAUNE"), ss.verdict(14800, 22))


def test_verdict_en_grappe():
    print("verdict — grappe")
    check("ciel de lit 12100 avec grappe 29220 -> verte en grappe",
          ss.verdict(12100, 18, grappe=29220).startswith("VERTE"),
          ss.verdict(12100, 18, grappe=29220))
    check("lit montessori 5400 avec grappe 9900 -> rouge, grappe sous 2x",
          ss.verdict(5400, 13, grappe=9900).startswith("ROUGE"),
          ss.verdict(5400, 13, grappe=9900))
    check("une grappe qui reste sous le plancher ne sauve rien, meme a 2x la tete",
          ss.verdict(1600, 12, grappe=3300).startswith("ROUGE"),
          ss.verdict(1600, 12, grappe=3300))
    check("la grappe doit franchir le plancher, pas seulement doubler la tete",
          ss.verdict(12100, 18, grappe=29220).startswith("VERTE"),
          ss.verdict(12100, 18, grappe=29220))
    check("la grappe ne rattrape pas une difficulte au-dessus de la butee",
          ss.verdict(12100, 53, grappe=40000).startswith("ROUGE"),
          ss.verdict(12100, 53, grappe=40000))


def test_verdict_donnees_manquantes():
    print("verdict — donnees manquantes")
    check("volume non releve -> a relever", ss.verdict("a relever", 17) == "A RELEVER",
          ss.verdict("a relever", 17))
    check("difficulte non relevee -> a relever", ss.verdict(27100, "a relever") == "A RELEVER")



def _feuille_bidon():
    """Une feuille qui imite le classeur reel : en-tetes ligne 2 jusqu'a W (23)."""
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    for col in range(1, 24):
        ws.cell(2, col, f"EN-TETE {col}")
    return ws


def test_applique_seuils_place_les_colonnes():
    print("applique_seuils — placement")
    ws = _feuille_bidon()
    ss.applique_seuils(ws, [{"prix_vente": 240, "volume": 27100, "difficulte": 17}])
    check("premier en-tete ajoute en X (col 24)",
          ws.cell(2, 24).value == "PRIX VENTE MEDIAN CONSTATE CHEZ MLC (EUR)", ws.cell(2, 24).value)
    check("six colonnes ajoutees, la derniere en AC (col 29)",
          ws.cell(2, 29).value is not None and ws.cell(2, 30).value is None,
          f"col29={ws.cell(2,29).value} col30={ws.cell(2,30).value}")


def test_applique_seuils_calcule_la_ligne():
    print("applique_seuils — calcul")
    ws = _feuille_bidon()
    ss.applique_seuils(ws, [{"prix_vente": 240, "volume": 27100, "difficulte": 17}])
    check("prix vente recopie", ws.cell(5, 24).value == 240)
    check("prix achat max = 60", ws.cell(5, 25).value == 60.0, ws.cell(5, 25).value)
    check("articles min = 1", ws.cell(5, 26).value == 1, ws.cell(5, 26).value)
    check("verdict vert", str(ws.cell(5, 27).value).startswith("VERTE"), ws.cell(5, 27).value)


def test_applique_seuils_ne_laisse_aucune_case_vide():
    print("applique_seuils — zero case vide")
    ws = _feuille_bidon()
    ss.applique_seuils(ws, [{"volume": "a relever", "difficulte": "a relever"}])
    vides = [c for c in range(24, 30) if ws.cell(5, c).value in (None, "")]
    check("aucune case vide sur la ligne sans donnee", vides == [], f"vides={vides}")
    check("le prix non releve s'ecrit, il ne se devine pas",
          ws.cell(5, 25).value == ss.NON_RELEVE_CASE, ws.cell(5, 25).value)


def main():
    test_prix_achat_max()
    test_articles_min_panier()
    test_verdict_volume_et_difficulte()
    test_verdict_en_grappe()
    test_verdict_donnees_manquantes()
    test_applique_seuils_place_les_colonnes()
    test_applique_seuils_calcule_la_ligne()
    test_applique_seuils_ne_laisse_aucune_case_vide()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
