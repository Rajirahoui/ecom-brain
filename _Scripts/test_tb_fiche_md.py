import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import tb_fiche_md as fm  # noqa: E402

FICHE = {"titre": "T", "slug": "s", "temu": "123", "carrousel": "c-v1", "handle": "h", "seo_titre": "S",
         "seo_description": "D", "tags": ["t"], "prix_fournisseur": 50.0, "prix_provisoire": 129.9,
         "puces": ["A| b"], "caracteristiques": ["L|V"], "faq": ["Q|R"], "alts": ["a"], "description_html": "<p>x</p>"}


def test_a_valider_propre_au_produit_ajoute_a_la_liste_commune():
    f = dict(FICHE, a_valider=["Vendu par 4 seulement chez le fournisseur.", "Pivot annoncé, non validé par Raji."])
    md = fm.rendre(f)
    bloc = md.split("## À valider avant la mise en ligne")[1]
    assert "- [ ] Prix réel (étape 3)." in bloc
    assert "- [ ] Vendu par 4 seulement chez le fournisseur." in bloc
    assert "- [ ] Pivot annoncé, non validé par Raji." in bloc


def test_sans_a_valider_la_liste_commune_reste_seule():
    bloc = fm.rendre(FICHE).split("## À valider avant la mise en ligne")[1]
    assert bloc.count("- [ ]") == 4


def test_prix_annonce_le_bon_conditionnement():
    assert "le lot de 4" in fm.rendre(dict(FICHE, lot=4))
    assert "l'unité" in fm.rendre(dict(FICHE, lot=1))
    assert "le lot de 2" in fm.rendre(FICHE)
