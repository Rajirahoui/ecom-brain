"""Assemble W1 avec le vrai jouet : chien crème exact + jouet de Wan + reste d'origine.
Usage : python3 assembler.py <wan.mp4>
Entrées : ../W1-exact/_travail/{creme-png,masques-chien,durees.json}, _travail/masques-jouet (SAM2, jouet d'origine).
Sortie  : _travail/assemble/00000.png …, _travail/wan-frames/…, tdl-video-W1-jouet.webp et .mp4.
Règle par image n : image Wan 2n ramenée à 400x711 ; zone jouet = jouet d'origine ∪ rouge vif de Wan
proche du jouet d'origine, élargie et adoucie ; chien (masque élargi, adouci) toujours pris dans creme-png."""
import json, os, subprocess, sys, glob
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ICI = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(ICI, "../W1-exact/_travail")
TR = os.path.join(ICI, "_travail")
WAN = sys.argv[1]
N = 127
W, H = 400, 711
WF = f"{TR}/wan-frames"; AS = f"{TR}/assemble"; ZO = f"{TR}/zones"
for d in (WF, AS, ZO): os.makedirs(d, exist_ok=True)

if len(glob.glob(f"{WF}/*.png")) < 2 * N:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", WAN, "-vf", f"scale={W}:{H}:flags=lanczos",
                    "-start_number", "0", f"{WF}/%05d.png"], check=True)
nb_wan = len(glob.glob(f"{WF}/*.png"))

def rouge_vif(rgb):
    hsv = np.array(Image.fromarray(rgb).convert("HSV")).astype(int)
    h, s, v = hsv[..., 0] * 360 / 255, hsv[..., 1], hsv[..., 2]
    return ((h > 340) | (h < 10)) & (s > 140) & (v > 70)

def doux(m, rayon_dil, sigma):
    m = ndi.binary_dilation(m, iterations=rayon_dil) if rayon_dil else m
    return np.clip(ndi.gaussian_filter(m.astype(np.float32), sigma), 0, 1)

stats = []
for n in range(N):
    creme = np.array(Image.open(f"{EX}/creme-png/{n:05d}.png").convert("RGB")).astype(np.float32)
    chien = np.array(Image.open(f"{EX}/masques-chien/{n:05d}.png")) > 127
    jo_p = f"{TR}/masques-jouet/{n:05d}.png"
    jouet = (np.array(Image.open(jo_p)) > 127) if os.path.exists(jo_p) else np.zeros((H, W), bool)
    k = min(2 * n, nb_wan - 1)
    wan = np.array(Image.open(f"{WF}/{k:05d}.png").convert("RGB"))
    # rouge vif de Wan, hors chien, et seulement près du jouet d'origine (pas de jouet ajouté ailleurs)
    pres = ndi.binary_dilation(jouet, iterations=25) if jouet.any() else np.zeros_like(jouet)
    rouge = rouge_vif(wan) & ~ndi.binary_dilation(chien, iterations=2) & pres
    lab, nl = ndi.label(rouge)
    if nl:
        tailles = ndi.sum(rouge, lab, range(1, nl + 1))
        rouge = np.isin(lab, [i + 1 for i, t in enumerate(tailles) if t >= 4])
    zone = doux(jouet | rouge, 4, 1.5)
    garde_chien = doux(chien, 1, 0.8)
    a = (zone * (1 - garde_chien))[..., None]
    out = creme * (1 - a) + wan.astype(np.float32) * a
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(f"{AS}/{n:05d}.png")
    Image.fromarray((zone * 255).astype(np.uint8)).save(f"{ZO}/{n:05d}.png")
    stats.append((n, int(jouet.sum()), int(rouge.sum())))

json.dump(stats, open(f"{TR}/stats-zones.json", "w"))
durees = json.load(open(f"{EX}/durees.json"))
cmd = ["img2webp", "-loop", "0", "-lossy", "-q", "75", "-m", "4"]
for n in range(N): cmd += ["-d", str(durees[n]), f"{AS}/{n:05d}.png"]
cmd += ["-o", f"{ICI}/tdl-video-W1-jouet.webp"]
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
with open(f"{TR}/concat.txt", "w") as f:
    for n in range(N): f.write(f"file '{AS}/{n:05d}.png'\nduration {durees[n] / 1000:.3f}\n")
    f.write(f"file '{AS}/{N - 1:05d}.png'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TR}/concat.txt",
                "-vf", "scale=720:1280:flags=lanczos,fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "16",
                "-movflags", "+faststart", f"{ICI}/tdl-video-W1-jouet.mp4"], check=True)
print("images Wan :", nb_wan, "| images sans jouet SAM2 :", sum(1 for s in stats if s[1] == 0),
      "| images sans rouge Wan :", sum(1 for s in stats if s[2] == 0))
