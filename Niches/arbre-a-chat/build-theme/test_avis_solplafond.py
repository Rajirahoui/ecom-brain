# -*- coding: utf-8 -*-
"""Garde des avis fournisseur des trois fiches sol-plafond.

Une seule annonce fournisseur (1005009936581189) porte les trois coloris : la
note, le compte et les six cartes sont les memes sur les trois fiches, par
decision de Raji du 2026-09-29. Le theme ecrit deja sous les cartes que le
coloris photographie n'est pas toujours celui vendu.

Aucun reseau : le releve date est lu sur disque. Lancable sans pytest.
"""
import json
from pathlib import Path

import avis_solplafond as a
from avis_source import avis_utiles, statistiques

RELEVE = json.loads((Path(__file__).parent / a.RELEVE).read_text(encoding="utf-8"))


def test_note_et_compte_sont_ceux_du_fournisseur():
    st = statistiques(RELEVE)
    assert a.NOTE == st["note"] == 5.0
    assert a.NOTES == st["notes"] == 42
    assert a.charge()["ventilation"] == st["ventilation"]
    assert sum(st["ventilation"].values()) == a.NOTES


def test_chaque_texte_est_repris_mot_pour_mot():
    """Selectionner est licite, reformuler ne l'est pas."""
    releves = {u["texte"]: u for u in avis_utiles(RELEVE)}
    for c in a.charge()["avis"]:
        assert c["texte"] in releves, c["texte"][:40]
        r = releves[c["texte"]]
        assert (c["date"], c["pays"], c["etoiles"], c["traduit"]) == (
            r["date"], r["pays"], r["etoiles"], r["traduit"])


def test_six_cartes_sans_reserve():
    FREINS = ("mais", "bémol", "dommage", "vacille", "prix", "livr", "arrivé",
              "photo", "manteau", "pologne", "court")
    cartes = a.charge()["avis"]
    assert len(cartes) == 6
    for c in cartes:
        t = c["texte"].lower()
        assert not [f for f in FREINS if f in t], c["texte"]


def test_chaque_carte_a_une_photo_distincte():
    photos = [c["photo"] for c in a.charge(urls={n: f"u/{n}" for n in a.PHOTOS})["avis"]]
    assert len(photos) == 6 and len(set(photos)) == 6


def test_l_auteur_garde_sa_photo_quand_elle_est_retenue():
    for texte, nom in a.PROPRES.items():
        assert nom in a.PHOTOS, nom
        assert a.CARTES[texte] == nom


def test_aucune_photo_ecartee_n_est_servie():
    assert not set(a.PHOTOS) & set(a.ECARTEES)
    assert set(a.CARTES.values()) == set(a.PHOTOS)


def test_definition_utile():
    """Seuil : 560, le double de la carte de 280 px. Une seule exception, ecrite."""
    for nom in a.PHOTOS:
        u = a.utile(nom)
        if nom in a.SOUS_LE_SEUIL:
            assert u >= 540, nom
        else:
            assert u >= 560, (nom, u)


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
