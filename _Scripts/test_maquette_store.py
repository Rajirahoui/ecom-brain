#!/usr/bin/env python3
"""Tests de _Scripts/maquette_store.py (verifier + capturer).

Lancer : python3 _Scripts/test_maquette_store.py
"""

import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import maquette_store as m  # noqa: E402

SCRIPT = Path(m.__file__)


def test_fautes_detectees():
    assert "cadratin" in m.fautes("Livraison rapide — en 7 jours")
    assert "avis ou note chiffrée" in m.fautes("4,8/5 sur 312 avis")
    assert "fausse rareté" in m.fautes("Plus que 3 en stock")
    assert "fausse urgence" in m.fautes("L'offre se termine dans 02:59")
    assert "texte provisoire" in m.fautes("Lorem ipsum")
    assert "texte provisoire" in m.fautes("[PRIX]")
    assert "texte provisoire" in m.fautes("[AVANTAGE PRINCIPAL]")
    assert m.fautes("[a] [Livraison] {{r.title}}") == []
    assert "formule bannie" in m.fautes("Ce que nous ne savons pas encore")


def test_apostrophe_courbe():
    assert "formule bannie" in m.fautes("Ce qu\u2019il a")
    assert "fausse rareté" in m.fautes("il n\u2019en reste que 2")


def test_heure_n_est_pas_un_compte_a_rebours():
    assert m.fautes("livré avant 14:00") == []
    assert "fausse urgence" in m.fautes("se termine dans 02:59")
    assert "fausse urgence" in m.fautes("00:12:30")


def test_fautes_rendu():
    assert m.fautes_rendu("accueil-telephone", "Plus que 3") == ["accueil-telephone: fausse rareté"]


def test_liaison_non_resolue_seulement_au_rendu():
    assert m.fautes("{{r.title}}") == []
    assert m.fautes_rendu("accueil-telephone", "{{prix}}") == ["accueil-telephone: texte provisoire"]
    assert m.fautes_rendu("accueil-telephone", "Plaid") == []


def test_verifier_accepte_les_liaisons():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "Accueil.dc.html").write_text("<p>{{r.title}}</p><p>[PRIX]</p>")
        r = m.verifier(Path(d))
        assert sum("Accueil.dc.html:1: texte provisoire" in x for x in r) == 1  # le seul [PRIX]


def test_capturer_bloque_sur_faute_statique():
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as s:
        for p in ("Accueil", "Collection", "Produit", "Panier", "Contenu"):
            (Path(d) / f"{p}.dc.html").write_text("<p>Bon — texte</p>")
        manques, rendues = m.capturer(Path(d), Path(s))
        assert any("cadratin" in x for x in rendues)
        assert list(Path(s).iterdir()) == []


def test_texte_propre():
    assert m.fautes("Plaid en laine, livré en 12 jours") == []


def test_nom_capture():
    assert m.nom_capture("produit", "telephone") == "produit-telephone.webp"


def test_pages_attendues():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "Accueil.dc.html").write_text("x")
        p = m.pages_attendues(Path(d))
        assert p["accueil"] == (Path(d) / "Accueil.dc.html", None)
        for k in ("collection", "produit", "panier", "contenu"):
            assert p[k] == (None, None)


def test_verifier_page_absente_et_ligne():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "Accueil.dc.html").write_text(
            "<html><style>a{}</style>\n<p>Bon — texte</p><script>x='{{y}}'</script>")
        r = subprocess.run([sys.executable, str(SCRIPT), "verifier", d],
                           capture_output=True, text=True)
        assert r.returncode == 1
        assert "Panier.dc.html: page absente" in r.stdout
        assert "Accueil.dc.html:2: cadratin" in r.stdout
        assert "provisoire" not in r.stdout


if __name__ == "__main__":  # pytest n'est pas installé dans ce vault : runner minimal
    echecs = 0
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_") and callable(f):
            try:
                f()
                print(f"  ok   {nom}")
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print(f"  FAIL {nom} {e!r}")
    sys.exit(1 if echecs else 0)
