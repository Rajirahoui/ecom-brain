# -*- coding: utf-8 -*-
"""Grille des cinq longueurs du poteau : prix, couts, SKU, coefficients.

Aucun reseau. Lancable sans pytest (`python3 test_longueurs_poteau.py`).
"""
import longueurs_poteau as lp


def test_quinze_lignes_par_fibre():
    for fibre in lp.FIBRES:
        lignes = lp.grille(fibre)
        assert len(lignes) == 15, f"{fibre} : {len(lignes)}"


def test_chaque_prix_tient_au_moins_le_double_du_cout():
    """Regle des paliers du 13/09 : en dessous de x2, un palier ne s'affiche pas."""
    for fibre in lp.FIBRES:
        for l in lp.grille(fibre):
            assert l["prix"] >= l["cout"] * 2, f"{fibre} {l['sku']} : {l['prix']} pour {l['cout']}"


def test_le_prix_monte_avec_la_longueur():
    for fibre in lp.FIBRES:
        for lot in lp.LOTS:
            prix = [l["prix"] for l in lp.grille(fibre) if l["lot"] == lot]
            assert prix == sorted(prix), f"{fibre} {lot} : {prix}"


def test_un_lot_coute_son_multiple():
    for l in lp.grille("ecru"):
        unite = [x for x in lp.grille("ecru")
                 if x["longueur"] == l["longueur"] and x["lot"] == lp.LOTS[0]][0]
        assert l["cout"] == round(unite["cout"] * lp.QUANTITE[l["lot"]], 2), l["sku"]


def test_les_sku_sont_uniques_et_portent_la_longueur():
    vus = set()
    for fibre in lp.FIBRES:
        for l in lp.grille(fibre):
            assert l["sku"] not in vus, l["sku"]
            vus.add(l["sku"])
            assert l["longueur"].split()[0] in l["sku"], l["sku"]


def test_le_bundle_du_massif_vise_une_longueur_qui_existe():
    from paliers import LONGUEUR_BUNDLE
    assert LONGUEUR_BUNDLE in lp.LONGUEURS


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
