"""Gate des articles natifs DE, NL, EN-AU (auto-runner : python3 tests/test_articles_langues.py)."""
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI / "outils"))
import gate_articles as g


def _refus(html, langue):
    r = []
    g.controler_corps(html, r, "long", langue)
    return " | ".join(r)


def test_chemins_par_langue():
    assert g.chemins("fr") == (ICI / "articles" / "manifeste.json", ICI / "articles")
    assert g.chemins("de") == (ICI / "articles" / "de" / "manifeste.json", ICI / "articles" / "de")


def test_allemand_refuse_age_certificat_prix_et_part():
    r = _refus("<p>Ab Geburt geeignet, mit Zertifikat, für 29,90 € und 40 % der Eltern.</p>", "de")
    for attendu in ["ab geburt", "zertifikat", "29,90 €", "40 %"]:
        assert attendu in r.lower(), (attendu, r)


def test_allemand_refuse_h2_paa_francais():
    html = "<h2>Les questions que Google pose</h2><h3>a</h3><p>x</p><h3>b</h3><p>y</p>"
    assert "Die Fragen, die Google stellt" in _refus(html, "de")


def test_allemand_refuse_duree_chiffree():
    assert "6 Monate" in _refus("<p>Nach 6 Monate schläft es durch.</p>", "de")


def test_anglais_refuse_age_et_dollars():
    r = _refus("<p>Safe from birth, only $49 or 49 AUD.</p>", "en")
    assert "from birth" in r and "$49" in r and "49 AUD" in r, r


def test_aucun_lien_externe_hors_francais():
    assert "lien externe" in _refus('<p><a href="https://www.ameli.fr/x">x</a></p>', "nl")


def test_francais_inchange():
    r = _refus("<p>Ab Geburt, 40 % des parents, 29,90 euros.</p>", "fr")
    assert "ab geburt" not in r.lower() and "40 %" not in r and "29,90" not in r, r


def test_negatif_francais_reste_vert():
    p = subprocess.run([sys.executable, str(ICI / "outils" / "gate_articles.py"), "--negatif"],
                       capture_output=True, text=True)
    assert p.returncode == 0, p.stdout[-500:]


if __name__ == "__main__":
    tests = [v for k, v in dict(globals()).items() if k.startswith("test_")]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
