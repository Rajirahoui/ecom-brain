"""Assemble W4-grok : segments Grok recalés sur le temps du GIF, SANS AUCUN TEXTE.
Usage : python3 assembler.py
Entrées : segments.json (a, b, clip, dernier, force) ; cles/cle-NNNNN.png ; ../_source/durees.json
Sorties : assemble/NNNNN.png (161 images 400x711), ../tdl-video-W4-grok.webp et .mp4
'force' (facultatif) : {"k": indice_image_grok} pour imposer l'image du clip utilisée à l'image k du GIF
(raccord : si Grok n'atteint pas la clé de fin, on prend une image plus tardive du clip)."""
import json, os, subprocess, glob, sys
import numpy as np
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from recalage import trouver, appliquer

W, H, N = 400, 711, 161
DUR = json.load(open(os.path.join(ICI, "../_source/durees.json")))
T = np.concatenate([[0], np.cumsum(DUR)[:-1]])  # début de chaque image (ms)
SEG = json.load(open(os.path.join(ICI, "segments.json")))
AS = os.path.join(ICI, "assemble"); os.makedirs(AS, exist_ok=True)

def charge(p):
    return np.array(Image.open(p).convert("RGB")).astype(np.float32)

def frames_clip(clip):
    d = os.path.join(ICI, "grok-frames", os.path.splitext(os.path.basename(clip))[0])
    src = os.path.join(ICI, clip)
    if not glob.glob(f"{d}/*.png") or os.path.getmtime(src) > os.path.getmtime(d):
        os.makedirs(d, exist_ok=True)
        for f in glob.glob(f"{d}/*.png"): os.remove(f)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-start_number", "0", f"{d}/%05d.png"], check=True)
    return sorted(glob.glob(f"{d}/*.png"))

def coefs(a, b):
    return [np.polyfit(a[..., c].ravel()[::7], b[..., c].ravel()[::7], 1) for c in range(3)]

images, journal = {}, []
for s in SEG:
    a, b = s["a"], s["b"]
    fr = frames_clip(s["clip"])
    n = len(fr)
    force = {int(k): v for k, v in s.get("force", {}).items()}
    ka, kb = charge(f"{ICI}/cles/cle-{a:05d}.png"), charge(f"{ICI}/cles/cle-{b:05d}.png")
    fin = force.get(b, n - 1) if s.get("dernier") else n - 1
    g0, g1 = charge(fr[0]), charge(fr[fin])
    p0, r0 = trouver(g0, ka)
    p1, r1 = trouver(g1, kb, depart=p0)
    if r1 < 0.5:  # dernière image trop loin de la clé : pas de correction hasardeuse
        p1 = p0
    ca, cb = coefs(appliquer(g0, p0), ka), coefs(appliquer(g1, p1), kb)
    journal.append(f"{s['id']}: {n} images, debut corr {r0:.2f}, fin corr {r1:.2f}, decalage fin {np.round(p1 - p0, 2).tolist()}")
    for k in range(a, b + 1 if s.get("dernier") else b):
        f = (T[k] - T[a]) / (T[b] - T[a])
        g = appliquer(charge(fr[force.get(k, int(round(f * (n - 1))))]), (1 - f) * p0 + f * p1)
        out = np.empty_like(g)
        for c in range(3):
            pa, pb = ca[c], cb[c]
            out[..., c] = ((1 - f) * pa[0] + f * pb[0]) * g[..., c] + ((1 - f) * pa[1] + f * pb[1])
        images[k] = out
# balle en trop (Grok) : petite tache ronde rouge-brun dans une zone, remplacée par la moquette de la clé
from scipy import ndimage as ndi
for s in SEG:
    nb = s.get("sans_balle")
    if not nb: continue
    x0, y0, x1, y1 = nb["zone"]; ref = charge(f"{ICI}/cles/cle-{nb['cle']:05d}.png")
    for k in nb["images"]:
        im = images[k]; R_, G_, B_ = im[..., 0], im[..., 1], im[..., 2]
        m = (R_ - G_ > 40) & (R_ - B_ > 45) & (R_ > 95)
        zone = np.zeros_like(m); zone[y0:y1, x0:x1] = True; m &= zone
        # ouverture par un disque : la corde fine (<= 3 px) disparaît du masque, seule la balle ronde reste
        disque = np.hypot(*np.mgrid[-2:3, -2:3]) <= 2.2
        coeur = ndi.binary_opening(m, structure=disque)
        lab, n = ndi.label(coeur); garde = np.zeros_like(m)
        for j in range(1, n + 1):
            c = lab == j
            if c.sum() >= 6: garde |= c
        garde = ndi.binary_dilation(garde, iterations=1) & m | garde
        if not garde.any():
            journal.append(f"sans_balle img {k}: rien"); continue
        zone_p = ndi.binary_dilation(garde, iterations=3)
        # recalage local de la clé sur l'image (fenêtre autour de la tache, tache exclue) pour éviter une plinthe fantôme
        ys, xs = np.where(zone_p)
        fy = slice(max(0, ys.min() - 35), min(711, ys.max() + 35)); fx = slice(max(0, xs.min() - 35), min(400, xs.max() + 35))
        hors = ~zone_p[fy, fx]
        meil = None
        for dy in range(-6, 7):
            for dx in range(-6, 7):
                sh = np.roll(np.roll(ref, dy, 0), dx, 1)
                e = float(np.abs(sh[fy, fx] - im[fy, fx]).mean(axis=2)[hors].mean())
                if meil is None or e < meil[0]: meil = (e, dy, dx)
        sh = np.roll(np.roll(ref, meil[1], 0), meil[2], 1)
        a = np.clip(ndi.gaussian_filter(zone_p.astype(np.float32), 1.5) * 1.5, 0, 1)[..., None]
        images[k] = im * (1 - a) + sh * a
        journal.append(f"sans_balle img {k}: {int(garde.sum())} px, decalage cle {meil[1]},{meil[2]}")
print("\n".join(journal))
manque = [k for k in range(N) if k not in images]
assert not manque, f"images sans segment : {manque}"
for k in range(N):
    Image.fromarray(np.clip(images[k], 0, 255).astype(np.uint8)).save(f"{AS}/{k:05d}.png")

webp = os.path.join(ICI, "../tdl-video-W4-grok.webp")
cmd = ["img2webp", "-loop", "0", "-lossy", "-q", "80", "-m", "4"]
for k in range(N):
    cmd += ["-d", str(DUR[k]), f"{AS}/{k:05d}.png"]
subprocess.run(cmd + ["-o", webp], check=True, capture_output=True)
liste = os.path.join(ICI, "concat.txt")
with open(liste, "w") as fh:
    for k in range(N):
        fh.write(f"file '{AS}/{k:05d}.png'\nduration {DUR[k]/1000:.3f}\n")
    fh.write(f"file '{AS}/{N-1:05d}.png'\n")
# H.264 exige une hauteur paire : 400x712 (étirement de 1 px, aucune bande noire)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste,
                "-vf", "scale=400:712:flags=lanczos,fps=100", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                "-t", f"{sum(DUR)/1000:.3f}", "-movflags", "+faststart", os.path.join(ICI, "../tdl-video-W4-grok.mp4")], check=True)
print("ok", webp)
