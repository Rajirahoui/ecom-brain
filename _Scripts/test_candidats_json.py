#!/usr/bin/env python3
"""Tests de _Scripts/candidats_json.py (contrat, construire, verifier).

Lancer : python3 _Scripts/test_candidats_json.py
"""

import json
import subprocess
import sys
import tempfile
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
             "mesures": {"ads_actives": 316}, "sources": {"ads_actives": {"outil": "TrendTrack", "date": "2026-11-14"}},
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


def test_cli_codes_de_sortie():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        r = subprocess.run([sys.executable, str(SCRIPT), "verifier", t], capture_output=True, text=True)
        assert r.returncode == 1 and "candidats.json absent" in r.stdout
        _donnees(tmp)
        r = subprocess.run([sys.executable, str(SCRIPT), "construire", t], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout
        # prix et coût viennent de la ligne : leurs sources sont à fournir, le vérificateur le dit
        r = subprocess.run([sys.executable, str(SCRIPT), "verifier", t], capture_output=True, text=True)
        assert r.returncode == 1 and "mesure prix_vente_ttc sans source" in r.stdout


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
