# -*- coding: utf-8 -*-
"""Garde de la grille de prix et du jeu de medias des deux fiches murales.

Une variante restee au prix d'import se vend a perte, et un media du mauvais
coloris decrit un article que l'acheteur ne recevra pas. Les deux se voient ici,
avant tout appel reseau.

Aucun reseau. Lancable sans pytest.
"""
import fiches_mural5 as f


def test_le_prix_couvre_le_cout():
    assert float(f.PRIX) > float(f.COUT)


def test_le_coefficient_tient_la_fourchette_du_catalogue():
    """Le catalogue tient ses coefficients entre 2,2 et 3,3 depuis la campagne poteau.

    Le plancher assere doit etre celui de la docstring : a 2,0, un prix de 140 EUR
    (coef 2,07) passait tout en cassant la regle ecrite.
    """
    coef = float(f.PRIX) / float(f.COUT)
    assert 2.2 <= coef <= 3.3, f"coefficient {coef:.2f} hors de la fourchette du catalogue"


def test_le_prix_est_celui_decide_par_raji():
    """149 EUR, decision du 27/09. Un changement doit etre une decision, pas une derive."""
    assert f.PRIX == "149.00"
    assert f.COUT == "67.69"


def test_les_deux_sku_sont_distincts():
    assert f.CONTENU["clair"]["sku"] != f.CONTENU["noir"]["sku"]


def test_les_sept_medias_de_chaque_fiche_ont_un_alt_unique():
    for cle, (_dossier, ordre) in f.MEDIAS.items():
        alts = [a for _n, a in ordre]
        assert len(alts) == 7, f"{cle} : {len(alts)} medias au lieu de 7"
        assert len(set(alts)) == 7, f"{cle} : deux medias partagent leur alt"


def test_aucun_media_ne_vient_du_dossier_de_l_autre_coloris():
    """Le piege du produit : la galerie fournisseur est commune aux deux."""
    for cle, (dossier, _ordre) in f.MEDIAS.items():
        assert cle in dossier, f"{cle} : les medias sont pris dans {dossier}"


def test_chaque_alt_nomme_son_coloris():
    """Un alt qui ne dit pas le coloris se recopie d'une fiche a l'autre sans qu'on le voie.

    La moitie positive seule ne suffit pas : quatre des sept alts du noir
    contiennent deja « clair » (« sur fond clair », « sur un grand mur clair »),
    donc coller un alt du noir sur la fiche claire passait le test. La moitie
    NEGATIVE est celle qui attrape le piege principal du produit.
    """
    for cle, exiges, interdits in (
            ("clair", ("bois clair",), ("noir", "noire")),
            ("noir", ("noir", "noire"), ("bois clair",))):
        _dossier, ordre = f.MEDIAS[cle]
        for nom, alt in ordre:
            a = alt.lower()
            assert any(m in a for m in exiges), f"{cle}/{nom} : alt muet sur son coloris"
            assert not any(m in a for m in interdits), (
                f"{cle}/{nom} : l'alt annonce l'autre coloris. « {alt} »")


def test_aucun_alt_ni_spec_ne_nomme_une_essence_de_bois():
    """Le fournisseur publie « Matériau : Bois », sans essence. En nommer une serait faux."""
    essences = ("bouleau", "noyer", "chêne", "chene", "hêtre", "hetre", "pin massif",
                "acacia", "teck", "bambou")
    textes = [f.SPECS_MATIERES, f.SPECS_DIMENSIONS]
    for _cle, (_d, ordre) in f.MEDIAS.items():
        textes += [alt for _n, alt in ordre]
    t = " ".join(textes).lower()
    trouvees = [e for e in essences if e in t]
    assert not trouvees, f"essences nommees : {trouvees}"


def test_le_gabarit_est_celui_des_autres_muraux():
    assert f.GABARIT == "ch-mural"


def test_les_specs_ne_portent_aucune_hauteur_totale():
    t = (f.SPECS_DIMENSIONS + " " + f.SPECS_MATIERES).lower()
    assert "aucune hauteur totale" in t, "les specs doivent dire pourquoi la hauteur manque"
    assert "de haut au total" not in t


def test_les_specs_matieres_separent_les_deux_coloris():
    """Annoncer un sisal naturel sur les deux serait faux depuis le releve du 27/09."""
    t = f.SPECS_MATIERES.lower()
    assert "teinté noir" in t and "naturel" in t


if __name__ == "__main__":
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_"):
            fn()
            print(f"ok {nom}")
