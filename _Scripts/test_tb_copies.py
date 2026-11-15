"""Tests des copies de fiches produits par collection (tb_copies)."""
import tb_copies as c

ORIG = {"slug": "tabouret-velours-noir", "handle": "tabouret-de-bar-velours-noir", "titre": "Tabouret de bar velours noir",
        "seo_titre": "Tabouret de bar velours noir", "seo_description": "D", "description_html": "<p>o</p>", "temu": "1",
        "prix_provisoire": 199.9, "tags": ["tabouret-de-bar-velours", "chaise-de-bar-noire", "tabouret-de-bar-noir"],
        "alts": ["Tabouret de bar velours noir, de face", "Deux tabourets de bar noirs dans une cuisine"], "carrousel": "x-v1",
        "puces": ["A|b"], "caracteristiques": ["L|V"], "faq": ["Q|R"], "couleur": "Noir", "couleur_hex": "#000", "accroche": "a"}
COPIE = {"slug": "chaise-velours-noire", "copie_de": "tabouret-velours-noir", "collection": "chaise-de-bar-noire",
         "titre": "Chaise de bar noire en velours", "seo_description": "D2", "description_html": "<p>c</p>"}


def test_fusion_reprend_l_original_et_remplace_titre_description_tags():
    f = c.fusion(ORIG, COPIE)
    assert f["titre"] == f["seo_titre"] == "Chaise de bar noire en velours"
    assert f["handle"] == "chaise-de-bar-noire-en-velours"
    assert f["description_html"] == "<p>c</p>" and f["seo_description"] == "D2"
    assert f["tags"] == ["chaise-de-bar-noire", "chaise-de-bar"] and f["copie_de"] == "tabouret-velours-noir"
    assert f["prix_provisoire"] == 199.9 and f["caracteristiques"] == ["L|V"] and f["carrousel"] == "x-v1"
    assert ORIG["titre"] == "Tabouret de bar velours noir"  # l'original n'est pas modifié


def test_copie_chaise_renomme_les_alts():
    f = c.fusion(ORIG, COPIE)
    assert f["alts"] == ["Chaise de bar velours noir, de face", "Deux chaises de bar noirs dans une cuisine"]


def test_copie_tabouret_garde_les_alts():
    f = c.fusion(ORIG, dict(COPIE, collection="tabouret-de-bar-noir", titre="Tabouret de bar noir en velours"))
    assert f["alts"] == ORIG["alts"] and f["handle"] == "tabouret-de-bar-noir-en-velours"


def test_handle_sans_accents_ni_ponctuation():
    assert c.handle_depuis_titre("Chaise de bar pliante noire, 77 cm à dossier") == "chaise-de-bar-pliante-noire-77-cm-a-dossier"
    assert c.handle_depuis_titre("Tabouret de bar blanc et bois, 75,5 cm") == "tabouret-de-bar-blanc-et-bois-75-5-cm"


def test_une_copie_non_conforme_n_est_pas_envoyee(monkeypatch):
    import pytest
    monkeypatch.setattr(c, "erreurs_copie", lambda slug: ["mots : 150 (220 à 500)"])
    with pytest.raises(ValueError, match="mots : 150"):
        c.pousser_copie("chaise-velours-noire")


def test_original_perd_le_tag_de_la_collection_de_sa_copie():
    assert c.tags_original(ORIG["tags"], ["chaise-de-bar-noire"]) == ["tabouret-de-bar-velours", "tabouret-de-bar-noir"]
