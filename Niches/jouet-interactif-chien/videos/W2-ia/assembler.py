"""W2 : chien recoloré par Wan (IA), tout le reste = pixels d'origine du GIF (jouet bleu, textes, décor).
Usage : python assembler.py <dossier_frames_gif> <durees.json> <dossier_masques_chien>
Entrées : morceaux/plan.json, morceaux/<P>-wan.mp4  ->  sortie/tdl-video-W2.webp, sortie/tdl-video-W2.mp4"""
import glob, json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
FR, DU, MQ = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
PLAN = json.load(open(f"{ICI}/morceaux/plan.json"))
OUT = f"{ICI}/sortie"; os.makedirs(f"{OUT}/png", exist_ok=True)
N = len(DU)

wan_img = {}  # image GIF n -> image Wan (RGB 400x711)
for nom, p in PLAN.items():
    src = f"{ICI}/morceaux/{nom}-wan.mp4"
    if not os.path.exists(src):
        print("manque", src, "-> original gardé pour", p["gif"]); continue
    tmp = f"{ICI}/morceaux/tmp-{nom}"; os.makedirs(tmp, exist_ok=True)
    for f in glob.glob(f"{tmp}/*.png"): os.remove(f)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale=400:711:flags=lanczos",
                    "-start_number", "0", f"{tmp}/%04d.png"], check=True)
    nb = len(glob.glob(f"{tmp}/*.png"))
    idx = p["images_30"]
    for n in sorted(set(idx)):
        js = [j for j, i in enumerate(idx) if i == n]
        j = min(js[len(js) // 2], nb - 1)          # image du milieu de l'intervalle d'affichage
        wan_img[n] = np.array(Image.open(f"{tmp}/{j:04d}.png").convert("RGB")).astype(np.float32)

for n in range(N):
    orig = np.array(Image.open(f"{FR}/{n:05d}.jpg").convert("RGB")).astype(np.float32)
    out = orig
    if n in wan_img:
        wan = wan_img[n].copy()
        chien = np.array(Image.open(f"{MQ}/{n:05d}.png")) > 127
        if chien.any():
            hors = ~cv2.dilate(chien.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
            for c in range(3):                       # étalonnage lumière/couleur de Wan sur l'original (hors chien)
                a_, b_ = np.polyfit(wan[..., c][hors], orig[..., c][hors], 1)
                wan[..., c] = np.clip(a_ * wan[..., c] + b_, 0, 255)
            m = cv2.dilate(chien.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
            m = cv2.GaussianBlur(m, (7, 7), 0)[..., None]
            out = orig * (1 - m) + wan * m
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(f"{OUT}/png/{n:05d}.png")

args = ["img2webp", "-loop", "0", "-lossy", "-q", "80", "-m", "4"]
for n, d in enumerate(DU): args += ["-d", str(d), f"{OUT}/png/{n:05d}.png"]
subprocess.run(args + ["-o", f"{OUT}/tdl-video-W2.webp"], check=True, capture_output=True)
with open(f"{OUT}/concat.txt", "w") as fh:
    for n, d in enumerate(DU): fh.write(f"file '{OUT}/png/{n:05d}.png'\nduration {d/1000:.3f}\n")
    fh.write(f"file '{OUT}/png/{N-1:05d}.png'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/concat.txt",
                "-vf", "scale=400:712,fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "16",
                "-movflags", "+faststart", f"{OUT}/tdl-video-W2.mp4"], check=True)
print("images recolorées par Wan :", len(wan_img), "/", N)
