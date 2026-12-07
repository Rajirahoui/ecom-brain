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


# --- Contrôles (spec Sites v2, lot 4) ---

def _version(pages: dict[str, str], nom: str = "v3") -> Path:
    """Une version complète dans un dossier v<N>, PROPRE partout sauf les planches données (passées par _page)."""
    racine = _toile(_completes())
    d = racine.parent / f"{racine.name}-x" / nom
    d.parent.mkdir()
    racine.rename(d)
    for f, html in pages.items():
        (d / f).write_text(_page(html), encoding="utf-8")
    return d


def _x(corps: str) -> str:
    return f"<!doctype html><html><body><x-dc>{corps}</x-dc></body></html>"


def test_chemin_css():
    html = "<section></section><section><p>a</p><p>b</p></section>"
    attendu = "body > x-dc:nth-of-type(1) > section:nth-of-type(2) > p:nth-of-type(2)"
    assert [e.chemin for e in m.elements(f"<body><x-dc>{html}</x-dc></body>") if e.tag == "p"][1] == attendu
    assert [e.chemin for e in m.elements(f"<x-dc>{html}</x-dc>") if e.tag == "p"][1] == attendu


def test_controler_mesure():
    d = _version({
        "Produit.dc.html": _x("<h1>Le plaid en laine du Berry</h1><p>Plus que 3 en stock</p><p>Livraison en 35 jours</p><p>Livraison en 7 à 12 jours</p>"),
        "Accueil.dc.html": _x("<h1>Le plaid qui reste sur le canapé</h1><h1>Un second titre de trop</h1><img src=\"a.webp\">"),
    })
    r, refus = m.controler(d)
    assert refus == [], refus
    assert r["version"] == 3
    p = r["portes"]
    assert [p[k]["fait"] for k in ("halal", "brand", "cro", "seo")] == [False, False, False, True]
    sec = "body > x-dc:nth-of-type(1) > section:nth-of-type(1)"
    assert p["halal"]["fautes"] == [
        {"id": "m1", "regle": "fausse rareté", "planche": "Produit.dc.html", "cible": f"{sec} > p:nth-of-type(1)", "texte": "« Plus que 3 en stock »"},
        {"id": "m2", "regle": "délai de plus de 30 jours", "planche": "Produit.dc.html", "cible": f"{sec} > p:nth-of-type(2)", "texte": "« Livraison en 35 jours »"},
    ]
    seo = {(f["planche"], f["regle"], f["texte"], f["cible"]) for f in p["seo"]["fautes"]}
    assert ("Accueil.dc.html", "un seul H1", "2 H1", f"{sec} > h1:nth-of-type(2)") in seo
    assert ("Accueil.dc.html", "alt", "Image sans texte alternatif", f"{sec} > img:nth-of-type(1)") in seo
    assert ("Collection.dc.html", "intro de collection", "Pas de texte d'introduction de 20 mots au moins", None) in seo
    assert [f["id"] for f in p["seo"]["fautes"]] == [f"m{i}" for i in range(1, len(p["seo"]["fautes"]) + 1)]
    assert p["brand"]["fautes"] == [] and p["cro"]["fautes"] == []


def test_controler_h1_et_intro():
    intro = "<p>" + " ".join(["laine"] * 20) + "</p>"
    d = _version({"Collection.dc.html": _x("<h1>Plaids</h1>" + intro), "Panier.dc.html": _x("<p>rien</p>")})
    seo = {(f["planche"], f["regle"], f["texte"]) for f in m.controler(d)[0]["portes"]["seo"]["fautes"]}
    assert ("Collection.dc.html", "longueur du H1", "H1 de 6 caractères : de 10 à 70") in seo
    assert ("Panier.dc.html", "un seul H1", "Aucun H1") in seo
    assert not any(pl == "Collection.dc.html" and r == "intro de collection" for pl, r, _ in seo)
    assert not any(pl in ("MenuOuvert.dc.html", "TiroirPanier.dc.html") and r == "un seul H1" for pl, r, _ in seo)


def _juge(**k) -> dict:
    return {"id": "j1", "regle": "bouton hors écran", "planche": "ProduitMobile.dc.html", "cible": None, "texte": "Le bouton Ajouter sort de l'écran au défilement", **k}


