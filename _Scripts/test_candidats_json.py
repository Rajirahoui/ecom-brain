#!/usr/bin/env python3
"""Tests de _Scripts/candidats_json.py (contrat, construire, verifier).

Lancer : python3 _Scripts/test_candidats_json.py
"""

import json
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidats_json as cj  # noqa: E402

SCRIPT = Path(__file__).resolve().parent / "candidats_json.py"
NOM = "Antivol bloque-disque à alarme"


def _donnees(tmp: Path, nom_ligne=NOM):
    d = tmp / "_donnees"
    d.mkdir()
    ligne = {"A": nom_ligne, "D": "17,65", "E": "64,90", "frais_variables_ht": 6.5}
    (d / "rows.json").write_text(json.dumps({"titre": "t", "canal": "meta", "lignes": [ligne], "top5": []}))
    fiche = {"nom": NOM, "reference": False, "pays": "FR", "verdict": "retenu", "rang": 1, "raison": "ok",
             "mesures": {"ads_actives": 316}, "sources": {k: {"outil": "TrendTrack", "date": "2026-11-14"} for k in ("ads_actives", "prix_vente_ttc", "cout_livre", "frais_variables_ht")},
             "vetos": [{"code": f"V{i}", "libelle": "x", "etat": "leve"} for i in range(1, 6)],
             "grille": {"echelle": 63, "total": 53, "criteres": []}, "concurrents": [], "delai_fournisseur": "5 à 12 j"}
    (d / "fiches.json").write_text(json.dumps({
        "schema": 1, "campagne": {"titre": "Qamar", "canal": "meta", "marche": "EU", "date": "2026-11-14"},
        "fiches": [fiche]}))


def test_rentabilite_google_deux_bornes():
    m = {"prix_vente_ttc": 64.9, "cout_livre": 17.65, "frais_variables_ht": 6.5, "cpc": 0.5}
    r = cj.rentabilite("google", m)
    assert round(r["pv_ht"], 2) == 54.08 and round(r["contribution"], 2) == 29.93 and round(r["cac_max"], 2) == 5.6  # 5,5958 non arrondi (le brief disait 5,59)
    assert r["cac_prevu_0_5"] == 100.0 and r["cac_prevu_2"] == 25.0 and round(r["conversion_mini"], 4) == 0.0894
    assert r["rentabilite"] == "conversion_trop_haute"   # 8,94 % > 2,5 %


def test_rentabilite_meta_roas():
    r = cj.rentabilite("meta", {"prix_vente_ttc": 64.9, "cout_livre": 17.65, "frais_variables_ht": 6.5})
    # build_recherche.py : ROAS = PV HT / contribution = 54.08 / 29.93 = 1.81 (le brief disait 1.94, erreur de calcul)
    assert round(r["roas_point_mort"], 2) == 1.81 and r["rentabilite"] == "rentable"


def test_rentabilite_entree_manquante_reste_vide():
    r = cj.rentabilite("google", {"prix_vente_ttc": 64.9, "cout_livre": None, "frais_variables_ht": 6.5, "cpc": 0.5})
    assert r["contribution"] is None and r["rentabilite"] is None


def test_construire_ecrit_candidats_et_refuse_d_ecraser():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _donnees(tmp)
        assert cj.construire(tmp) == []
        d = json.loads((tmp / "candidats.json").read_text())
        assert d["schema"] == 1 and d["campagne"]["canal"] == "meta" and d["campagne"]["canal_source"] == "declare"
        c = d["candidats"][0]
        assert c["id"] == "antivol-bloque-disque-a-alarme" and c["mesures"]["coefficient"] == 3.68
        assert c["mesures"]["roas_point_mort"] == 1.81 and list(c["mesures"]) == list(cj.MESURES)
        assert cj.construire(tmp) == ["faute: campagne : candidats.json existe déjà, relancer avec --corriger"]
        assert cj.construire(tmp, corriger=True) == []


def test_construire_fiche_sans_ligne():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _donnees(tmp, nom_ligne="Autre produit")
        f = cj.construire(tmp)
        assert len(f) == 1 and "antivol-bloque-disque-a-alarme" in f[0] and not (tmp / "candidats.json").exists()


def _ecrire_a_la_main(tmp: Path):
    m = {k: None for k in cj.MESURES}
    m["ads_actives"] = 316
    base = {"reference": False, "pays": "FR", "rang": None, "raison": None, "sources": {}, "vetos": [],
            "grille": None, "concurrents": [], "delai_fournisseur": None, "canal": "meta"}
    a = dict(base, id="antivol-bloque-disque-a-alarme", nom=NOM, verdict="retenu", rang=1,
             mesures=m, sources={"cout_livre": {"outil": "x", "date": "d", "approximatif": True}})
    b = dict(base, id="planche-inox", nom="Planche inox", verdict="ecarte", mesures=dict(m, ads_actives=None))
    (tmp / "candidats.json").write_text(json.dumps({
        "schema": 1, "campagne": {"numero": 1, "dossier": "x", "date": "2026-11-14", "titre": "t",
                                  "canal": "meta", "canal_source": "declare", "marche": "EU"},
        "candidats": [a, b]}))


