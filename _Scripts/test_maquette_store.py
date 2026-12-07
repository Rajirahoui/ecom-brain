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

VARS = "".join(f"--cx-{v}:{x};" for v, x in [("fond", "#fafafa"), ("texte", "#1d1d1f"), ("bouton", "#1d1d1f"), ("accent", "#128042"), ("police-titre", '"Lora", serif'), ("police-texte", '"DM Sans", sans-serif'), ("rayon", "8px")])
UTILISE = "body{background:var(--cx-fond);color:var(--cx-texte);font-family:var(--cx-police-texte)}h1{font-family:var(--cx-police-titre)}a{background:var(--cx-bouton);border-radius:var(--cx-rayon)}i{color:var(--cx-accent)}"
ENTETE = f'<helmet><style>:root{{{VARS}}}{UTILISE}</style></helmet>'
PROPRE = f'<!doctype html><html><body><x-dc>{ENTETE}<section data-section="hero" data-section-nom="Hero"><h1>Le plaid qui reste sur le canapé</h1></section></x-dc></body></html>'


def _page(html: str) -> str:
    """Une planche au contrat (variables, une section) autour du corps donné, sauf si elle le porte déjà."""
    return html if "data-section" in html else html.replace("<x-dc>", f'<x-dc>{ENTETE}<section data-section="hero" data-section-nom="Hero">').replace("</x-dc>", "</section></x-dc>")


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


def _releve(textes: list[str], marque: str | None = "Zoluxia") -> Path:
    r = Path(tempfile.mkdtemp()) / "teardown" / "zolux.fr" / "2026-11-30"
    r.mkdir(parents=True)
    (r / "textes.json").write_text(json.dumps({"accueil": [{"section": "hero", "texte": t, "date": "2026-11-30"} for t in textes]}), encoding="utf-8")
    (r / "sections.json").write_text(json.dumps({"marque": marque, "pages": {}}), encoding="utf-8")
    return r


def _calque(planche: str, html: str, releve: Path) -> list[str]:
    d = _toile(_completes())
    (d / planche).write_text(_page(html), encoding="utf-8")
    return m.verifier(d, calque=releve)


def test_calque_huit_mots_identiques_a_textes_json():
    r = _releve(["Le plaid le plus doux de France, tissé pour durer des années"])
    sortie = _calque("Accueil.dc.html", "<x-dc><h1>Notre PLAID : le plus doux de France ; tissé pour durer des années !</h1></x-dc>", r)
    assert any(l.startswith("Accueil.dc.html:") and "8 mots repris du concurrent" in l for l in sortie), sortie
    assert _calque("Accueil.dc.html", "<x-dc><h1>Le plus doux de France tissé pour vous</h1></x-dc>", r) == []


def test_calque_reference_a_teardown():
    r = _releve([])
    sortie = _calque("Produit.dc.html", '<x-dc><img src="../../teardown/zolux.fr/2026-11-30/accueil-390.webp" alt=""></x-dc>', r)
    assert "Produit.dc.html: référence à un fichier de teardown/" in sortie


def test_calque_nom_ou_domaine_du_concurrent():
    r = _releve([])
    assert "Accueil.dc.html: nom ou domaine du concurrent (Zoluxia)" in _calque("Accueil.dc.html", "<x-dc><p>Plus doux que chez ZOLUXIA</p></x-dc>", r)
    assert "Accueil.dc.html: nom ou domaine du concurrent (zolux.fr)" in _calque("Accueil.dc.html", '<x-dc><a href="https://zolux.fr">voir</a></x-dc>', r)


def test_calque_note_avis_compteur_sans_source():
    sortie = _calque("Produit.dc.html", "<x-dc><p>4,8/5 sur 312 avis</p></x-dc>", _releve([]))
    assert any(l.startswith("Produit.dc.html:") and "avis ou note chiffrée" in l for l in sortie)


def test_calque_releve_illisible():
    r = _releve([])
    (r / "textes.json").unlink()
    assert "textes.json: relevé illisible ou absent, contrôle de calque impossible" in _calque("Accueil.dc.html", PROPRE, r)


def test_calque_texte_des_scripts_et_attributs():
    r = _releve(["Le plaid le plus doux de France, tissé pour durer des années"])
    html = '<x-dc><script type="text/x-dc">const t = "le plus doux de France, tissé pour durer des années";</script><div aria-label="Zoluxia"></div></x-dc>'
    sortie = _calque("Accueil.dc.html", html, r)
    assert any("8 mots repris du concurrent" in l for l in sortie), sortie
    assert "Accueil.dc.html: nom ou domaine du concurrent (Zoluxia)" in sortie


def test_calque_releve_vide():
    assert "textes.json: relevé vide, contrôle de calque impossible" in _calque("Accueil.dc.html", PROPRE, _releve([]))


