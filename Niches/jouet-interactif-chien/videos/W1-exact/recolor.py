"""Recolore SEULEMENT les poils gris du chien dans les vraies images du GIF.
Robe rose, jouet rouge, tête feu, décor : pixels d'origine (ils sont saturés, donc hors du poids).
Usage : python recolor.py <dossier_seg> <variante: noir|dore|creme> <dossier_sortie>"""
import sys, os, glob, json, subprocess
import numpy as np, cv2
from PIL import Image

SEG, VAR, OUT = sys.argv[1:4]
os.makedirs(f"{OUT}/png", exist_ok=True)
durees = json.load(open(f"{SEG}/durees.json"))
frames = sorted(glob.glob(f"{SEG}/frames/*.jpg"))

def poids(rgb, masque):
    m = cv2.dilate(masque, np.ones((5, 5), np.uint8))
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (7, 7), 0)
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    a, b = lab[..., 1] - 128, lab[..., 2] - 128
    # poil gris/argent : a* bas (pas rose) ET b* bas (pas feu) ; robe rose = a* haut, tête feu = b* haut
    gris = np.clip((10 - a) / 5, 0, 1) * np.clip((10 - b) / 6, 0, 1)
    gris = cv2.GaussianBlur(gris.astype(np.float32), (5, 5), 0)
    return (m * gris)[..., None]

def teinte(rgb):
    f = rgb.astype(np.float32) / 255
    lum = (0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2])[..., None]
    if VAR == "noir":   # poil noir brillant, texture gardée
        c = np.power(lum, 1.5) * 0.38 * np.array([0.95, 0.97, 1.0])
    elif VAR == "dore":  # blond doré
        c = np.power(lum, 1.15) * 1.12 * np.array([1.0, 0.78, 0.46])
    else:                # crème / blanc
        c = (1 - (1 - lum) * 0.35) * np.array([1.0, 0.97, 0.90])
    return np.clip(c, 0, 1) * 255

for i, p in enumerate(frames):
    rgb = np.array(Image.open(p).convert("RGB"))
    mq = np.array(Image.open(f"{SEG}/masques/{i:05d}.png"))
    w = poids(rgb, mq)
    out = rgb.astype(np.float32) * (1 - w) + teinte(rgb) * w
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(f"{OUT}/png/{i:05d}.png")

# WebP animé : mêmes durées image par image que le GIF (60/70 ms), en boucle
args = ["img2webp", "-loop", "0", "-lossy", "-q", "80", "-m", "4"]
for i, d in enumerate(durees):
    args += ["-d", str(d), f"{OUT}/png/{i:05d}.png"]
args += ["-o", f"{OUT}/tdl-video-W1.webp"]
subprocess.run(args, check=True, capture_output=True)

# MP4 pour regarder (mêmes durées, via concat)
with open(f"{OUT}/concat.txt", "w") as fh:
    for i, d in enumerate(durees):
        fh.write(f"file '{OUT}/png/{i:05d}.png'\nduration {d/1000:.3f}\n")
    fh.write(f"file '{OUT}/png/{len(durees)-1:05d}.png'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/concat.txt",
                "-vf", "scale=400:712,fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "16",
                "-movflags", "+faststart", f"{OUT}/tdl-video-W1.mp4"], check=True)
print(VAR, "ok", len(frames), "images,", sum(durees), "ms")
