import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import tb_produits as tp  # noqa: E402

FICHE = {"titre": "T", "handle": "h", "description_html": "<p>x</p>", "temu": "123", "prix_provisoire": 219.9,
         "tags": ["tabouret-de-bar-vert"], "seo_titre": "S", "seo_description": "D", "puces": ["A|b", "C|d"],
         "caracteristiques": ["L|V"], "faq": ["Q|R"], "couleur": "Vert", "couleur_hex": "#24432f", "accroche": "acc"}


def test_toujours_draft_prix_et_tag_provisoire():
    e = tp.construire_entree(FICHE, None, None)
    assert e["status"] == "DRAFT"
    assert e["variants"][0]["price"] == "219.90"
    assert "prix-provisoire" in e["tags"] and "temu-123" in e["tags"]
    assert "files" not in e and "id" not in e


def test_un_produit_deja_en_ligne_garde_son_statut():
    e = tp.construire_entree(FICHE, None, {"id": "gid://shopify/Product/1", "status": "ACTIVE"})
    assert e["status"] == "ACTIVE" and e["id"] == "gid://shopify/Product/1"


def test_listes_en_multiligne_et_poids_du_lot():
    e = tp.construire_entree(dict(FICHE, poids_kg=8.5), [{"originalSource": "u"}], {"id": "gid://x"})
    puces = next(m for m in e["metafields"] if m["key"] == "puces")
    assert puces["type"] == "multi_line_text_field" and puces["value"] == "A|b\nC|d"
    assert e["variants"][0]["inventoryItem"]["measurement"]["weight"]["value"] == 17.0
    assert e["id"] == "gid://x" and e["files"] == [{"originalSource": "u"}]


def test_titres_sans_tabouret_de_bar_sont_signales():
    html = ("<p>x</p><h2>Un tabouret de bar avec dossier</h2><h2>Vérin à gaz et socle de 41 cm</h2>"
            "<h3>Des tabourets hauts de bar</h3><h2>Un <strong>velours</strong> bleu</h2>")
    assert tp.titres_sans_mot_cle(html) == ["Vérin à gaz et socle de 41 cm", "Un velours bleu"]


def test_traiter_refuse_une_fiche_dont_un_titre_n_a_pas_tabouret_de_bar(tmp_path, monkeypatch):
    import json as js
    import pytest
    f = dict(FICHE, description_html="<h2>Vérin à gaz et socle de 41 cm</h2>")
    (tmp_path / "x.json").write_text(js.dumps(f), encoding="utf-8")
    monkeypatch.setattr(tp, "FICHES", tmp_path)
    monkeypatch.setattr(tp, "produit_existant", lambda h: (_ for _ in ()).throw(AssertionError("ne doit pas appeler Shopify")))
    with pytest.raises(ValueError, match="tabouret de bar"):
        tp.traiter("x")


def test_lot_de_4_et_unite_nomment_la_variante_et_multiplient_le_poids():
    e4 = tp.construire_entree(dict(FICHE, lot=4, poids_kg=5.0), None, None)
    assert e4["variants"][0]["optionValues"][0]["name"] == "Lot de 4"
    assert e4["productOptions"][0]["values"][0]["name"] == "Lot de 4"
    assert e4["variants"][0]["inventoryItem"]["measurement"]["weight"]["value"] == 20.0
    e1 = tp.construire_entree(dict(FICHE, lot=1), None, None)
    assert e1["variants"][0]["optionValues"][0]["name"] == "À l'unité"
    assert tp.construire_entree(FICHE, None, None)["variants"][0]["optionValues"][0]["name"] == "Lot de 2"


def test_une_fiche_une_seule_collection_celle_de_son_titre():
    f = dict(FICHE, titre="Tabouret de bar vert en velours", tags=["tabouret-de-bar-vert", "tabouret-de-bar-velours", "chaise-de-bar-verte"])
    assert tp.collections_de(f) == ["tabouret-de-bar-vert"]


def test_titre_sans_le_mot_de_sa_collection_refuse():
    import pytest
    f = dict(FICHE, titre="Tabouret de bar scandinave blanc", tags=["tabouret-de-bar-bois"])
    with pytest.raises(ValueError, match="tabouret-de-bar-bois"):
        tp.collections_de(f)


def test_une_chaise_va_aussi_dans_la_mere_chaise_de_bar():
    f = dict(FICHE, titre="Chaise de bar verte en velours", tags=["chaise-de-bar-verte"])
    assert tp.collections_de(f) == ["chaise-de-bar-verte", "chaise-de-bar"]
