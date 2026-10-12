import subprocess, sys, wave, pathlib
from plans_table import VOIX
H = pathlib.Path(__file__).parent

def duree(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()

def test_voix_tient_dans_ses_fenetres(tmp_path):
    assert subprocess.run([sys.executable, str(H / "voix.py"), "A", str(tmp_path)]).returncode == 0
    fen = {"v0": (0.1, 2.9), **{v["id"]: (v["debut"], v["fin"]) for v in VOIX}}
    for k, (a, b) in fen.items():
        d = duree(tmp_path / f"{k}.wav")
        assert 0.5 < d <= b - a, (k, d, b - a)