def test_controler_garde_le_juge():
    d = _version({})
    vieux = {"version": 3, "portes": {"halal": {"fait": True, "fautes": [{"id": "m9", "regle": "fausse urgence", "planche": "Accueil.dc.html", "cible": None, "texte": "x"}]},
                                       "brand": {"fait": False, "fautes": []}, "cro": {"fait": True, "fautes": [_juge()]}, "seo": {"fait": True, "fautes": []}}}
    (d / "controles.json").write_text(json.dumps(vieux), encoding="utf-8")
    r, refus = m.controler(d)
    assert refus == [], refus
    assert r["portes"]["cro"] == {"fait": True, "fautes": [_juge()]}
    assert r["portes"]["halal"]["fait"] is True
    assert all(f["id"] != "m9" for f in r["portes"]["halal"]["fautes"])


FAUTES_CONTROLES = [
    (_juge(planche="Absente.dc.html"), "planche"),
    (_juge(cible="div.x"), "cible"),
    (_juge(texte="x" * 301), "texte"),
    (_juge(id="x1"), "id « x1 »"),
    (None, "j1 en double"),
    (dict(_juge(), en_trop=1), "clés"),
]


def test_controler_refus():
    for faute, attendu in FAUTES_CONTROLES:
        d = _version({})
        fautes_cro = [_juge(), _juge()] if faute is None else [faute]
        (d / "controles.json").write_text(json.dumps({"version": 3, "portes": {"cro": {"fait": True, "fautes": fautes_cro}}}), encoding="utf-8")
        refus = m.controler(d)[1]
        assert any(attendu in x and x.startswith("controles.json: ") for x in refus), (attendu, refus)
    d = _version({})
    (d / "controles.json").write_text("{", encoding="utf-8")
    assert m.controler(d)[1] == ["controles.json: illisible"]


def test_controler_en_ligne_de_commande():
    d = _version({})
    p = subprocess.run([sys.executable, str(SCRIPT), "controler", str(d)], capture_output=True, text=True)
    assert p.returncode == 0 and "controles.json : " in p.stdout
    assert json.loads((d / "controles.json").read_text(encoding="utf-8"))["version"] == 3
    (d / "controles.json").write_text("{", encoding="utf-8")
    assert subprocess.run([sys.executable, str(SCRIPT), "controler", str(d)], capture_output=True, text=True).returncode == 1


def _lh(url: str, lcp: float, octets: float, erreurs: int) -> Path:
    f = Path(tempfile.mkdtemp()) / "lh.json"
    f.write_text(json.dumps({"finalDisplayedUrl": url, "audits": {"largest-contentful-paint": {"numericValue": lcp}, "total-byte-weight": {"numericValue": octets},
                                                                   "errors-in-console": {"details": {"items": [{}] * erreurs}}}}), encoding="utf-8")
    return f


def test_perf():
    A = "https://x.myshopify.com/?preview_theme_id=1"
    r = m.perf(_lh(A, 3400, 1024 * 1024, 2), _lh("https://x.myshopify.com/products/p?preview_theme_id=1", 1200, 3 * 1024 * 1024, 0), A)
    assert r["apercu"] == A and r["a_mesurer"] is None
    assert [f["id"] for f in r["fautes"]] == ["accueil-lcp", "produit-poids", "accueil-console"]
    assert r["fautes"][0] == {"id": "accueil-lcp", "regle": "LCP", "planche": "Accueil.dc.html", "cible": None, "texte": "LCP de 3,4 s sur l'aperçu téléphone : 2,5 s au plus."}
    assert r["fautes"][1]["texte"] == "Page produit de 3,0 Mo : 2 Mo au plus."
    assert r["fautes"][2]["texte"] == "2 erreurs dans la console."
    mdp = m.perf(_lh("https://x.myshopify.com/password", 900, 1000, 0), _lh(A, 900, 1000, 0), A)
    assert mdp["a_mesurer"] == "l'aperçu s'ouvre sur la page de mot de passe" and mdp["fautes"] == []
    absent = m.perf(_lh(A, 900, 1000, 0), Path(tempfile.mkdtemp()) / "rien.json", A)
    assert absent["a_mesurer"] == "rapport Lighthouse illisible (produit)" and absent["fautes"] == []


