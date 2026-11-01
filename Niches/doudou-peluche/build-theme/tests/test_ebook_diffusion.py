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


def test_l_apercu_de_la_page_existe_dans_le_theme():
    """La page reference un asset ; s'il manque, l'image est cassee le jour du push."""
    import re
    page = diffusion.page_liquid()
    nom = re.search(r"'([^']+\.png)' \| asset_url", page).group(1)
    assert (diffusion.THEME_ASSETS / nom).exists(), nom


def test_la_page_est_en_noindex():
    page = diffusion.page_liquid()
    assert 'name="robots"' in page and "noindex" in page


def test_la_page_ne_promet_ni_prix_ni_delai():
    page = diffusion.page_liquid()
    for interdit in ("€", "jours ouvrés", "sous 48", "livraison en"):
        assert interdit not in page, interdit


def test_la_page_porte_le_lien_de_telechargement_et_le_contact():
    page = diffusion.page_liquid()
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
