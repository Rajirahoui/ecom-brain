"""Tests de l'ordre mélangé des collections. Lancer : python3 test_melanger.py"""
from melanger_collections import arranger, voisins_identiques

def modele_de(table):
    return lambda h: table[h]

def test_jamais_cote_a_cote_quand_possible():
    table = {f"a{i}": "A" for i in range(10)} | {f"b{i}": "B" for i in range(4)} | {f"c{i}": "C" for i in range(3)} | {f"d{i}": "D" for i in range(3)}
    base = sorted(table)  # les A d'abord : le pire cas
    ordre = arranger(base, modele_de(table), vendus={})
    assert sorted(ordre) == sorted(base)
    assert voisins_identiques(ordre, modele_de(table), 1) == 0

def test_voisins_verticaux_evites_si_assez_de_modeles():
    table = {}
    for m in "ABCDEF":
        for i in range(3):
            table[f"{m}{i}"] = m
    base = sorted(table)
    ordre = arranger(base, modele_de(table), vendus={})
    for d in (1, 2, 4):
        assert voisins_identiques(ordre, modele_de(table), d) == 0, d

def test_produit_vendu_reste_en_haut():
    table = {"a1": "A", "a2": "A", "b1": "B", "b2": "B", "c1": "C", "c2": "C", "d1": "D", "d2": "D"}
    base = sorted(table)
    ordre = arranger(base, modele_de(table), vendus={"d2": 3})
    assert ordre.index("d2") == 0

def test_produit_inconnu_est_son_propre_modele():
    from melanger_collections import modele_ou_soi
    m = modele_ou_soi({"x": "X"})
    assert m("x") == "X" and m("nouveau") == "nouveau"

if __name__ == "__main__":
    for nom, f in list(globals().items()):
        if nom.startswith("test_"):
            f(); print("OK", nom)
