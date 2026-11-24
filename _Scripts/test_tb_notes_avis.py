"""Tests des notes d'avis réels posées sur les produits du store tabouret (tb_notes_avis.py)."""
import tb_notes_avis as n


def test_note_de_lit_la_note_et_le_nombre_du_produit():
    assert n.note_de({"review": {"num": 21, "score": 4.4, "boutique_num": 27694, "boutique_score": 4.7}}) == (4.4, 21)


def test_note_de_ignore_un_produit_sans_avis_meme_si_la_boutique_en_a():
    assert n.note_de({"review": {"num": 0, "score": 0, "boutique_num": 900, "boutique_score": 4.7}}) is None
    assert n.note_de({}) is None


def test_notes_par_handle_suit_le_modele_temu_de_chaque_fiche_copies_comprises():
    fiches = [{"handle": "h-orig", "temu": "1"}, {"handle": "h-copie", "temu": "1"}, {"handle": "h-sans", "temu": "2"},
              {"handle": "h-inconnu", "temu": "3"}]
    donnees = {"1": {"review": {"num": 64, "score": 4.8}}, "2": {"review": {"num": 0, "score": 0}}}
    assert n.notes_par_handle(fiches, donnees.get) == {"h-orig": (4.8, 64), "h-copie": (4.8, 64)}


def test_metafields_de_ecrit_la_note_avec_un_point_decimal():
    assert n.metafields_de("gid://shopify/Product/1", (4.4, 21)) == [
        {"ownerId": "gid://shopify/Product/1", "namespace": "tbar", "key": "note", "type": "number_decimal", "value": "4.4"},
        {"ownerId": "gid://shopify/Product/1", "namespace": "tbar", "key": "nb_avis", "type": "number_integer", "value": "21"},
    ]
