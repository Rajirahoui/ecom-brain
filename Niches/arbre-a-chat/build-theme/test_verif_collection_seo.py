# -*- coding: utf-8 -*-
"""Le harnais des pages collection, article et accueil, sur fixtures HTML."""
import sys
from pathlib import Path
from verif_collection_seo import controles_collection, controles_article, controles_accueil

F = Path(__file__).parent / "tests-fixtures"
FIX_DOUBLE = (F / "collection-double-grille.html").read_text(encoding="utf-8", errors="ignore")
FIX_CIBLE = (F / "collection-cible.html").read_text(encoding="utf-8")
FIX_PAGE2 = (F / "collection-cible-page2.html").read_text(encoding="utf-8")
FIX_ARTICLE_MURAUX = (F / "article-m2-muraux.html").read_text(encoding="utf-8", errors="ignore")


def _d(controles):
    return {n: ok for n, ok, _ in controles}


def test_double_grille_detectee():
    r = _d(controles_collection(FIX_DOUBLE, 17))
    assert r["grille unique"] is False
    assert r["liens produit = produits + navigation"] is False
    assert r["faqpage present et egal aux h3"] is False
    assert r["intro 150 a 200 mots sous le h1"] is False


def test_cible_passe():
    r = _d(controles_collection(FIX_CIBLE, 17))
    assert all(r.values()), r


def test_page2_noindex():
    assert ("robots noindex sur page > 1", True, "") in controles_collection(FIX_PAGE2, 17)


def test_article_ancre_exacte():
    r = _d(controles_article(FIX_ARTICLE_MURAUX, "arbres-muraux"))
    assert r["ancre exacte arbre a chat vers /collections/arbres-a-chat"] is False
    assert r["lien vers sa collection"] is True
    assert r["vignettes avec alt"] is False


def test_grille_unique_ignore_le_header_et_le_footer():
    # le header et le footer du thème portent leurs propres .ch-desk/.ch-mob : seul le <main> compte
    html = FIX_CIBLE.replace("<main>", '<header><div class="ch-mob">menu</div></header><main>').replace("</main>", '</main><footer><div class="ch-mob">pied</div></footer>')
    assert _d(controles_collection(html, 17))["grille unique"] is True


def test_accueil_ancres_vides():
    html = '<html><head><title>Arbre à chat en bois | Chateliers</title></head><body><a href="/collections/arbres-a-chat" aria-label="Arbres à chat"></a></body></html>'
    r = _d(controles_accueil(html))
    assert r["ancres overlay avec texte"] is False
    assert r["title commence par Chateliers"] is False


if __name__ == "__main__":
    import traceback
    rate = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn(); print("PASS", nom)
            except Exception:
                rate += 1; print("FAIL", nom); traceback.print_exc(limit=2)
    sys.exit(1 if rate else 0)
