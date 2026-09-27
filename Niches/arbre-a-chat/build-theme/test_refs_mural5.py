# -*- coding: utf-8 -*-
"""Garde du tri des photos fournisseur de l'AMT0379, coloris par coloris.

La galerie AliExpress est COMMUNE aux deux coloris : une photo rangee du mauvais
cote devient un verrou produit faux, et le moteur genere alors un meuble que
l'acheteur ne recevra pas. Aucun reseau. Lancable sans pytest.
"""
import refs_mural5


def test_aucune_photo_dans_les_deux_coloris():
    """Une meme photo des deux cotes voudrait dire que le tri n'a pas tranche."""
    clair = {p.name for p in refs_mural5.CLAIR}
    noir = {p.name for p in refs_mural5.NOIR}
    assert clair & noir == set()


def test_les_deux_ecartees_ne_sont_dans_aucun_jeu():
    """Une femme est assise dans le canape sur ces deux la : elles ne servent a rien."""
    tous = set(refs_mural5.CLAIR) | set(refs_mural5.NOIR)
    for nom in refs_mural5.ECARTEES:
        assert not any(p.name == nom for p in tous), f"{nom} est ecartee, elle ne doit servir a rien"


def test_chaque_coloris_a_son_verrou_packshot():
    """Sans verrou, carrousel_mural5 n'a rien a faire tenir identique."""
    assert refs_mural5.VERROU["clair"].exists()
    assert refs_mural5.VERROU["noir"].exists()


def test_d05_est_rangee_en_noir():
    """Regression du 27/09 : d05 est la version NOIRE de l'infographie g03.

    Elle etait rangee en clair. Une infographie du mauvais coloris devient un
    verrou produit faux, et le moteur genere alors un meuble que l'acheteur ne
    recevra pas.
    """
    assert "d05.jpg" in refs_mural5.TRI_NOIR
    assert "d05.jpg" not in refs_mural5.TRI_CLAIR


def test_les_deux_jeux_sont_symetriques():
    """Chaque visuel du fournisseur existe dans les deux coloris.

    Un jeu qui se desequilibre est le signe qu'une photo est mal rangee : c'est
    ce desequilibre, 9 contre 7, qui a fait trouver d05.
    """
    assert len(refs_mural5.TRI_CLAIR) == len(refs_mural5.TRI_NOIR)


def test_les_matieres_different_entre_les_deux_coloris():
    """Le noir n'est pas le clair repeint : son poteau est en sisal teinte noir.

    Releve a la loupe sur d03 et d08 le 27/09. Ecrire la meme matiere des deux
    cotes serait une description fausse au sens du gate HALAL.
    """
    c, n = refs_mural5.MATIERES["clair"], refs_mural5.MATIERES["noir"]
    assert set(c) == set(n) == {"bois", "poteau", "tapis", "marches", "coussins"}
    for piece in c:
        assert c[piece] != n[piece], f"{piece} : meme matiere annoncee des deux cotes"
    assert "naturel" in c["poteau"] and "teinte noir" in n["poteau"]


def test_le_dossier_d_un_coloris_ne_contient_QUE_sa_liste():
    """`--ranger` copie ; sans menage, une photo mal rangee survit a la correction.

    C'est l'incident d05 rejoue : on corrige la liste, on relance `--ranger`, et
    la photo du mauvais coloris reste sur le disque. `lire()` ne la voit pas, il
    ne rend que les fichiers DE la liste, et quiconque prend une reference a la
    main dans ce dossier repart avec le mauvais coloris.
    """
    for coloris, liste in (("clair", refs_mural5.TRI_CLAIR), ("noir", refs_mural5.TRI_NOIR)):
        d = refs_mural5.REFS / "produit" / coloris
        sur_disque = {p.name for p in d.iterdir() if p.is_file() and not p.name.startswith(".")}
        assert sur_disque == set(liste), (
            f"{coloris} : en trop {sorted(sur_disque - set(liste))}, "
            f"manquantes {sorted(set(liste) - sur_disque)}")


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
