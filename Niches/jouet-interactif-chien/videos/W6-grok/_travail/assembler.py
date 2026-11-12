"""Assemble W6-grok (sans aucun texte) : segments Grok recalés sur le temps du GIF.
Plans du GIF : A 0-28 | coupure | B 29-49 | coupure | C 50-82, où 57-77 rejoue exactement 29-49 (mesuré : écart 1,3).
Segments (segments.json) : a,b = images du GIF couvertes ; ka,kb = clés de début/fin ; plage = images du clip utilisées.
Usage : python3 assembler.py   Sorties : assemble/NNNNN.png, ../tdl-video-W6-grok.webp et .mp4"""
import json, os, subprocess, glob, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from recalage import trouver, appliquer

W, H, N = 400, 711, 83
DUR = json.load(open(os.path.join(ICI, "../_source/durees.json")))
T = np.concatenate([[0], np.cumsum(DUR)[:-1]])
SEG = json.load(open(os.path.join(ICI, "segments.json")))
AS = os.path.join(ICI, "assemble"); os.makedirs(AS, exist_ok=True)
REJOUE = {k: k - 28 for k in range(57, 78)}  # 57..77 <- 29..49

def charge(p): return np.array(Image.open(p).convert("RGB")).astype(np.float32)

def frames_clip(clip):
    d = os.path.join(ICI, "grok-frames", os.path.splitext(os.path.basename(clip))[0])
    if not glob.glob(f"{d}/*.png") or os.path.getmtime(clip) > os.path.getmtime(d):
        os.makedirs(d, exist_ok=True)
        for f in glob.glob(f"{d}/*.png"): os.remove(f)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-start_number", "0", f"{d}/%05d.png"], check=True)
    return sorted(glob.glob(f"{d}/*.png"))

def coefs(a, b): return [np.polyfit(a[..., c].ravel()[::7], b[..., c].ravel()[::7], 1) for c in range(3)]

images, journal = {}, []
for s in SEG:
    clip = os.path.join(ICI, f"clips/{s['id']}.mp4")
    if not os.path.exists(clip): journal.append(f"{s['id']}: pas de clip"); continue
    a, b = s["a"], s["b"]
    fr = frames_clip(clip); n = len(fr)
    i0, i1 = s.get("plage", [0, n - 1])
    ka, kb = charge(f"{ICI}/cles/cle-{s['ka']:05d}.png"), charge(f"{ICI}/cles/cle-{s['kb']:05d}.png")
    # géométrie et couleurs de départ mesurées sur l'image 0 du clip (celle qui part de la clé), même si la plage commence plus loin
    g0, g1 = charge(fr[0]), charge(fr[i1])
    p0, r0 = trouver(g0, ka)
    p1, r1 = trouver(g1, kb, depart=p0)
    if r1 < 0.5 or s.get("sans_recalage_fin"): p1 = p0  # fin de plan sur une coupure : pas de glissement vers la clé
    ca, cb = coefs(appliquer(g0, p0), ka), coefs(appliquer(g1, p1), kb)
    journal.append(f"{s['id']}: {n} images, plage {i0}-{i1}, debut corr {r0:.2f}, fin corr {r1:.2f}, "
                   f"decalage fin {np.round(p1 - p0, 2).tolist()}")
    force = {int(k): v for k, v in s.get("force", {}).items()}
    for k in range(a, b + 1 if s.get("dernier") else b):
        f = (T[k] - T[a]) / (T[b] - T[a])
        g = appliquer(charge(fr[force.get(k, int(round(i0 + f * (i1 - i0))))]), (1 - f) * p0 + f * p1)
        out = np.empty_like(g)
        for c in range(3):
            pa, pb = ca[c], cb[c]
            out[..., c] = ((1 - f) * pa[0] + f * pb[0]) * g[..., c] + ((1 - f) * pa[1] + f * pb[1])
        images[k] = out
for k, src in REJOUE.items():
    if src in images: images[k] = images[src]
print("\n".join(journal))
manque = [k for k in range(N) if k not in images]
for k in manque:
    p = f"{ICI}/cles/cle-{REJOUE.get(k, k):05d}.png"
    images[k] = charge(p) if os.path.exists(p) else np.zeros((H, W, 3), np.float32)
if manque: print("images sans clip (cle ou noir) :", manque)
for k in range(N):
    Image.fromarray(np.clip(images[k], 0, 255).astype(np.uint8)).save(f"{AS}/{k:05d}.png")

webp = os.path.join(ICI, "../tdl-video-W6-grok.webp")
cmd = ["img2webp", "-loop", "0", "-lossy", "-q", "80", "-m", "4"]
for k in range(N): cmd += ["-d", str(DUR[k]), f"{AS}/{k:05d}.png"]
subprocess.run(cmd + ["-o", webp], check=True, capture_output=True)
liste = os.path.join(ICI, "concat.txt")
with open(liste, "w") as fh:
    for k in range(N): fh.write(f"file '{AS}/{k:05d}.png'\nduration {DUR[k]/1000:.3f}\n")
    fh.write(f"file '{AS}/{N-1:05d}.png'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste,
                "-vf", "pad=400:712:0:0,fillborders=bottom=1:mode=smear,fps=100", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                "-t", f"{sum(DUR)/1000:.2f}", "-movflags", "+faststart", os.path.join(ICI, "../tdl-video-W6-grok.mp4")], check=True)
print("ok", webp)
