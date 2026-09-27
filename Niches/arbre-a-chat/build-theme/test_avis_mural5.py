# -*- coding: utf-8 -*-
"""Garde des avis fournisseur des deux fiches murales.

Deux notes chez le fournisseur, une seule porte un texte. Le texte ne parle que
du montage et du type de mur : il vaut pour les deux coloris. La photo retenue
montre le meuble noir, et c'est le theme qui porte la mise en garde de coloris,
deja ecrite dans `snippets/ch-avis.liquid`.

Aucun reseau. Lancable sans pytest.
"""
import avis_mural5


def test_les_deux_fiches_annoncent_la_meme_note_et_le_meme_compte():
    c, n = avis_mural5.charge("clair"), avis_mural5.charge("noir")
    assert avis_mural5.NOTE == 5.0
    assert avis_mural5.NOTES == 2
    assert c["ecrits"] == n["ecrits"] == 1


def test_aucun_avis_sans_texte_ne_remplit_une_carte():
    """Une note sans commentaire compte dans les 2 notes, elle ne fait pas une carte."""
    for cle in ("clair", "noir"):
        for a in avis_mural5.charge(cle)["avis"]:
            assert a["texte"].strip()


def test_la_ventilation_somme_au_nombre_de_notes():
    for cle in ("clair", "noir"):
        v = avis_mural5.charge(cle)["ventilation"]
        assert sum(v.values()) == avis_mural5.NOTES


def test_le_texte_est_repris_mot_pour_mot():
    """Reprendre un avis fournisseur est licite, le reformuler ne l'est pas."""
    a = avis_mural5.charge("noir")["avis"][0]
    assert a["texte"] == avis_mural5.AVIS_ECRIT["texte"]
    assert a["date"] == "26 août 2026"
    assert a["etoiles"] == 5


def test_le_meme_texte_sur_les_deux_fiches():
    """Il parle du montage et du type de mur, jamais du coloris."""
    c = avis_mural5.charge("clair")["avis"][0]["texte"]
    n = avis_mural5.charge("noir")["avis"][0]["texte"]
    assert c == n
    for mot in ("noir", "beige", "clair", "coloris", "couleur"):
        assert mot not in c.lower(), f"l'avis parle du coloris ({mot}), il ne peut pas coiffer les deux"


def test_une_seule_photo_retenue_et_elle_est_assez_definie():
    """Regle du vault : definition utile = min(largeur, hauteur * 3/4) dans le cadre 3/4."""
    assert len(avis_mural5.PHOTOS_RETENUES) == 1
    for nom in avis_mural5.PHOTOS_RETENUES:
        w, h = avis_mural5.taille(nom)
        assert min(w, h * 3 // 4) >= 296, f"{nom} : trop peu defini pour la carte"


def test_la_photo_ecartee_l_est_pour_une_raison_ecrite():
    assert avis_mural5.PHOTOS_ECARTEES
    for nom, raison in avis_mural5.PHOTOS_ECARTEES.items():
        assert raison.strip(), f"{nom} ecartee sans raison"


def test_aucune_note_inventee():
    """La note affichee est celle relevee, pas une moyenne recalculee."""
    assert avis_mural5.RELEVE_LE == "2026-09-27"


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
