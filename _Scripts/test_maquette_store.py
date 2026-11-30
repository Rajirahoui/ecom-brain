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


# ---------- mode toile : canvas.json v3 (spec maquette vivante § 5.1) ----------
import json  # noqa: E402

PROPRE = '<!doctype html><html><body><x-dc><h1>Le plaid qui reste sur le canapé</h1></x-dc></body></html>'


def _toile(planches: dict[str, int], ecrire: set[str] | None = None) -> Path:
    d = Path(tempfile.mkdtemp())
    boards = {f: {"x": 0, "y": 0, "w": w, "h": 900, "title": f.removesuffix(".dc.html")} for f, w in planches.items()}
    (d / "canvas.json").write_text(json.dumps({"v": 3, "boards": boards, "order": list(planches), "notes": {}}), encoding="utf-8")
    for f in planches if ecrire is None else ecrire:
        (d / f).write_text(PROPRE, encoding="utf-8")
    return d


def _completes(extra: dict[str, int] | None = None) -> dict[str, int]:
    p = {f: 1440 for f in m.REQUISES_ORDINATEUR}
    p.update({f: 390 for f in m.REQUISES_TELEPHONE})
    p.update({f: 1440 for f in m.REQUISES_AUTRES})
    p.update(extra or {})
    return p


def test_toile_planches_dans_l_ordre_du_canvas():
    d = _toile(_completes({"Faq.dc.html": 1440}))
    assert m.planches(d)[-1] == ("Faq.dc.html", 1440)
    assert len(m.planches(d)) == len(_completes()) + 1


def test_toile_complete_et_propre_sans_faute():
    assert m.verifier(_toile(_completes({"Livraison.dc.html": 1440}))) == []


def test_toile_planche_listee_mais_absente():
    p = _completes({"Faq.dc.html": 1440})
    d = _toile(p, ecrire=set(p) - {"Faq.dc.html"})
    assert "Faq.dc.html: planche absente" in m.verifier(d)


def test_toile_groupes_minimum_exiges():
    p = _completes()
    del p["TiroirPanier.dc.html"]
    del p["ProduitMobile.dc.html"]
    sortie = m.verifier(_toile(p))
    assert "TiroirPanier.dc.html: planche requise absente du canvas" in sortie
    assert "ProduitMobile.dc.html: planche requise absente du canvas" in sortie


def test_toile_plafond_de_60_planches():
    extra = {f"Page{i}.dc.html": 1440 for i in range(61 - len(_completes()))}
    assert "canvas.json: 61 planches, 60 au plus" in m.verifier(_toile(_completes(extra)))


def test_toile_fautes_de_texte_par_planche():
    d = _toile(_completes())
    (d / "Cgv.dc.html").write_text("<x-dc><p>Plus que 3 en stock — vite</p></x-dc>", encoding="utf-8")
    assert any(l.startswith("Cgv.dc.html:") for l in m.verifier(d))


def test_toile_canvas_illisible():
    d = Path(tempfile.mkdtemp())
    (d / "canvas.json").write_text("{pas du json", encoding="utf-8")
    assert m.verifier(d) == ["canvas.json: illisible"]


def test_cibles_de_capture_toile_et_noms_historiques():
    cibles = m.cibles_capture(_toile(_completes({"Faq.dc.html": 1440})))
    noms = {nom for _, _, nom in cibles}
    assert ("Faq.dc.html", 1440, "Faq.webp") in cibles
    assert ("ProduitMobile.dc.html", 390, "ProduitMobile.webp") in cibles
    assert {"accueil-ordinateur.webp", "panier-telephone.webp"} <= noms  # la carte de l'Assistant garde ses 10 captures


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
