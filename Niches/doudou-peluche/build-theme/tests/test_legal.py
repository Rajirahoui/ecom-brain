import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
from verif_legal import controler_page, liens_footer  # noqa: E402

PROPRE = "<main><p>Écrivez à contact@calinuage.com, retours sous 30 jours.</p></main>"


def test_page_propre():
    assert controler_page("/pages/cgv", PROPRE) == [], controler_page("/pages/cgv", PROPRE)


def test_refuse_chateliers():
    assert controler_page("/pages/cgv", "<p>Chateliers</p>")


def test_refuse_tiret_cadratin():
    assert controler_page("/pages/cgv", "<p>doux — tendre</p>")


def test_refuse_ancien_delai_de_retour():
    assert controler_page("/", "<span>Livraison offerte · Retours sous 14 jours</span>")
    assert controler_page("/", "<p>Vous avez 14 jours pour changer d'avis.</p>")


def test_refuse_gmail_boutique():
    assert controler_page("/pages/contact", "<a>loris09890@gmail.com</a>")


def test_ignore_les_scripts_shopify():
    # le JSON des pixels Shopify n'est pas du texte client
    assert controler_page("/", "<script>var x = 'Chateliers';</script>" + PROPRE) == []


def test_liens_footer():
    html = '<a href="/hors">x</a><footer style="a"><a href="/pages/cgv">CGV</a><a href="/pages/plan-du-site">Plan</a></footer>'
    assert liens_footer(html) == ["/pages/cgv", "/pages/plan-du-site"]


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, e)
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
