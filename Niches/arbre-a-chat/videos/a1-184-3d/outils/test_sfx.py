import subprocess, sys, pathlib, wave, numpy as np
H = pathlib.Path(__file__).parent
def lire(p):
    with wave.open(str(p)) as w:
        n, sr = w.getnframes(), w.getframerate()
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float64) / 32768
    return x, sr
def test_souffle_duree_et_niveau(tmp_path):
    out = tmp_path / "souffle.wav"
    r = subprocess.run([sys.executable, str(H / "sfx.py"), "souffle", str(out), "0.45"])
    assert r.returncode == 0
    x, sr = lire(out)
    assert sr == 48000 and abs(len(x) / sr - 0.45) < 0.01
    assert 0.3 < np.abs(x).max() < 0.95
    assert np.abs(x[:50]).max() < 0.05 and np.abs(x[-50:]).max() < 0.05
def test_pop_court(tmp_path):
    out = tmp_path / "pop.wav"
    assert subprocess.run([sys.executable, str(H / "sfx.py"), "pop", str(out), "0.12"]).returncode == 0
    x, sr = lire(out)
    assert abs(len(x) / sr - 0.12) < 0.01 and np.abs(x).max() > 0.3
def test_ronron_long_et_doux(tmp_path):
    out = tmp_path / "ronron.wav"
    assert subprocess.run([sys.executable, str(H / "sfx.py"), "ronron", str(out), "3.0"]).returncode == 0
    x, sr = lire(out)
    assert abs(len(x) / sr - 3.0) < 0.01
    assert np.abs(x[:100]).max() < 0.05 and np.abs(x[-100:]).max() < 0.05
    # ronron = énergie surtout dans le grave
    spec = np.abs(np.fft.rfft(x)); f = np.fft.rfftfreq(len(x), 1 / sr)
    assert spec[f < 400].sum() > spec[f >= 400].sum()
def test_plink_bref_et_aigu(tmp_path):
    out = tmp_path / "plink.wav"
    assert subprocess.run([sys.executable, str(H / "sfx.py"), "plink", str(out), "0.35"]).returncode == 0
    x, sr = lire(out)
    assert abs(len(x) / sr - 0.35) < 0.01 and np.abs(x[-50:]).max() < 0.02
    spec = np.abs(np.fft.rfft(x)); f = np.fft.rfftfreq(len(x), 1 / sr)
    assert f[spec.argmax()] > 800
