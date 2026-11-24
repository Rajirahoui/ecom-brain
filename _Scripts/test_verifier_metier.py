#!/usr/bin/env python3
"""Tests de _Scripts/verifier_metier.py (contrats JSON des six métiers).

Lancer : python3 _Scripts/test_verifier_metier.py
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verifier_metier as vm  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures" / "metiers"
SCRIPT = Path(__file__).resolve().parent / "verifier_metier.py"
HANDLE = "plaid-laine"


def _niche(tmp: Path, piege: str | None = None) -> Path:
    """Niches/plaid-test/ avec tous les -ok ; le métier `piege` prend sa version -piege."""
    n = tmp / "Niches" / "plaid-test"
    n.mkdir(parents=True)
    for m in vm.METIERS:
        src = f"{m}-piege.json" if m == piege else f"{m}-ok.json"
        shutil.copy(FIX / src, vm.chemin(n, m, HANDLE))
    shutil.copy(FIX / "fournisseur-plaid-laine.md", n / "fournisseur-plaid-laine.md")
    (n / "assets" / HANDLE).mkdir(parents=True)
    for i in (1, 2):
        (n / "assets" / HANDLE / f"0{i}.webp").write_bytes(b"x")
    return n


def _run(metier, piege=False):
    with tempfile.TemporaryDirectory() as t:
        return vm.verifier(_niche(Path(t), metier if piege else None), metier, HANDLE)


def _a(liste, *morceaux):
    assert all(any(m in x for x in liste) for m in morceaux), (morceaux, liste)


def test_ok_pour_chaque_metier():
    for m in vm.METIERS:
        assert _run(m) == ([], []), m


def test_persona_piege():
    f, _ = _run("persona", True)
    _a(f, "24 < 30")


def test_persona_seuil_abaisse_par_correction():
    d = json.loads((FIX / "persona-piege.json").read_text())
    d["params"] = {"seuil_verbatims": 20}
    assert vm.verifier_donnees("persona", d)[0] == []


def test_persona_deux_douleurs_rang_1():
    d = json.loads((FIX / "persona-ok.json").read_text())
    d["douleurs"][1]["rang"] = 1
    _a(vm.verifier_donnees("persona", d)[0], "2 douleurs de rang 1")


def test_angles_piege():
    f, _ = _run("angles", True)
    _a(f, "principal.douleur")


def test_angles_deux_secondaires():
    d = json.loads((FIX / "angles-ok.json").read_text())
    d["secondaires"].pop()
    _a(vm.verifier_donnees("angles", d)[0], "secondaires")


def test_offre_piege():
    f, _ = _run("offre", True)
    _a(f, "preuve vide", "marge_nette_pct")


def test_offre_prix_barre_recent_et_urgence_et_variante():
    d = json.loads((FIX / "offre-ok.json").read_text())
    d["prix_barre_justifie"] = {"prix": 79.9, "pratique_depuis": "2026-11-20", "preuve": "capture"}
    d["urgence_reelle"] = {"type": "compteur", "preuve": "x"}
    d["produits"][0]["variantes"][0]["prix_ttc"] = 0
    f = vm.verifier_donnees("offre", d, aujourdhui=__import__("datetime").date(2026, 11, 23))[0]
    _a(f, "moins de 30 j", "urgence_reelle", "prix_ttc <= 0")


def test_offre_handles_en_double():
    d = json.loads((FIX / "offre-ok.json").read_text())
    d["produits"].append(dict(d["produits"][0]))
    _a(vm.verifier_donnees("offre", d)[0], "en double")


def test_copy_piege():
    f, _ = _run("copy", True)
    _a(f, "fausse rareté", "180 cm", "plaid-inconnu : handle absent")


def test_copy_fournisseur_absent_et_budget_et_faq():
    with tempfile.TemporaryDirectory() as t:
        n = _niche(Path(t))
        (n / "fournisseur-plaid-laine.md").unlink()
        d = json.loads((n / "copy.json").read_text())
        d["produits"][0]["benefices"][0] = "x" * 43
        d["produits"][0]["faq"] = [{"q": "Matière ?", "r": "Laine."}]
        f = vm.verifier_donnees("copy", d, n)[0]
        _a(f, "fournisseur-plaid-laine.md absent", "> 42 car.", "livraison", "retours")


def test_copy_code_et_mot_banni():
    d = json.loads((FIX / "copy-ok.json").read_text())
    d["produits"][0]["accroche"] = "Un plaid incroyable"
    d["hero"]["subheadline"] = "<style>a{}</style>"
    f = vm.verifier_donnees("copy", d)[0]
    _a(f, "mot banni", "code dans un texte client")


def test_images_piege():
    f, _ = _run("images", True)
    _a(f, "09.webp absent", "halal.femme")


def test_images_manquante_sans_fichier_est_permise_avec_avertissement():
    d = json.loads((FIX / "images-ok.json").read_text())
    d["images"][1].update(etat="manquante", fichier="assets/plaid-laine/09.webp", md5=None)
    with tempfile.TemporaryDirectory() as t:
        f, a = vm.verifier_donnees("images", d, _niche(Path(t)))
    assert f == [] and any("1 sur 2" in x for x in a), (f, a)


def test_images_md5_double_et_nombre_vise():
    d = json.loads((FIX / "images-ok.json").read_text())
    d["images"][1]["md5"] = d["images"][0]["md5"]
    d["nombre_vise"] = 11
    _a(vm.verifier_donnees("images", d)[0], "md5 en double", "nombre_vise 11")


def test_brouillon_piege():
    f, _ = _run("brouillon", True)
    _a(f, "etat_lu.mot_de_passe")


def test_brouillon_refus_est_un_avertissement():
    d = json.loads((FIX / "brouillon-ok.json").read_text())
    d["refus"] = ["mutation hors liste"]
    f, a = vm.verifier_donnees("brouillon", d)
    assert f == [] and a, (f, a)


def test_schema_manquant_ou_faux_type():
    d = json.loads((FIX / "brouillon-ok.json").read_text())
    d["schema"] = 2
    del d["store"]
    d["etat_lu"]["actifs"] = "oui"
    f, _ = vm.verifier_donnees("brouillon", d)
    _a(f, "schema", "store", "etat_lu.actifs")


def test_fichier_absent_ou_illisible():
    with tempfile.TemporaryDirectory() as t:
        n = Path(t)
        _a(vm.verifier(n, "offre")[0], "offre.json absent")
        (n / "offre.json").write_text("{")
        _a(vm.verifier(n, "offre")[0], "illisible")
        _a(vm.verifier(n, "images")[0], "handle")


def test_copy_vide_est_fautif():
    d = json.loads((FIX / "copy-ok.json").read_text())
    p = d["produits"][0]
    for k in ("titre", "h1", "accroche", "description_html"):
        p[k] = ""
    p.update(benefices=[], recevez=[], specs=[], alt=[])
    p["seo"] = {"title": "", "description": ""}
    d["hero"].update(headline="", subheadline="", cta="")
    d["pages"] = {"livraison": "", "retours": "", "a_propos": ""}
    f = vm.verifier_donnees("copy", d)[0]
    _a(f, "h1 vide", "benefices vide", "seo.title vide", "hero.cta vide", "pages.retours vide", "specs vide", "alt vide")


def test_copy_sans_produit_et_sans_offre():
    d = json.loads((FIX / "copy-ok.json").read_text())
    d["produits"] = []
    _a(vm.verifier_donnees("copy", d)[0], "aucun produit")
    with tempfile.TemporaryDirectory() as t:
        n = _niche(Path(t))
        (n / "offre.json").unlink()
        _a(vm.verifier(n, "copy")[0], "offre.json absent : la copy ne peut pas")


def test_offre_prix_zero_sans_traceback():
    with tempfile.TemporaryDirectory() as t:
        n = _niche(Path(t))
        d = json.loads((n / "offre.json").read_text())
        d["prix_ttc"] = 0
        (n / "offre.json").write_text(json.dumps(d))
        r = subprocess.run([sys.executable, str(SCRIPT), "offre", str(n)], capture_output=True, text=True)
        assert r.returncode == 1 and "prix_ttc doit être > 0" in r.stdout and "Traceback" not in r.stderr, (r.stdout, r.stderr)


def test_images_vide_ou_incomplet_et_handle():
    d = json.loads((FIX / "images-ok.json").read_text())
    d["nombre_vise"] = 5
    f, a = vm.verifier_donnees("images", d)
    assert f == [] and any("2 images sur 5" in x for x in a), (f, a)
    d["images"] = []
    _a(vm.verifier_donnees("images", d)[0], "images[] vide")
    d = json.loads((FIX / "images-ok.json").read_text())
    _a(vm.verifier_donnees("images", d, handle="autre")[0], "différent du handle")


def test_cli_ecrit_la_trace_verif():
    import hashlib
    with tempfile.TemporaryDirectory() as t:
        n = _niche(Path(t), "persona")
        subprocess.run([sys.executable, str(SCRIPT), "persona", str(n)], capture_output=True, text=True)
        v = json.loads((n / "verif-persona.json").read_text())
        assert v["hash"] == hashlib.sha256((n / "persona.json").read_bytes()).hexdigest()
        assert v["fautes"] and "24 < 30" in v["fautes"][0] and "cible" not in v
        subprocess.run([sys.executable, str(SCRIPT), "images", str(n), "--handle", HANDLE], capture_output=True, text=True)
        assert json.loads((n / f"verif-images-{HANDLE}.json").read_text())["cible"] == HANDLE


def test_cli_codes_de_sortie():
    with tempfile.TemporaryDirectory() as t:
        n = _niche(Path(t), "persona")
        base = [sys.executable, str(SCRIPT)]
        ko = subprocess.run(base + ["persona", str(n)], capture_output=True, text=True)
        assert ko.returncode == 1 and "faute: persona :" in ko.stdout, ko.stdout
        ok = subprocess.run(base + ["images", str(n), "--handle", HANDLE], capture_output=True, text=True)
        assert ok.returncode == 0 and ok.stdout == "", ok.stdout


def _jour(metier, d=None, jour="2026-11-24"):
    with tempfile.TemporaryDirectory() as t:
        n = Path(t)
        shutil.copy(FIX / f"{metier}-ok.json", vm.chemin(n, metier, jour))
        if d is not None:
            vm.chemin(n, metier, jour).write_text(json.dumps(d))
        return vm.verifier(n, metier, jour)


def test_jour_metiers_ok_et_pieges():
    for m in vm.JOUR_METIERS:
        assert _jour(m) == ([], []), m
    for m in vm.JOUR_METIERS:
        d = json.loads((FIX / f"{m}-piege.json").read_text())
        f, _ = _jour(m, d)
        assert f, m
    f, _ = _jour("merchant_motifs", json.loads((FIX / "merchant_motifs-piege.json").read_text()))
    _a(f, "surface")  # le schéma coupe avant les règles
    d = json.loads((FIX / "merchant_motifs-ok.json").read_text())
    d["surfaces"][0]["motifs"][1]["produits"] = -1
    _a(_jour("merchant_motifs", d)[0], "produits < 0")
    d = json.loads((FIX / "merchant_motifs-ok.json").read_text())
    d["surfaces"][0]["motifs"][0]["exemples"] = [{"titre": "t", "id": str(i)} for i in range(4)]
    _a(_jour("merchant_motifs", d)[0], "4 exemples")
    f, _ = _jour("indexation", json.loads((FIX / "indexation-piege.json").read_text()))
    _a(f, "11 URL", "https attendu", "non_indexable sans raison")
    d = json.loads((FIX / "indexation-ok.json").read_text())
    d["urls"][0]["etat"] = "inconnu"
    _a(_jour("indexation", d)[0], "etat")


def test_motifs_divergence_est_un_avertissement():
    d = json.loads((FIX / "merchant_motifs-ok.json").read_text())
    d["merchant_api"]["gratuit"]["refuses"] = 11  # 10 vs 11 : dans les 10 %
    assert _jour("merchant_motifs", d) == ([], [])
    d["merchant_api"]["gratuit"]["refuses"] = 30
    f, a = _jour("merchant_motifs", d)
    assert f == [] and a and "divergent" in a[0], (f, a)


def test_motifs_surface_absente_et_motif_sans_nombre():
    d = json.loads((FIX / "merchant_motifs-ok.json").read_text())
    d["merchant_api"]["annonces"] = {"refuses": 5}
    d["surfaces"] = [x for x in d["surfaces"] if x["surface"] != "annonces"]
    f, a = _jour("merchant_motifs", d)
    assert f == [] and any("divergent" in x and "annonces" in x for x in a), (f, a)
    d = json.loads((FIX / "merchant_motifs-ok.json").read_text())
    del d["surfaces"][0]["motifs"][0]["produits"]
    _a(_jour("merchant_motifs", d)[0], "produits")


def test_jour_metier_trace_et_jour_different():
    with tempfile.TemporaryDirectory() as t:
        n = Path(t)
        shutil.copy(FIX / "indexation-ok.json", n / "indexation-2026-11-24.json")
        r = subprocess.run([sys.executable, str(SCRIPT), "indexation", str(n), "--handle", "2026-11-24"], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout
        assert json.loads((n / "verif-indexation-2026-11-24.json").read_text())["cible"] == "2026-11-24"
        shutil.copy(FIX / "indexation-ok.json", n / "indexation-2026-11-25.json")
        _a(vm.verifier(n, "indexation", "2026-11-25")[0], "différent du jour")


CG = Path(__file__).resolve().parent / "tests" / "fixtures" / "campagne_google"


def _cg(nom="ok", modif=None):
    d = json.loads((CG / f"{nom}.json").read_text(encoding="utf-8"))
    if modif:
        modif(d)
    return vm.verifier_donnees("campagne_google", d)


def test_campagne_google_ok_et_fautes():
    assert _cg() == ([], [])
    _a(_cg("faute_plafond")[0], "plafond")
    _a(_cg("faute_budget")[0], "perte acceptée")


def test_campagne_google_marge_negative_retenue_ou_hors_campagne():
    def neg(d):
        d["shopping"]["produits"].append({**d["shopping"]["produits"][0], "handle": "mini", "prix": 4.9, "remise_max": 0, "cout": 4.9,
                                          "frais_paiement": 0.1, "provision_retours": 0.1, "marge_nette": -0.2, "cpc_plafond": 0, "coupe": 0})
    _a(_cg("ok", neg)[0], "marge -0.20")
    def hors(d):
        neg(d)
        d["shopping"]["hors_campagne"].append({"handle": "mini", "titre": "Mini", "raison": "Marge nette négative"})
        d["shopping"]["produits"].pop()
    assert _cg("ok", hors) == ([], [])


def test_campagne_google_calculs_repartition_fenetre_annonce():
    def f(modif, *morceaux):
        _a(_cg("ok", modif)[0], *morceaux)
    f(lambda d: d["shopping"]["produits"][0].update(marge_nette=14.5), "marge_nette")
    f(lambda d: d["shopping"]["produits"][0].update(coupe=30), "coupe")
    f(lambda d: d["search"]["groupes"][0]["mots"][0].update(enchere=0.2), "au-dessus du plafond")
    f(lambda d: d.update(compte="12345"), "10 chiffres")
    f(lambda d: d["repartition"].update(shopping=5.0, search=5.0), "80/20")
    assert _cg("ok", lambda d: d["repartition"].update(shopping=5.0, search=5.0, motif="test Search seul"))[0] == []
    f(lambda d: d["fenetre"].update(fin="2026-12-01"), "entre 7 et 21")
    f(lambda d: d["fenetre"].update(fin="2026-12-31"), "entre 7 et 21")
    f(lambda d: d["fenetre"].update(perte_acceptee=20), "perte acceptée")
    f(lambda d: d.update(budget_jour_total=10.0) or d["repartition"].update(shopping=0.8, search=0.2) or d["fenetre"].update(perte_acceptee=210), "plus forte")
    f(lambda d: d["search"]["groupes"][0].update(produits=["inconnu"]), "aucun produit connu")
    f(lambda d: d["search"]["groupes"][0]["annonce"]["titres"].pop(), "titres")
    f(lambda d: d["search"]["groupes"][0]["annonce"]["titres"].__setitem__(0, "Derniers jours pour bébé"), "mot interdit")
    f(lambda d: d["search"]["groupes"][0]["annonce"]["titres"].__setitem__(0, "Un titre beaucoup trop long pour Google"), "30 car")
    d = json.loads((CG / "ok.json").read_text(encoding="utf-8"))
    d["tva_recuperable"] = True  # k = 1 : plafond 0,13 pour 13,84
    _a(vm.verifier_donnees("campagne_google", d)[0], "cpc_plafond 0.11 recalculé 0.13")


def test_campagne_google_doublons_tolerance_repartition():
    def f(modif, *morceaux):
        _a(_cg("ok", modif)[0], *morceaux)
    f(lambda d: d["shopping"]["produits"][1].update(offre=d["shopping"]["produits"][0]["offre"]), "offre", "en double")
    f(lambda d: d["shopping"]["hors_campagne"][0].update(handle="doudou-lapin-beige"), "handle", "en double")
    a = lambda d: d["search"]["groupes"][0]["annonce"]
    f(lambda d: a(d)["titres"].__setitem__(1, " DOUDOU bébé "), "en double")
    f(lambda d: a(d)["descriptions"].__setitem__(1, a(d)["descriptions"][0].upper()), "en double")
    # exactement 0,01 d'écart : pas de faute (marge 13,84 déclarée 13,83)
    assert _cg("ok", lambda d: d["shopping"]["produits"][0].update(marge_nette=13.83))[0] == []
    assert _cg("ok", lambda d: d["search"]["groupes"][0]["mots"][0].update(plafond=0.12))[0] == []
    assert _cg("ok", lambda d: d["search"]["groupes"][0]["mots"][0].update(plafond=0.13))[0] != []
    f(lambda d: d["repartition"].update(shopping=5.0, search=4.0, motif="test"), "différente du budget_jour_total")


def test_campagne_google_trace_sans_handle():
    with tempfile.TemporaryDirectory() as t:
        n = Path(t)
        shutil.copy(CG / "ok.json", n / "campagne-google.json")
        r = subprocess.run([sys.executable, str(SCRIPT), "campagne_google", str(n)], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout
        v = json.loads((n / "verif-campagne_google.json").read_text())
        assert v["fautes"] == [] and "cible" not in v


CM = Path(__file__).resolve().parent / "tests" / "fixtures" / "campagne_meta"
NICHE_DP = Path(__file__).resolve().parent.parent / "Niches" / "doudou-peluche"


def _cm(nom="ok", modif=None):
    d = json.loads((CM / f"{nom}.json").read_text(encoding="utf-8"))
    if modif:
        modif(d)
    return vm.verifier_donnees("campagne_meta", d, NICHE_DP)[0]


def test_campagne_meta_ok_et_fautes():
    assert _cm() == []
    _a(_cm("faute_budget"), "réduire le nombre de cellules")
    _a(_cm("faute_coffret"), "coffret_reel")
    assert _cm("faute_coffret", lambda d: d.update(coffret_reel=True)) == []


def test_campagne_meta_formules_fichiers_url_variable():
    def f(modif, *morceaux):
        _a(_cm("ok", modif), *morceaux)
    pub = lambda d: d["cellules"][0]["pubs"][0]
    f(lambda d: d.update(cpa_cible=11.0), "cpa_cible")
    assert _cm("ok", lambda d: d.update(cpa_cible=11.52)) == []  # 0,01 inclus
    f(lambda d: d.update(budget_test_par_crea=40.0), "budget_test_par_crea")
    f(lambda d: d.update(budget_test_par_crea=20.0), "budget_test_par_crea")
    f(lambda d: d.update(budget_jour_total=13.0), "somme des budget_jour")
    f(lambda d: d["fenetre"].update(perte_acceptee=50.0), "perte acceptée")
    f(lambda d: pub(d).update(sha256="0" * 64), "sha256")
    f(lambda d: pub(d).update(fichier="statiques/absent.png"), "absent")
    f(lambda d: pub(d).update(fichier="refs/meta-cadeau.png"), "statiques/")
    f(lambda d: pub(d).update(fichier="statiques/../_index.md"), "statiques/")
    f(lambda d: d["cellules"][1].update(nom=d["cellules"][0]["nom"]), "nom en double")
    f(lambda d: pub(d).update(fichier="statiques/meta-cadeau.webp"), "extension png, jpg ou jpeg")
    f(lambda d: pub(d).update(url="//evil.com/x"), "chemin seulement")
    f(lambda d: pub(d).update(url="https://calinuage.com/x"), "chemin seulement, le domaine public est ajouté par Cortex")
    assert _cm("ok", lambda d: pub(d).update(url="/products/x")) == []
    f(lambda d: pub(d).update(texte="Derniers jours pour offrir"), "mot interdit")
    f(lambda d: pub(d).update(texte="Un doudou — tout doux"), "cadratin")
    f(lambda d: d.update(variable_testee="visuel"), "variable")
    f(lambda d: d.update(variable_testee="prix"), "variable_testee")

    def un_seul(d, cle):  # une seule différence entre cellules : tout le reste de la première pub
        base = d["cellules"][0]["pubs"][0]
        for c in d["cellules"]:
            c["angle"] = d["cellules"][0]["angle"]
            c["pubs"][0].update({k: v for k, v in base.items() if k not in (cle, "sha256" if cle == "fichier" else cle)})
    assert _cm("ok", lambda d: (un_seul(d, "fichier"), d.update(variable_testee="visuel"))) == []
    assert _cm("ok", lambda d: (un_seul(d, "texte"), d.update(variable_testee="texte"))) == []


def test_campagne_meta_trace_sans_handle():
    with tempfile.TemporaryDirectory() as t:
        n = Path(t)
        shutil.copy(CM / "ok.json", n / "campagne-meta.json")
        r = subprocess.run([sys.executable, str(SCRIPT), "campagne_meta", str(n)], capture_output=True, text=True)
        assert r.returncode == 1 and "fichier absent" in r.stdout  # niche temporaire sans statiques/ : les fichiers sont bien lus sur le disque
        v = json.loads((n / "verif-campagne_meta.json").read_text())
        assert v["metier"] == "campagne_meta" and "cible" not in v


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
