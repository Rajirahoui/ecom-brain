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


def test_listes_en_multiligne_et_poids_du_lot():
    e = tp.construire_entree(dict(FICHE, poids_kg=8.5), [{"originalSource": "u"}], {"id": "gid://x"})
    puces = next(m for m in e["metafields"] if m["key"] == "puces")
    assert puces["type"] == "multi_line_text_field" and puces["value"] == "A|b\nC|d"
    assert e["variants"][0]["inventoryItem"]["measurement"]["weight"]["value"] == 17.0
    assert e["id"] == "gid://x" and e["files"] == [{"originalSource": "u"}]
