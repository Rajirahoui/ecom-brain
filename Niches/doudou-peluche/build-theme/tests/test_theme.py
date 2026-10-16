"""Contrôles statiques du thème Calinuage (auto-runner : python3 tests/test_theme.py)."""
import re
import subprocess
import sys
from pathlib import Path

THEME = Path(__file__).resolve().parents[1] / "theme"
OBLIGATOIRES = ["layout/theme.liquid", "layout/password.liquid", "config/settings_schema.json",
                "locales/fr.default.json", "templates/index.json", "templates/gift_card.liquid"]


def fichiers_theme():
    return [p for p in THEME.rglob("*") if p.is_file() and p.suffix in {".liquid", ".json", ".css", ".js"}]


def test_fichiers_obligatoires():
    manquants = [f for f in OBLIGATOIRES if not (THEME / f).exists()]
    assert manquants == [], manquants


def test_zero_tiret_cadratin():
    fautifs = [str(p.relative_to(THEME)) for p in fichiers_theme() if "—" in p.read_text()]
    assert fautifs == [], fautifs


def test_pas_de_google_fonts():
    fautifs = [str(p.relative_to(THEME)) for p in fichiers_theme() if "fonts.googleapis" in p.read_text()]
    assert fautifs == [], fautifs


def test_theme_check_sans_erreur():
    r = subprocess.run(["shopify", "theme", "check", "--path", str(THEME), "--output", "json",
                        "--fail-level", "error"], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]


def test_menus_rendus_sans_condition_js():
    """Les liens du menu sont dans le HTML : aucun {% if %} ne conditionne le panneau a un etat JS."""
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    tiroir = (THEME / "snippets/cl-tiroir-menu.liquid").read_text()
    for s in (mega, tiroir):
        assert "for link in" in s and "link.url" in s
    assert 'hidden' not in mega.split("for link in")[0], "le panneau ne doit pas porter l'attribut hidden"

def test_titres_de_colonnes_en_p():
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    assert not re.search(r"<h[1-6]", mega)

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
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
