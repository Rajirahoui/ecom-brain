#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'appariement d'une photo a chaque carte d'avis.

La regle qui compte est la premiere : un avis qui dit « mon chat sur la photo »
doit recevoir SA photo, sinon la page ment. Constate le 20/09 sur le hamac
mural, dont les trois photos retenues appartiennent toutes a l'unique avis
affichable, et sur deux avis ecartes qui renvoyaient a leurs propres photos.
"""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from avis_metachamps import apparier  # noqa: E402


def cle(url):
    return hashlib.sha1(url.encode()).hexdigest()[:10] + ".jpg"


def test_un_avis_recoit_sa_propre_photo_quand_elle_est_retenue():
    sienne = "https://source/a.jpg"
    retenues = {cle(sienne): "https://cdn/ch-avis-a-750.jpg"}
    assert apparier(retenues, [{"photos": [sienne]}]) == ["https://cdn/ch-avis-a-750.jpg"]


def test_un_avis_sans_photo_a_lui_recoit_la_plus_nette_restante():
    retenues = {"x.jpg": "https://cdn/ch-avis-x-384.jpg",
                "y.jpg": "https://cdn/ch-avis-y-750.jpg"}
    assert apparier(retenues, [{"photos": []}]) == ["https://cdn/ch-avis-y-750.jpg"]


def test_la_photo_d_un_auteur_n_est_pas_donnee_a_quelqu_un_d_autre():
    """L'avis sans photo passe en premier : il ne doit pas prendre celle du second."""
    sienne = "https://source/b.jpg"
    retenues = {cle(sienne): "https://cdn/ch-avis-b-750.jpg",
                "z.jpg": "https://cdn/ch-avis-z-562.jpg"}
    sortie = apparier(retenues, [{"photos": []}, {"photos": [sienne]}])
    assert sortie == ["https://cdn/ch-avis-z-562.jpg", "https://cdn/ch-avis-b-750.jpg"]


def test_une_photo_ne_sert_jamais_deux_fois():
    retenues = {"x.jpg": "https://cdn/ch-avis-x-750.jpg"}
    assert apparier(retenues, [{"photos": []}, {"photos": []}]) == ["https://cdn/ch-avis-x-750.jpg", ""]


def test_une_photo_non_retenue_a_la_revue_ne_remonte_pas_par_son_auteur():
    """La revue a l'oeil fait loi : une photo ecartee reste ecartee, meme si
    l'avis de son auteur est affiche."""
    ecartee = "https://source/personne-visible.jpg"
    retenues = {"x.jpg": "https://cdn/ch-avis-x-750.jpg"}
    assert apparier(retenues, [{"photos": [ecartee]}]) == ["https://cdn/ch-avis-x-750.jpg"]


def test_sans_aucune_photo_les_cartes_restent_du_texte():
    assert apparier({}, [{"photos": []}, {"photos": []}]) == ["", ""]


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