def test_calque_promesse_citee_dans_sections_json():
    r = _releve(["Un autre texte du relevé, sans rapport avec la promesse de la page"])
    (r / "sections.json").write_text(json.dumps({"marque": "Zoluxia", "pages": {"accueil": [{"promesse": "Le seul plaid qui garde la chaleur toute la nuit"}]}}), encoding="utf-8")
    sortie = _calque("Accueil.dc.html", "<x-dc><p>Le seul plaid qui garde la chaleur toute la nuit</p></x-dc>", r)
    assert any("8 mots repris du concurrent" in l for l in sortie), sortie


def test_theme_huit_mots_du_concurrent():
    t = _theme()
    (t / "sections" / "hero.liquid").write_text("<h1>le plus doux de France, tissé pour durer des années</h1>", encoding="utf-8")
    sortie = m.verifier_theme(t, _releve(["Le plaid le plus doux de France, tissé pour durer des années"]))
    assert any(l.startswith("sections/hero.liquid: 8 mots repris du concurrent") for l in sortie), sortie


def test_calque_en_ligne_de_commande():
    r = _releve(["Le plaid le plus doux de France, tissé pour durer des années"])
    d = _toile(_completes())
    (d / "Accueil.dc.html").write_text("<x-dc><p>le plus doux de France tissé pour durer des années</p></x-dc>", encoding="utf-8")
    p = subprocess.run([sys.executable, str(SCRIPT), "verifier", str(d), "--calque", str(r)], capture_output=True, text=True)
    assert p.returncode == 1 and "8 mots repris du concurrent" in p.stdout


def _theme() -> Path:
    t = Path(tempfile.mkdtemp())
    (t / "sections").mkdir()
    (t / "assets").mkdir()
    (t / "sections" / "hero.liquid").write_text("<h1>{{ section.settings.titre }}</h1>", encoding="utf-8")
    (t / "assets" / "plaid.webp").write_bytes(b"RIFF0000WEBPnotre")
    return t


def test_theme_propre_sans_refus():
    assert m.verifier_theme(_theme(), _releve([])) == []


def test_theme_refuse_teardown():
    r = _releve([])
    (r / "accueil-390.webp").write_bytes(b"RIFF0000WEBPconcurrent")
    t = _theme()
    (t / "assets" / "teardown-accueil.webp").write_bytes(b"x")
    (t / "sections" / "avis.liquid").write_text('<img src="teardown/z.webp">', encoding="utf-8")
    (t / "assets" / "copie.webp").write_bytes(b"RIFF0000WEBPconcurrent")
    sortie = m.verifier_theme(t, r)
    assert "assets/teardown-accueil.webp: fichier de teardown dans le thème" in sortie
    assert "sections/avis.liquid: référence à teardown/" in sortie
    assert "assets/copie.webp: capture du concurrent (accueil-390.webp)" in sortie


def test_theme_refuse_nom_ou_domaine_du_concurrent():
    t = _theme()
    (t / "sections" / "pied.liquid").write_text("<p>Inspiré de Zoluxia</p>", encoding="utf-8")
    assert "sections/pied.liquid: nom ou domaine du concurrent (Zoluxia)" in m.verifier_theme(t, _releve([]))


def test_theme_en_ligne_de_commande():
    t = _theme()
    (t / "assets" / "teardown.webp").write_bytes(b"x")
    p = subprocess.run([sys.executable, str(SCRIPT), "verifier-theme", str(t), "--calque", str(_releve([]))], capture_output=True, text=True)
    assert p.returncode == 1 and "fichier de teardown dans le thème" in p.stdout


SANS_SECTION = PROPRE.replace(' data-section="hero" data-section-nom="Hero"', "")


def test_contrat_sections_absentes_sur_une_page_requise():
    assert m.fautes_contrat("Accueil.dc.html", SANS_SECTION, True) == ["Accueil.dc.html: aucune section repérée (data-section)"]


def test_contrat_sections_non_exigees_ailleurs():
    assert m.fautes_contrat("Cgv.dc.html", SANS_SECTION, False) == []


def test_contrat_id_refuse_double_sans_nom_imbrique():
    html = PROPRE.replace('<section data-section="hero" data-section-nom="Hero">', '<section data-section="Hé ro" data-section-nom="X"></section><section data-section="a" data-section-nom="A"></section><section data-section="a"><div data-section="b" data-section-nom="B"></div></section><section>')
    f = m.fautes_contrat("Accueil.dc.html", html, True)
    assert "Accueil.dc.html: data-section « Hé ro » refusé" in f
    assert "Accueil.dc.html: data-section « a » en double" in f
    assert "Accueil.dc.html: section « a » sans data-section-nom" in f
    assert "Accueil.dc.html: section « b » dans une autre section" in f


