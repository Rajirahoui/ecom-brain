#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La table de la grille Caracteristiques. Se lance seul ou sous pytest.

Ce qui doit tenir ici : aucune valeur sans provenance (c'est la seule barriere
contre une valeur inventee), aucun axe hors de la liste fermee, et aucune
chaine que le site a retiree.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from interdits import interdits_pour_push  # noqa: E402
from specs_grille import AXES, charger  # noqa: E402

GRILLE = charger()
ATTENDUES = {
    "le-massif": 5,
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": 6,
    "arbre-a-chat-170-cm-multi-niveaux": 5,
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": 4,
    "arbre-a-chat-compact-2-configurations": 5,
    "arbre-a-chat-nid-ferme-entree-de-gamme": 4,
}


def test_les_six_fiches_sont_la_et_portent_le_nombre_d_axes_attendu():
    assert set(GRILLE) == set(ATTENDUES)
    for handle, n in ATTENDUES.items():
        assert len(GRILLE[handle]["axes"]) == n, handle


def test_aucun_axe_hors_de_la_liste_fermee():
    for handle, fiche in GRILLE.items():
        for cle in fiche["axes"]:
            assert cle in AXES, f"{handle} : axe inconnu {cle}"


def test_chaque_valeur_porte_une_valeur_et_une_provenance():
    """Sans provenance ecrite, rien ne distingue un releve d'une invention."""
    for handle, fiche in GRILLE.items():
        for cle, champ in fiche["axes"].items():
            assert champ["valeur"].strip(), f"{handle}.{cle} : valeur vide"
            assert champ["source"].strip(), f"{handle}.{cle} : source vide"


def test_chaque_fiche_renseignee_porte_sa_ligne_de_source():
    for handle, fiche in GRILLE.items():
        assert fiche["note"].strip(), f"{handle} : note de source vide"


def test_aucun_tiret_cadratin():
    for handle, fiche in GRILLE.items():
        textes = [c["valeur"] for c in fiche["axes"].values()] + [fiche["note"]]
        for t in textes:
            assert "—" not in t, f"{handle} : tiret cadratin dans {t!r}"


def test_aucune_chaine_retiree_du_site():
    marqueurs = interdits_pour_push()
    for handle, fiche in GRILLE.items():
        textes = [c["valeur"] for c in fiche["axes"].values()] + [fiche["note"]]
        for t in textes:
            fautifs = [m for m in marqueurs if m in t]
            assert not fautifs, f"{handle} : {fautifs}"


def test_le_184_annonce_deux_chats_et_pas_le_chiffre_du_fabricant():
    """Coherence de page : les benefices et la bande du 184 disent deux chats.

    Le fabricant en annonce quatre a cinq. Servir les deux chiffres sur la meme
    page est exactement la contradiction traquee par l'audit du 15/09.
    """
    v = GRILLE["arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac"]["axes"]["nb_chats"]["valeur"]
    assert "eux chats" in v
    assert "4" not in v and "cinq" not in v


def test_aucune_valeur_ne_porte_de_note_chiffree_ni_de_diametre():
    """Ni note de stabilite, ni diametre de poteau, ni charge : non mesures."""
    for handle, fiche in GRILLE.items():
        for cle, champ in fiche["axes"].items():
            bas = champ["valeur"].lower()
            for mot in ("/10", "stabilité", "diamètre des poteaux", "supporte"):
                assert mot not in bas, f"{handle}.{cle} : {mot}"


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
