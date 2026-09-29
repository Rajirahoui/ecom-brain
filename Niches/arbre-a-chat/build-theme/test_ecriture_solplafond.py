# -*- coding: utf-8 -*-
"""Garde des lots d'ecriture des trois fiches sol-plafond. Aucun reseau.

Ce que ces tests tiennent : l'ecriture vise un ID fixe et jamais un handle (le
handle change en cours de route), une redirection accompagne chaque changement
de handle, et une bande ne part jamais sans l'URL de son image.
"""
import json

import fiches_solplafond as f


def test_les_trois_ids_sont_fixes():
    assert set(f.IDS) == {"beige", "vert", "brun"}
    assert len(set(f.IDS.values())) == 3


def test_le_changement_de_handle_porte_sa_redirection():
    for cle in ("vert", "brun"):
        e = f.entree_textes(cle)
        assert e["handle"].endswith("252-cm-" + cle)
        assert e["redirectNewHandle"] is True
        assert e["id"] == f.IDS[cle]


def test_le_beige_garde_son_handle_sans_redirection():
    e = f.entree_textes("beige")
    assert e["handle"] == "arbre-a-chat-sol-plafond-256-cm-beige"
    assert "redirectNewHandle" not in e


def test_la_description_seo_part_avec_les_textes():
    for cle in f.IDS:
        e = f.entree_textes(cle)
        assert e["seo"]["description"] == f.CONTENU[cle]["seo_description"]
        assert e["title"] == f.CONTENU[cle]["titre"]


def test_les_cinq_axes_de_grille_sont_ecrits():
    for cle in f.IDS:
        lot = f.lot_specs(cle)
        cles = {m["key"] for m in lot if m["namespace"] == "specs"}
        assert cles == {"dimensions_grille", "matiere", "montage", "profil_chat", "grille_note"}
        assert all(m["ownerId"] == f.IDS[cle] for m in lot)


def test_une_bande_sans_url_arrete_tout():
    try:
        f.bandes_resolues("vert", {})
    except SystemExit:
        return
    raise AssertionError("une bande sans image est partie")


def test_les_bandes_resolues_portent_des_url():
    table = {b["src"]: f"https://cdn.shopify.com/{b['src']}.webp"
             for cle in f.IDS for b in f.CONTENU[cle]["bandes"] if "src" in b}
    for cle in f.IDS:
        for b in f.bandes_resolues(cle, table):
            if "src" in b:
                assert b["src"].startswith("https://cdn.shopify.com/")


def test_le_lot_sections_porte_benefices_bandes_et_source_du_prix():
    table = {b["src"]: "https://cdn.shopify.com/x.webp"
             for cle in f.IDS for b in f.CONTENU[cle]["bandes"] if "src" in b}
    for cle in f.IDS:
        lot = {m["key"]: m for m in f.lot_sections(cle, table)}
        assert set(lot) == {"benefices", "bandes", "source_prix"}
        assert lot["benefices"]["value"] == "\n".join(f.CONTENU[cle]["benefices"])
        assert len(json.loads(lot["bandes"]["value"])) == 5


def test_le_croisement_met_les_trois_fiches_dans_le_meme_ordre():
    lot = f.lot_croisement()
    listes = [m["value"] for m in lot if m["key"] == "couleurs"]
    assert len(listes) == 3 and len(set(listes)) == 1
    assert json.loads(listes[0]) == [f.IDS["beige"], f.IDS["vert"], f.IDS["brun"]]
    libelles = [m["value"] for m in lot if m["key"] == "couleur_libelle"]
    assert libelles == ["LE COLORIS"] * 3


if __name__ == "__main__":
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_"):
            fn()
            print(f"ok {nom}")