def test_verifier_mesure_sans_source_et_ecarte_sans_raison():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _ecrire_a_la_main(tmp)
        fautes = cj.verifier(tmp)
        assert "faute: antivol-bloque-disque-a-alarme : mesure ads_actives sans source" in fautes
        assert "faute: planche-inox : écarté sans raison" in fautes
        assert "faute: antivol-bloque-disque-a-alarme : source approximative sur une campagne déclarée" in fautes


def _un_candidat(tmp: Path, **champs):
    _ecrire_a_la_main(tmp)
    d = json.loads((tmp / "candidats.json").read_text())
    d["campagne"]["dossier"] = tmp.name
    d["candidats"] = [dict(d["candidats"][1], raison="r", **champs)]
    (tmp / "candidats.json").write_text(json.dumps(d))


def test_verifier_grille_et_vetos():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _un_candidat(tmp, canal="google", vetos=[{"code": "V1", "libelle": "x", "etat": "peut-etre"}],
                     grille={"echelle": 63, "total": 70, "criteres": [{"code": "C1", "note": 9, "sur": 7}]})
        fautes = "\n".join(cj.verifier(tmp))
        assert "grille : echelle 63, attendu 10 pour le canal google" in fautes
        assert "grille : total absent ou supérieur" in fautes and "note absente ou supérieure" in fautes
        assert "veto V1 : etat 'peut-etre' inconnu" in fautes


def test_verifier_dossier_nfd():
    with tempfile.TemporaryDirectory() as t:
        nfd = Path(t) / unicodedata.normalize("NFD", "Campagne 1 (équipe)")
        nfd.mkdir()
        _un_candidat(nfd)
        d = json.loads((nfd / "candidats.json").read_text())
        d["campagne"]["dossier"] = unicodedata.normalize("NFC", nfd.name)
        (nfd / "candidats.json").write_text(json.dumps(d))
        assert not any("ne correspond pas" in f for f in cj.verifier(nfd))
        d["campagne"]["dossier"] = unicodedata.normalize("NFD", nfd.name)  # NFD brut : écart
        (nfd / "candidats.json").write_text(json.dumps(d))
        assert any("ne correspond pas" in f for f in cj.verifier(nfd))


def test_construire_mesure_texte_francais():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _donnees(tmp)
        p = tmp / "_donnees" / "fiches.json"
        d = json.loads(p.read_text())
        d["fiches"][0]["mesures"].update(prix_vente_ttc="64,90", cout_livre="à relever", plancher_detail_fr="59,99")
        d["fiches"][0]["sources"]["plancher_detail_fr"] = {"outil": "Amazon FR", "date": "2026-11-14"}
        p.write_text(json.dumps(d))
        assert cj.construire(tmp) == []
        m = json.loads((tmp / "candidats.json").read_text())["candidats"][0]["mesures"]
        # « à relever » -> None dans la fiche, puis repli sur la colonne D de la ligne
        assert m["plancher_detail_fr"] == 59.99 and m["prix_vente_ttc"] == 64.9 and m["cout_livre"] == 17.65


def test_construire_refuse_d_ecrire_si_fautes():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _donnees(tmp)
        p = tmp / "_donnees" / "fiches.json"
        d = json.loads(p.read_text())
        f = d["fiches"][0]
        f.update(rang="1", pays=["FR"], delai_fournisseur=12, concurrents=[{"pays": "FR"}], grille=[1])
        p.write_text(json.dumps(d))
        fautes = "\n".join(cj.construire(tmp))
        for attendu in ("rang '1' doit être un entier", "pays doit être un texte", "delai_fournisseur doit être un texte",
                        "concurrent sans domaine", "grille doit être un objet"):
            assert attendu in fautes, fautes
        assert not (tmp / "candidats.json").exists()
        d["fiches"][0].update(rang=1, pays="FR", delai_fournisseur="5 j", concurrents=[], grille=None)
        d["campagne"]["date"] = "14/11/2026"
        p.write_text(json.dumps(d))
        assert "date absente ou hors format" in "\n".join(cj.construire(tmp))


def test_verifier_echelle_sans_canal():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        _un_candidat(tmp, canal=None, grille={"echelle": 5, "total": 1, "criteres": []})
        assert "grille : echelle 5, attendu 63 ou 10" in "\n".join(cj.verifier(tmp))


