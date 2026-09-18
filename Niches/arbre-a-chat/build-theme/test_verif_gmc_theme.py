#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fonctions pures de verif_gmc_theme.py : ce qu'une fiche ou une page ne doit
plus porter sur le theme GMC minimal, et ce qu'elle doit toujours porter.
Sourcer ~/.shopify-ecombrain.env avant (verif_paliers, importe en chaine, lit
SHOPIFY_SHOP dans l'environnement).
Se lance seul (python3 test_verif_gmc_theme.py) ou sous pytest."""
import sys

from verif_gmc_theme import (offerts_hors_livraison, defauts_fiche, defauts_page,
                             offert_majuscule, handles_a_controler)


def test_offerte_et_OFFERTE_sont_tolerees():
    assert offerts_hors_livraison("LIVRAISON OFFERTE ... Livraison offerte, ... ch-pan-offerte") == []


def test_offert_offerts_et_OFFERT_sont_releves():
    hits = offerts_hors_livraison("guide offert ; deux offerts ; GUIDE OFFERT AVEC")
    assert len(hits) == 3


def test_un_nom_de_fichier_offert_est_tolere():
    assert offerts_hors_livraison('src="/cdn/shop/files/04-offert.png" ; files/ch-j1-offert.webp ; /offert/') == []


def test_les_outils_offerts_des_cgu_sont_toleres():
    assert offerts_hors_livraison("Si vous utilisez les outils facultatifs offerts sur le site") == []
    assert offerts_hors_livraison("conditions auxquelles ces outils sont offerts par le ou les fournisseurs") == []
    assert offerts_hors_livraison("le guide offert avec chaque arbre") != []


def test_chaines_interdites_ciblent_la_promesse_pas_le_constat():
    from verif_gmc_theme import interdits_presents
    # Le 14/09, cette phrase du Massif etait gardee : sa structure est en bois,
    # l'opposition y etait vraie. L'audit de coherence du 15/09 l'a interdite
    # partout (§ C) : le site vend aussi la 184, en panneau de particules, et
    # designait donc comme defaut ce qu'il vend. La decision du 15/09 prime.
    assert interdits_presents("<p>Le poteau vissé dans l'aggloméré prend du jeu.</p>") == ["vissé dans l'aggloméré"]
    assert interdits_presents("<p>La vis tient dans le bois, pas dans l'aggloméré</p>") == ["pas dans l'aggloméré"]
    assert "{{ phone }}" in interdits_presents("<p>appeler au {{ phone }}</p>")
    assert ">Submit<" in interdits_presents("<button>Submit</button>")


def test_defauts_fiche_vide_sur_une_fiche_propre():
    html = ('<form class="ch-add-form"><input name="id" value="1">'
            '<s class="ch-cta-barre" hidden></s><span class="ch-cta-prix">249,00</span></form>'
            ' Livraison offerte <style>.ch-bump{border:0}</style>'
            """<script>var r = scope.querySelector('input[name="ch-formule"]:checked')</script>""")
    assert defauts_fiche(html) == []


def test_un_champ_formule_rendu_est_releve():
    html = ('<form class="ch-add-form"><input name="id" value="1"></form>'
            '<input type="radio" name="ch-formule" value="seul" checked>')
    assert any("ch-formule" in x for x in defauts_fiche(html))


def test_defauts_fiche_releve_chaque_marqueur():
    html = ('<input name="ch-formule"><div data-ch-bloc="formules"></div><label data-ch-bloc="bump">'
            '<input class="ch-bump"></label><s class="ch-cta-barre">1</s> économie guide offert')
    d = defauts_fiche(html)
    assert any("ch-formule" in x for x in d)
    assert any('data-ch-bloc="formules"' in x for x in d)
    assert any('data-ch-bloc="bump"' in x for x in d)
    assert any('class="ch-bump"' in x for x in d)
    assert any("barre" in x for x in d)
    assert any("économi" in x for x in d)
    assert any("offert" in x for x in d)
    assert any("ch-add-form" in x for x in d) and any('name="id"' in x for x in d)


def test_defauts_page_ne_voit_que_les_promesses():
    assert defauts_page("Livraison offerte en France") == []
    assert defauts_page("le guide des 7 premiers jours offert") != []


def test_offert_majuscule_ignore_la_livraison():
    assert offert_majuscule("LIVRAISON OFFERTE") is False
    assert offert_majuscule("GUIDE OFFERT AVEC CHAQUE ARBRE") is True


def test_handles_a_controler_intersecte_le_flux_et_signale_l_inconnu():
    connus = ["a", "b", "c"]
    flux = {"a": 1.0, "b": 2.0, "z": 9.0}
    a_controler, en_draft, inconnus = handles_a_controler(connus, flux)
    assert a_controler == ["a", "b"]
    assert en_draft == ["c"]
    assert inconnus == ["z"]


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