def test_perf_en_ligne_de_commande():
    A = "https://x.myshopify.com/?preview_theme_id=1"
    sortie = Path(tempfile.mkdtemp()) / "toile" / "perf.json"
    p = subprocess.run([sys.executable, str(SCRIPT), "perf", "--accueil", str(_lh(A, 900, 1000, 0)), "--produit", str(_lh(A, 900, 1000, 0)), "--apercu", A, "--sortie", str(sortie)], capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr
    assert json.loads(sortie.read_text(encoding="utf-8")) == {"apercu": A, "a_mesurer": None, "fautes": []}


def test_url_site():
    for u in ["http://calinuage.com/", "javascript:1", "//x.com/", "https://", "file:///etc/passwd", 'https://x.com/"; rm -rf /', "https://x.com/\nA", "https://x.com\n/"]:
        assert m.url_site(u) is None, u
    assert m.url_site("https://calinuage.com") == "https://calinuage.com/"
    assert m.url_site(" https://Calinuage.com/ ") == "https://calinuage.com/"


def test_est_mot_de_passe():
    assert m.est_mot_de_passe("/password") and m.est_mot_de_passe("/password/")
    assert not m.est_mot_de_passe("/") and not m.est_mot_de_passe("/products/password")


class _FauxOnglet:
    """Un onglet du Chrome du relais, sans réseau : ce que rend la navigation, puis la page qu'il affiche."""
    def __init__(self, nav, protocole="https:", statut=200):
        self.nav, self.lu, self.ferme = nav, {"location.protocol": protocole, "location.pathname": "/", "performance.getEntriesByType('navigation')[0]?.responseStatus || 0": statut}, False
    def emulate(self, *a, **k): pass
    def goto(self, url, wait=0): return self.nav
    def js(self, expr): return self.lu.get(expr, 10)
    def close(self): self.ferme = True


def test_capturer_site_page_d_erreur():
    import contextlib, io
    import cdp_headless
    vrai = cdp_headless.Chrome.attacher
    try:
        for onglet, raison in [
            (_FauxOnglet({"errorText": "net::ERR_NAME_NOT_RESOLVED"}, "chrome-error:"), "net::ERR_NAME_NOT_RESOLVED"),
            (_FauxOnglet({}, "chrome-error:"), "page d'erreur de Chrome"),
            (_FauxOnglet({}, statut=402), "HTTP 402"),
        ]:
            cdp_headless.Chrome.attacher = classmethod(lambda cls, port, o=onglet: o)
            with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()) as sortie_texte:
                sortie = Path(d) / "site.webp"
                sortie.write_bytes(b"vieux")
                code = m.capturer_site("https://x.com/", sortie, 1)
            assert code == 6 and f"Site injoignable : {raison}." in sortie_texte.getvalue(), (code, sortie_texte.getvalue())
            assert not sortie.exists() and onglet.ferme
    finally:
        cdp_headless.Chrome.attacher = vrai


def _faux_chrome(ws_port):
    """Un faux point CDP : /json/new rend l'onglet T1 (websocket sur ws_port), /json/close est noté."""
    import http.server, json, threading
    vus = []
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def _rendre(self, corps):
            vus.append((self.command, self.path))
            b = json.dumps(corps).encode()
            self.send_response(200); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        def do_PUT(self): self._rendre({"id": "T1", "webSocketDebuggerUrl": f"ws://127.0.0.1:{ws_port or self.server.server_port}/devtools/page/T1"})
        def do_GET(self): self._rendre({})
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, vus


def test_attacher_websocket_rate_ferme_l_onglet():
    import cdp_headless
    srv, vus = _faux_chrome(m._port_libre())  # websocket vers un port fermé
    try:
        try:
            cdp_headless.Chrome.attacher(srv.server_port)
            assert False, "attacher aurait dû lever"
        except ConnectionError:
            pass
        assert ("GET", "/json/close/T1") in vus, vus
    finally:
        srv.shutdown()


def test_close_ferme_le_websocket_et_l_onglet():
    import cdp_headless
    srv, vus = _faux_chrome(None)  # le websocket répond sur le même serveur
    try:
        c = cdp_headless.Chrome.attacher(srv.server_port)
        c.close()
        assert c.ws.s.fileno() == -1
        assert ("GET", "/json/close/T1") in vus, vus
    finally:
        srv.shutdown()


def test_capturer_site_sans_chrome():
    with tempfile.TemporaryDirectory() as d:
        sortie = Path(d) / "site.webp"
        sortie.write_bytes(b"vieux")  # jamais une image périmée laissée derrière
        r = subprocess.run([sys.executable, str(SCRIPT), "capturer-site", "http://x.com/", "--sortie", str(sortie)], capture_output=True, text=True)
        assert r.returncode == 2 and "URL refusée : https seulement." in r.stdout, r.stdout + r.stderr
        port = m._port_libre()
        r = subprocess.run([sys.executable, str(SCRIPT), "capturer-site", "https://x.com/", "--port", str(port), "--sortie", str(sortie)], capture_output=True, text=True)
        assert r.returncode == 4 and f"Chrome du relais absent sur le port {port}." in r.stdout, r.stdout + r.stderr
        assert not sortie.exists()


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
