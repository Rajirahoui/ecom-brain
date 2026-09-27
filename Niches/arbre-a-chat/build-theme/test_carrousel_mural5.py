# -*- coding: utf-8 -*-
"""Garde des consignes envoyees au moteur pour les douze slides du mural 5 pieces.

Une consigne fausse coute une generation payee et une image a jeter, et si elle
passe le controle a l'oeil elle devient une description mensongere sur la fiche.
Ces tests sont ce qui separe les deux coloris AVANT de depenser un rendu.

Aucun reseau, aucune generation. Lancable sans pytest.
"""
import carrousel_mural5 as c
import refs_mural5


def consignes(coloris):
    return {cle: c.consigne(coloris, s, texte)
            for cle, _f, _s, texte, _v, _sc in c.SLIDES
            for s in [next(x for x in c.SLIDES if x[0] == cle)]}


def test_le_poteau_du_noir_est_annonce_en_sisal_teinte():
    """Releve du 27/09 : le poteau du BK est gaine de sisal noir, pas naturel.

    Le plan disait l'inverse. Une consigne qui demande du sisal naturel sur le
    noir produit un rendu qui decrit un article que l'acheteur ne recevra pas.
    """
    for texte in consignes("noir").values():
        t = texte.lower()          # la consigne met les matieres en capitales pour le moteur
        assert "black dyed sisal" in t
        assert "natural undyed sisal post" not in t


def test_le_poteau_du_clair_est_annonce_en_sisal_naturel():
    for texte in consignes("clair").values():
        assert "natural undyed sisal" in texte.lower()


def test_les_deux_coloris_n_ont_jamais_la_meme_consigne():
    """Deux consignes identiques voudraient dire que le coloris ne pilote rien."""
    a, b = consignes("clair"), consignes("noir")
    for cle in a:
        assert a[cle] != b[cle], f"slide {cle} : meme consigne pour les deux coloris"


def test_aucune_consigne_n_autorise_une_personne():
    for coloris in ("clair", "noir"):
        for texte in consignes(coloris).values():
            assert "No people in frame" in texte


def test_toute_consigne_exige_le_retrait_du_filigrane():
    """Les photos fournisseur portent PAWZ ROAD et des legendes anglaises."""
    for coloris in ("clair", "noir"):
        for texte in consignes(coloris).values():
            assert "PAWZ ROAD" in texte


def test_la_consigne_decrit_les_cinq_pieces():
    """Cinq pieces vendues, cinq pieces nommees, sinon le moteur en invente une.

    Chaque piece est cherchee par ses mots, pas par une phrase figee : le coloris
    insere ses adjectifs de matiere au milieu (« BLACK DYED SISAL post »).
    """
    pieces = {
        "grande plateforme": ["84 cm"],
        "perchoir": ["42 cm"],
        "poteau": ["sisal", "post"],
        "escalier": ["two step"],
        "tapis": ["scratching mat"],
    }
    for coloris in ("clair", "noir"):
        d = c.COLORIS[coloris]["decrit"].lower()
        for piece, mots in pieces.items():
            for mot in mots:
                assert mot in d, f"{coloris} : {piece} absent de la description ({mot})"


def test_les_matieres_du_decrit_viennent_du_releve():
    """Le decrit ne reinvente pas les matieres : il cite refs_mural5.MATIERES."""
    assert "teinte noir" in refs_mural5.MATIERES["noir"]["poteau"]
    assert "black" in c.COLORIS["noir"]["decrit"].lower()
    assert "brun noyer" in refs_mural5.MATIERES["noir"]["bois"]
    assert "walnut" in c.COLORIS["noir"]["decrit"].lower()


def test_les_six_slides_ont_des_fichiers_distincts():
    fichiers = [f for _c, f, _s, _t, _v, _sc in c.SLIDES]
    assert len(fichiers) == 6 and len(set(fichiers)) == 6


def test_chaque_scene_de_reference_existe():
    for _cle, _f, scene, _t, _v, _sc in c.SLIDES:
        assert (c.SCENES / scene).exists(), f"scene absente : {scene}"


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
