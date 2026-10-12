import json, subprocess, sys, pathlib, html
H = pathlib.Path(__file__).parent

def test_variables_echappees_et_completes(tmp_path):
    for x in "ABC":
        r = subprocess.run([sys.executable, str(H / "generer_montage.py"), x, str(tmp_path)])
        assert r.returncode == 0
        v = json.loads((tmp_path / f"variables-{x}.json").read_text())
        assert v["accroche"] and "'" not in v["s7"]           # apostrophe échappée
        assert html.unescape(v["s7"]) == "Il n'y monte pas ? Retour sous 14 jours."

def test_accroches_differentes_corps_commun(tmp_path):
    vs = []
    for x in "ABC":
        subprocess.run([sys.executable, str(H / "generer_montage.py"), x, str(tmp_path)], check=True)
        vs.append(json.loads((tmp_path / f"variables-{x}.json").read_text()))
    assert len({v["accroche"] for v in vs}) == 3
    assert all(v["s4"] == vs[0]["s4"] and v["s5"] == vs[0]["s5"] for v in vs)
