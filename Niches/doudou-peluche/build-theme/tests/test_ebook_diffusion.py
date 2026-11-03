"""Circuit de diffusion du guide : page noindex et deux blocs e-mail, rien de pousse."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ebook"))

import diffusion  # noqa: E402


def test_les_deux_gabarits_existent():
    assert set(diffusion.GABARITS) == {"commande", "expedition"}


def test_le_bloc_est_conditionne_au_type_peluche():
    for g in diffusion.GABARITS:
        bloc = diffusion.bloc_email(g)
        assert "Peluche" in bloc, g
        assert "product.type" in bloc, g


def test_les_deux_blocs_pointent_le_lien_stable_pas_le_cdn():
    for g in diffusion.GABARITS:
        bloc = diffusion.bloc_email(g)
        assert "calinuage.com/guide-pdf" in bloc, g
        assert "cdn.shopify.com" not in bloc, g


def test_chaque_bloc_porte_ses_deux_marqueurs():
    for g in diffusion.GABARITS:
        bloc = diffusion.bloc_email(g)
        assert diffusion.DEBUT in bloc and diffusion.FIN in bloc, g


def test_chaque_gabarit_boucle_sur_sa_propre_variable():
    """« Confirmation d'expedition » n'expose pas subtotal_line_items : le bloc
    resterait invisible en silence."""
    assert "subtotal_line_items" in diffusion.bloc_email("commande")
    expedition = diffusion.bloc_email("expedition")
    assert "fulfillment.fulfillment_line_items" in expedition
    assert "subtotal_line_items" not in expedition


def test_chaque_gabarit_dit_ou_le_coller():
    for g in diffusion.GABARITS:
        assert diffusion.ou_coller(g), g


FAUX_APERCU = "https://cdn.shopify.com/s/files/1/0/guide-apercu.png?v=1"


def test_la_page_est_du_html_simple():
    """Shopify rend page.content tel quel : un filtre Liquid y resterait du texte visible."""
    page = diffusion.page_html(FAUX_APERCU)
    assert "{{" not in page and "{%" not in page


def test_la_page_montre_l_apercu_qu_on_lui_donne():
    page = diffusion.page_html(FAUX_APERCU)
    assert FAUX_APERCU in page


def test_le_noindex_de_la_page_est_pose_dans_le_head():
    """Un <meta robots> ecrit dans le corps d'une page n'est pas lu : il vit dans cl-meta."""
    meta = (Path(__file__).resolve().parents[1] / "theme" / "snippets" / "cl-meta.liquid").read_text()
    bloc = meta[meta.index("guide-7-premiers-jours"):]
    assert "noindex" in bloc[:200]


def test_la_page_ne_promet_ni_prix_ni_delai():
    page = diffusion.page_html(FAUX_APERCU)
    for interdit in ("\u20ac", "jours ouvr\u00e9s", "sous 48", "livraison en"):
        assert interdit not in page, interdit


def test_la_page_porte_le_lien_de_telechargement_et_le_contact():
    page = diffusion.page_html(FAUX_APERCU)
    assert "/guide-pdf" in page
    assert "contact@calinuage.com" in page


def test_la_page_passe_le_gate_de_copy():
    import gate_ebook
    faux = [{"cle": "page-guide", "chapeau": diffusion.texte_page()}]
    assert gate_ebook.controler(faux * 12, hors_ligne=True) == []


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
