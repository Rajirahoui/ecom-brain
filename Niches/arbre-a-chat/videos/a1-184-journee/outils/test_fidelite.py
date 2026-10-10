import subprocess, sys, pathlib, numpy as np, cv2, pytest
H = pathlib.Path(__file__).parent
def make_clip(path, frames):
    w = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), 10, (256, 256))
    for f in frames: w.write(f)
    w.release()
def base():
    img = np.full((256, 256, 3), 200, np.uint8)
    cv2.rectangle(img, (100, 20), (150, 240), (60, 60, 60), -1)
    return img
def run(tmp_path, frames):
    cv2.imwrite(str(tmp_path / "src.png"), base()); make_clip(tmp_path / "c.mp4", frames)
    return subprocess.run([sys.executable, str(H / "fidelite.py"), str(tmp_path / "src.png"), str(tmp_path / "c.mp4")])
def test_identique_ok(tmp_path):
    assert run(tmp_path, [base()] * 10).returncode == 0
def test_forme_changee_rejet(tmp_path):
    autre = np.full((256, 256, 3), 200, np.uint8); cv2.circle(autre, (60, 200), 50, (30, 30, 30), -1)
    assert run(tmp_path, [base()] * 5 + [autre] * 5).returncode == 1
def zoom(img, s):
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), 0, s)
    return cv2.warpAffine(img, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
def test_avancee_camera_sur_arbre_identique_ok(tmp_path):
    frames = [zoom(base(), 1 + 0.02 * i) for i in range(10)]
    assert run(tmp_path, frames).returncode == 0
def test_forme_changee_avec_avancee_camera_rejet(tmp_path):
    autre = np.full((256, 256, 3), 200, np.uint8); cv2.circle(autre, (60, 200), 50, (30, 30, 30), -1)
    frames = [zoom(base(), 1 + 0.02 * i) for i in range(5)] + [zoom(autre, 1.1)] * 5
    assert run(tmp_path, frames).returncode == 1
@pytest.mark.xfail(strict=True, reason="limite connue : le recalage affine absorbe un arbre élargi (relecture du 10/10)")
def test_arbre_elargi_rejet(tmp_path):
    # I1 : une déformation affine (arbre plus large) ne doit pas être absorbée par le recalage
    large = cv2.resize(base(), None, fx=1.3, fy=1.0)
    x0 = (large.shape[1] - 256) // 2
    large = large[:, x0:x0 + 256]
    assert run(tmp_path, [base()] * 3 + [large] * 7).returncode == 1
def test_source_absente_non_mesurable(tmp_path):
    make_clip(tmp_path / "c.mp4", [base()] * 5)
    r = subprocess.run([sys.executable, str(H / "fidelite.py"), str(tmp_path / "absente.png"), str(tmp_path / "c.mp4")])
    assert r.returncode == 2
def test_source_uniforme_non_mesurable(tmp_path):
    plat = np.full((256, 256, 3), 200, np.uint8)
    cv2.imwrite(str(tmp_path / "src.png"), plat); make_clip(tmp_path / "c.mp4", [plat] * 5)
    r = subprocess.run([sys.executable, str(H / "fidelite.py"), str(tmp_path / "src.png"), str(tmp_path / "c.mp4")])
    assert r.returncode == 2
def test_tres_grosse_avancee_camera_pas_rejetee(tmp_path):
    # I2/I3 : une avancée à x2,4 sort l'arbre du cadre ; ce n'est pas un REJET (OK ou non mesurable)
    frames = [zoom(base(), 1 + 0.14 * i) for i in range(11)]
    assert run(tmp_path, frames).returncode != 1

@pytest.mark.xfail(strict=True, reason="limite connue : une pièce manquante se dilue dans la moyenne (relecture du 10/10)")
def test_plateau_disparu_rejet(tmp_path):
    arbre = np.full((256, 256, 3), 200, np.uint8)
    cv2.rectangle(arbre, (120, 20), (136, 240), (60, 60, 60), -1)
    for y in (60, 120, 180):
        cv2.rectangle(arbre, (70, y), (186, y + 12), (60, 60, 60), -1)
    sans = arbre.copy(); cv2.rectangle(sans, (70, 120), (186, 132), (200, 200, 200), -1)
    cv2.rectangle(sans, (120, 120), (136, 132), (60, 60, 60), -1)
    cv2.imwrite(str(tmp_path / "src.png"), arbre); make_clip(tmp_path / "c.mp4", [arbre] * 5 + [sans] * 5)
    r = subprocess.run([sys.executable, str(H / "fidelite.py"), str(tmp_path / "src.png"), str(tmp_path / "c.mp4")])
    assert r.returncode == 1
