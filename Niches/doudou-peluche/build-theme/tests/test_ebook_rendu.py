"""Rendu HTML A4 du guide : 12 pages, tokens Calinuage, polices locales."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ebook"))

import contenu  # noqa: E402
import rendu  # noqa: E402


def test_douze_sections_page():
    assert rendu.html(contenu.PAGES, None).count('class="page') == 12


def test_aucune_police_distante():
    out = rendu.html(contenu.PAGES, None)
    assert "fonts.googleapis" not in out and "fonts.gstatic" not in out


def test_les_polices_sont_inlinees():
    out = rendu.html(contenu.PAGES, None)
    assert "@font-face" in out and "data:font/woff2;base64," in out


def test_les_tokens_de_marque_sont_la():
    out = rendu.html(contenu.PAGES, None)
    for jeton in ("#FBF8F2", "#273444", "#3D6A8E", "#E3DDD2"):
        assert jeton in out, jeton


def test_image_absente_ne_casse_pas_le_rendu():
    out = rendu.html(contenu.PAGES, {})
    assert "<img" not in out
    assert out.count('class="page') == 12


def test_une_image_fournie_est_inlinee():
    faux = {"couverture": Path(__file__).resolve().parents[2] / "visuels" / "ambiance" / "cal-chambre.jpg"}
    out = rendu.html(contenu.PAGES, faux)
    assert "data:image/jpeg;base64," in out


def test_aucune_classe_de_bloc_ne_porte_le_nom_d_un_type_de_page():
    """La section porte son type en classe : un bloc interne du meme nom stylerait
    aussi l'entete et le pied. Vu le 01/11 : .memo span repeignait le folio en 28 px."""
    out = rendu.html(contenu.PAGES, None)
    for t in {p["type"] for p in contenu.PAGES}:
        assert f'<div class="{t}"' not in out, t


def test_le_pied_numerote_les_douze_pages():
    out = rendu.html(contenu.PAGES, None)
    assert "01 / 12" in out and "12 / 12" in out


def test_le_texte_du_contenu_est_rendu():
    out = rendu.html(contenu.PAGES, None)
    assert "Les 7" in out
    assert "contact@calinuage.com" in out
    assert "ameli.fr" in out


def test_la_regle_page_fixe_le_format_a4():
    out = rendu.html(contenu.PAGES, None)
    assert "@page" in out and "794px" in out and "1123px" in out


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
