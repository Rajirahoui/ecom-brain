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
        assert diffusion.LIEN_PDF in bloc, g
        assert "cdn.shopify.com" not in bloc, g


def test_le_lien_du_pdf_n_est_pas_devinable():
    """Le guide est reserve aux clientes : /guide-pdf se tapait a la main (Raji, 03/11)."""
    assert diffusion.CHEMIN_PDF != "/guide-pdf"
    jeton = diffusion.CHEMIN_PDF.rsplit("-", 1)[-1]
    assert len(jeton) >= 12 and jeton.isalnum(), diffusion.CHEMIN_PDF


def test_la_page_ne_donne_pas_le_pdf():
    """Seuls les deux e-mails portent le lien. La page le presente, elle ne le sert pas."""
    page = diffusion.page_html(FAUX_APERCU)
    assert diffusion.CHEMIN_PDF not in page
    assert ".pdf" not in page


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


def test_le_bon_ne_part_qu_a_partir_de_deux_peluches():
    """Raji, 07/12 : guide dès 1 peluche, bon de 5 € dès 2. Le code ne s'écrit que sous la condition."""
    for g in diffusion.GABARITS:
        bloc = diffusion.bloc_email(g)
        assert "plus: line.quantity" in bloc, g
        condition = bloc.index("{% if cl_peluches >= 2 %}")
        assert condition < bloc.index(diffusion.CODE_BON) < bloc.index("{% endif %}", condition), g
        assert bloc.count(diffusion.CODE_BON) == 1, g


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


def test_la_page_dit_comment_recevoir_le_guide_et_donne_le_contact():
    page = diffusion.page_html(FAUX_APERCU)
    assert "e-mail" in page and "commande" in page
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
