import subprocess, sys, pathlib, numpy as np, cv2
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
