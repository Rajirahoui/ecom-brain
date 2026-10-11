import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from economie import coefficient, coffret


def test_coefficient_franchise_tva():
    # franchise en base (293 B) : le prix affiché est l'encaissé
    assert coefficient(36.0, 10.0) == 3.6


def test_coffret_sous_100_refuse():
    r = coffret([{"prix": 39.0, "cout": 9.0}, {"prix": 29.0, "cout": 7.0}])
    assert r["prix"] == 68.0 and r["panier_ok"] is False


def test_coffret_au_dessus_de_100():
    r = coffret([{"prix": 49.0, "cout": 11.0}, {"prix": 45.0, "cout": 10.0}, {"prix": 12.0, "cout": 1.5}])
    assert r["prix"] == 106.0 and r["panier_ok"] is True
    assert round(r["coefficient"], 2) == round(106.0 / 22.5, 2)


def test_coffret_cout_nul_ne_plante_pas():
    r = coffret([{"prix": 100.0, "cout": 0.0}])
    assert r["coefficient"] == 0.0 and r["panier_ok"] is True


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