def test_cli_codes_de_sortie():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        r = subprocess.run([sys.executable, str(SCRIPT), "verifier", t], capture_output=True, text=True)
        assert r.returncode == 1 and "candidats.json absent" in r.stdout
        _donnees(tmp)
        r = subprocess.run([sys.executable, str(SCRIPT), "construire", t], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout
        r = subprocess.run([sys.executable, str(SCRIPT), "verifier", t], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout

VAULT = Path(__file__).resolve().parent.parent
RECH = VAULT / "04_CERVEAU_NICHE_ET_SOURCING/Recherches"


def test_deduire_canal_frontmatter_prime():
    assert cj.deduire_canal({"canal": "Meta (interruption)"}, "Campagne 24 (déco × Google Ads)", "") == "meta"
    assert cj.deduire_canal({}, "Campagne 24 (déco intérieure × Google Ads)", "") == "google"
    assert cj.deduire_canal({}, "Campagne 27 (niche Meta, grille impulsion)", "") == "meta"
    assert cj.deduire_canal({}, "double canal Meta × Google", "") == "double"
    assert cj.deduire_canal({}, "Équipement de marque grand public", "") is None
    assert cj.deduire_canal({}, "métal, redoublement", "") is None


def test_deduire_canal_par_colonnes():
    assert cj.deduire_canal({}, "x", "", {"SD UBERSUGGEST": [None, "38"], "STATUT": ["a"]}) == "google"
    assert cj.deduire_canal({}, "x", "", {"CPC": [None, None], "SCORE META /63": [None]}) == "meta"
    assert cj.deduire_canal({}, "x", "", {"VOLUME SEMRUSH": ["40 500"], "VETO TUEUR": [None]}) == "double"


def test_classer_verdict():
    assert cj.classer_verdict("Top 2 · retenu") == ("retenu", 2)
    assert cj.classer_verdict("Écarté · V7") == ("ecarte", None)
    assert cj.classer_verdict("Pressentie") == ("reserve", None)   # même table que Cortex familleVerdict
    assert cj.classer_verdict("Valide 100%") == ("a_mesurer", None)
    assert cj.classer_verdict("Réserve") == ("reserve", None)
    assert cj.classer_verdict("V7, PAYANT SEULEMENT : MORT AU lancement") == ("a_mesurer", None)   # mots de tête seulement
    assert cj.classer_verdict(None) == ("a_mesurer", None)


def test_convertir_campagne_28_reelle():
    # le vrai classeur porte 16 lignes produit (le brief en annonçait 9) ; frontmatter canal présent
    d = cj.convertir(RECH / "2026-11-14 - Campagne 28 (Qamar v2, TrendTrack)", ecrire=False)
    assert d["campagne"]["canal"] == "meta" and d["campagne"]["canal_source"] == "declare" and d["campagne"]["numero"] == 28
    assert len(d["candidats"]) == 16
    assert all(c["sources"].get(k, {}).get("approximatif") for c in d["candidats"]
               for k, v in c["mesures"].items() if v is not None and k not in cj.CALCULEES)
    assert d["candidats"][0]["verdict"] == "retenu" and d["candidats"][0]["rang"] == 1
    assert cj.verifier_donnees(d) == []


def test_convertir_dossier_sans_classeur():
    with tempfile.TemporaryDirectory() as t:
        dossier = Path(t) / "2026-10-11 — Doudou-nounours et plaid"
        dossier.mkdir()
        (dossier / "Synthèse.md").write_text("# x\n")
        d = cj.convertir(dossier, ecrire=False)
        assert d["candidats"] == [] and d["campagne"]["raison"] == "Recherche.xlsx absent"
        assert d["campagne"]["numero"] is None and d["campagne"]["date"] == "2026-10-11"
        assert d["campagne"]["canal"] is None and d["campagne"]["canal_source"] == "deduit"
        assert cj.verifier_donnees(d) == []


def test_convertir_ecrit_et_refuse_d_ecraser_une_campagne_declaree():
    with tempfile.TemporaryDirectory() as t:
        dossier = Path(t) / "2026-10-11 — Campagne 99 (Google Ads)"
        dossier.mkdir()
        assert cj.main(["convertir", str(dossier)]) == 0 and cj.verifier(dossier) == []
        assert cj.main(["convertir", str(dossier)]) == 0     # une conversion se rejoue
        d = json.loads((dossier / "candidats.json").read_text())
        d["campagne"]["converti"] = False
        (dossier / "candidats.json").write_text(json.dumps(d))
        assert cj.main(["convertir", str(dossier)]) == 1     # jamais écraser un fichier construit


def test_lister_table():
    with tempfile.TemporaryDirectory() as t:
        dossier = Path(t) / "2026-11-04 - Campagne 27 (niche Meta)"
        dossier.mkdir()
        _un_candidat(dossier, verdict="ecarte")
        d = json.loads((dossier / "candidats.json").read_text())
        d["campagne"].update(numero=27, canal="meta")
        d["candidats"].append(dict(d["candidats"][0], id="b", verdict="retenu", rang=1, reference=False))
        d["candidats"].append(dict(d["candidats"][0], id="ref", reference=True))
        (dossier / "candidats.json").write_text(json.dumps(d))
        out = cj.lister(Path(t))
        assert out.splitlines()[0] == "| Campagne | Canal | Candidats | Retenus | Écartés |"
        assert "| Campagne 27 | meta | 2 | 1 | 1 |" in out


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