def test_contrat_variables():
    html = PROPRE.replace("--cx-accent:#128042;", "").replace("i{color:var(--cx-accent)}", "").replace("border-radius:var(--cx-rayon)", "")
    assert m.fautes_contrat("Accueil.dc.html", html, True) == ["Accueil.dc.html: variable --cx-accent absente de :root", "Accueil.dc.html: variable --cx-rayon déclarée mais jamais utilisée"]


def test_contrat_mobile_exempte():
    assert m.fautes_contrat("AccueilMobile.dc.html", '<x-dc><dc-import name="Accueil"></dc-import></x-dc>', False) == []


def test_toile_page_requise_sans_contrat():
    p = _completes()
    d = _toile(p)
    (d / "Produit.dc.html").write_text(SANS_SECTION, encoding="utf-8")
    assert m.verifier(d) == ["Produit.dc.html: aucune section repérée (data-section)"]


def test_variantes_toile_de_trois():
    d = _toile({"A.dc.html": 1440, "B.dc.html": 1440, "C.dc.html": 1440})
    assert m.verifier(d, variantes="hero") == []
    assert "B.dc.html: une seule section « coffrets » attendue" in m.verifier(d, variantes="coffrets")


def test_variantes_planche_en_trop_ou_manquante():
    d = _toile({"A.dc.html": 1440, "B.dc.html": 1440, "D.dc.html": 1440})
    f = m.verifier(d, variantes="hero")
    assert "C.dc.html: variante absente du canvas" in f
    assert "D.dc.html: seules A, B et C sont permises" in f


def test_variantes_en_ligne_de_commande():
    d = _toile({"A.dc.html": 1440, "B.dc.html": 1440, "C.dc.html": 1440})
    p = subprocess.run([sys.executable, str(SCRIPT), "verifier", str(d), "--variantes", "hero"], capture_output=True, text=True)
    assert p.returncode == 0, p.stdout


def _S(ident: str, **k) -> dict:
    return {"id": ident, "nom": ident.upper(), "role": "accroche", "angle": "a", "promesse": "p", "mecanique": "m", **k}


def _sections_json(contenu) -> Path:
    d = Path(tempfile.mkdtemp())
    if contenu is not None:
        (d / "sections.json").write_text(__import__("json").dumps(contenu), encoding="utf-8")
    return d


def test_releve_valide():
    d = _sections_json({"marque": "Zolux", "pages": {"accueil": [_S("hero"), _S("avis-clients", role="avis")], "panier": [_S("recap", role="offre", angle="")]}})
    assert m.verifier_releve(d) == []


FAUTES_RELEVE = [
    (None, "sections.json absent"),
    ({"marque": "Z", "pages": [[]]}, "pages doit être un objet"),
    ({"marque": "", "pages": {"accueil": [_S("hero")]}}, "marque absente"),
    ({"marque": "Z", "pages": {}}, "aucune page"),
    ({"marque": "Z", "pages": {"blog": [_S("hero")]}}, "page inconnue « blog »"),
    ({"marque": "Z", "pages": {"accueil": [_S("hero", role="témoignages")]}}, "rôle « témoignages » hors liste"),
    ({"marque": "Z", "pages": {"accueil": [_S("Hero 1")]}}, "id « Hero 1 »"),
    ({"marque": "Z", "pages": {"accueil": [_S("hero"), _S("hero")]}}, "id « hero » en double"),
    ({"marque": "Z", "pages": {"accueil": [_S("hero", nom="x" * 61)]}}, "nom de plus de 60"),
    ({"marque": "Z", "pages": {"accueil": [_S("hero", angle="x" * 301)]}}, "angle de plus de 300"),
    ({"marque": "Z", "pages": {"accueil": [_S(f"s{i}") for i in range(41)]}}, "plus de 40 sections"),
    ({"marque": "Z", "pages": {"accueil": []}}, "aucune section"),
    ({"marque": "Z", "pages": {"accueil": [dict(_S("hero"), en_trop=1)]}}, "clés"),
]


def test_releve_fautes():
    for contenu, attendu in FAUTES_RELEVE:
        f = m.verifier_releve(_sections_json(contenu))
        assert any(attendu in x and x.startswith("sections.json: ") for x in f), (attendu, f)


def test_releve_en_ligne_de_commande():
    bon = _sections_json({"marque": "Z", "pages": {"accueil": [_S("hero")]}})
    assert subprocess.run([sys.executable, str(SCRIPT), "verifier-releve", str(bon)], capture_output=True, text=True).returncode == 0
    p = subprocess.run([sys.executable, str(SCRIPT), "verifier-releve", str(_sections_json(None))], capture_output=True, text=True)
    assert p.returncode == 1 and "sections.json absent" in p.stdout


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
