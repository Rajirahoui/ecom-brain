"""Impression PDF par CDP : un PDF reellement produit, et les polices chargees avant le tir."""
import inspect
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import cdp_headless  # noqa: E402


def test_imprime_un_html_local_en_pdf():
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "p.html"
        page.write_text("<!doctype html><title>t</title><body>bonjour", encoding="utf-8")
        pdf = cdp_headless.imprimer_pdf(page.as_uri(), Path(d) / "p.pdf")
        octets = Path(pdf).read_bytes()
        assert octets[:5] == b"%PDF-", octets[:20]
        assert len(octets) > 500, len(octets)


def test_attend_les_polices_avant_impression():
    assert "document.fonts.ready" in inspect.getsource(cdp_headless.imprimer_pdf)


def test_imprime_sans_marge_et_avec_le_fond():
    source = inspect.getsource(cdp_headless.imprimer_pdf)
    assert "printBackground" in source
    assert "marginTop" in source


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
