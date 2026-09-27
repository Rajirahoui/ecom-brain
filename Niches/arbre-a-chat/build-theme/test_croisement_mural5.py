# -*- coding: utf-8 -*-
"""Garde du croisement des pastilles de couleur, et de ce sur quoi il s'appuie.

Les deux fiches se pointent l'une l'autre par `fiche.couleurs`. Le theme masque
une pastille dont la fiche n'est pas disponible, donc rien ne rend tant que les
deux sont en DRAFT : ces tests sont le seul controle possible avant le passage
en ACTIVE.

Les deux premiers lisent le CODE, sans reseau. Le troisieme interroge la
boutique et ne tourne qu'avec `--reseau`, pour que la suite reste lancable hors
ligne.

  python3 test_croisement_mural5.py             les tests hors ligne
  python3 test_croisement_mural5.py --reseau    ceux-la plus la relecture API
"""
import json
import sys
from pathlib import Path

import fiches_mural5 as f

THEME = Path(__file__).parent


def test_les_deux_coloris_ont_un_nom_et_un_hex_distincts():
    assert f.CONTENU["clair"]["couleur_nom"] != f.CONTENU["noir"]["couleur_nom"]
    assert f.CONTENU["clair"]["couleur_hex"] != f.CONTENU["noir"]["couleur_hex"]
    for cle in ("clair", "noir"):
        h = f.CONTENU[cle]["couleur_hex"]
        assert h.startswith("#") and len(h) == 7, f"{cle} : {h} n'est pas un hexa a six chiffres"


def test_le_theme_masque_une_pastille_indisponible():
    """La garantie qui rend le DRAFT sans danger : une fiche non publiee ne rend pas.

    Si cette condition disparaissait du theme, les deux fiches en DRAFT
    afficheraient une pastille menant a une page 404.
    """
    liquid = (THEME / "sections" / "ch-fiche-produit.liquid").read_text(encoding="utf-8")
    assert "c.handle == product.handle or c.available" in liquid
    assert "ch_coul_n > 1" in liquid, "la rangee doit disparaitre s'il ne reste qu'un coloris"


def test_le_libelle_de_la_rangee_vient_d_un_metachamp_avec_defaut():
    """« LA COULEUR DE LA CORDE » etait ecrit en dur, et faux hors des poteaux.

    Sur le mural la corde est la seule piece IDENTIQUE entre les deux coloris ;
    sur les cactus c'est la base qui change. Le libelle est donc lu sur
    `fiche.couleur_libelle`, avec pour defaut la chaine historique : les quatre
    fiches de poteau, qui n'ont pas le metachamp, rendent inchangees.
    """
    liquid = (THEME / "sections" / "ch-fiche-produit.liquid").read_text(encoding="utf-8")
    assert liquid.count("couleur_libelle") == 2, "le libelle doit etre pilote en desktop ET en mobile"
    assert liquid.count("default: 'LA COULEUR DE LA CORDE'") == 2, (
        "sans defaut, les quatre fiches de poteau perdraient leur intitule")
    # Plus aucune occurrence en dur hors de ces deux valeurs par defaut.
    assert liquid.count("LA COULEUR DE LA CORDE") == 2


def test_le_style_de_bascule_mobile_est_dans_la_copie_locale():
    """Le 27/09, la copie locale ne portait pas ce bloc alors que le live si.

    La pousser aurait retire la bascule desktop/mobile de TOUTES les fiches
    produit. Un fichier local en retard sur le live est une bombe a retardement :
    ce test le fait remarquer avant le push, pas apres.
    """
    liquid = (THEME / "sections" / "ch-fiche-produit.liquid").read_text(encoding="utf-8")
    assert ".ch-root .ch-mob{display:none}" in liquid
    assert "@media (max-width:767px)" in liquid


def test_la_mise_en_garde_de_coloris_des_avis_est_toujours_dans_le_theme():
    """Elle porte la decision de mettre la photo du noir sur les deux fiches.

    La photo retenue montre le meuble noir. Elle n'est acceptable sous la fiche
    claire QUE parce que le theme rend cette phrase sous les cartes. Si elle
    disparait, la decision devient une description fausse.
    """
    liquid = (THEME / "snippets" / "ch-avis.liquid").read_text(encoding="utf-8")
    assert "Le coloris photographié n'est pas toujours celui vendu sur cette page" in liquid


def test_reseau_les_deux_fiches_se_pointent_l_une_l_autre():
    """Relit la boutique : meme liste des deux cotes, et les deux ids resolvent."""
    ids = f.ids_par_handle()
    assert set(ids) == {"clair", "noir"}, f"fiche absente : {set(('clair', 'noir')) - set(ids)}"
    assert len(set(ids.values())) == 2

    q = """query($id: ID!){ product(id:$id){ handle
      c: metafield(namespace:"fiche", key:"couleurs"){ value }
      n: metafield(namespace:"fiche", key:"couleur_nom"){ value } } }"""
    attendu = [ids["clair"], ids["noir"]]
    for cle, oid in ids.items():
        p = f.gql(q, {"id": oid})["data"]["product"]
        assert p["c"], f"{cle} : fiche.couleurs absent"
        assert json.loads(p["c"]["value"]) == attendu, (
            f"{cle} : fiche.couleurs = {p['c']['value']}, attendu {attendu}")
        assert p["n"]["value"] == f.CONTENU[cle]["couleur_nom"]

    # Une pastille qui pointe une fiche supprimee est le defaut n.1 du plan :
    # on verifie que les deux identifiants resolvent encore.
    q2 = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on Product { id handle } } }"""
    noeuds = f.gql(q2, {"ids": attendu})["data"]["nodes"]
    morts = [i for i, n in zip(attendu, noeuds) if not n]
    assert not morts, f"fiche.couleurs pointe des produits disparus : {morts}"


if __name__ == "__main__":
    reseau = "--reseau" in sys.argv
    for nom, fn in sorted(globals().items()):
        if not nom.startswith("test_"):
            continue
        if nom.startswith("test_reseau_") and not reseau:
            print(f"-- {nom} (passe, relancer avec --reseau)")
            continue
        fn()
        print(f"ok {nom}")
