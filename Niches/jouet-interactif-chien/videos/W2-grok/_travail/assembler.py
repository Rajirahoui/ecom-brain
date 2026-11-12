"""Assemble W2-grok : segments Grok recalés sur le temps du GIF, légendes d'origine recollées.
Usage : python3 assembler.py
Entrées : segments.json (a, b, clip) ; cles/cle-NNNNN.png ; ../_source/frames-gif ; ../_source/durees.json
Sorties : assemble/NNNNN.png (110 images 400x711), ../tdl-video-W2-grok.webp et .mp4"""
import json, os, subprocess, glob
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "../_source/frames-gif")
W, H, N = 400, 711, 110
DUR = json.load(open(os.path.join(ICI, "../_source/durees.json")))
T = np.concatenate([[0], np.cumsum(DUR)[:-1]])  # début de chaque image (ms)
SEG = json.load(open(os.path.join(ICI, "segments.json")))
AS = os.path.join(ICI, "assemble"); os.makedirs(AS, exist_ok=True)

def charge(p):
    return np.array(Image.open(p).convert("RGB")).astype(np.float32)

import sys
sys.path.insert(0, ICI)
from recalage import trouver, appliquer

def frames_clip(clip):
    """images du clip Grok à sa résolution native (416x752)"""
    d = os.path.join(ICI, "grok-frames", os.path.splitext(os.path.basename(clip))[0])
    if not glob.glob(f"{d}/*.png"):
        os.makedirs(d, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-start_number", "0", f"{d}/%05d.png"], check=True)
    return sorted(glob.glob(f"{d}/*.png"))

def coefs(a, b):
    """régression par canal a -> b (couleurs du clip ramenées à celles de l'image clé)"""
    return [np.polyfit(a[..., c].ravel()[::7], b[..., c].ravel()[::7], 1) for c in range(3)]

# image Grok imposée avant un raccord (contrôle omar, essai 2) : se rapprocher de la clé suivante
FORCE = {45: 23, 89: 23, 97: 23}
images, journal = {}, []
ST = os.path.join(ICI, 'sans-texte'); os.makedirs(ST, exist_ok=True)
deja = len(glob.glob(f'{ST}/*.png')) == N
if deja:
    images = {k: charge(f'{ST}/{k:05d}.png') for k in range(N)}
for s in ([] if deja else SEG):
    a, b, clip = s["a"], s["b"], s["clip"]
    fr = frames_clip(os.path.join(ICI, clip))
    n = len(fr)
    ka, kb = charge(f"{ICI}/cles/cle-{a:05d}.png"), charge(f"{ICI}/cles/cle-{b:05d}.png")
    g0, g1 = charge(fr[0]), charge(fr[-1])
    # géométrie : 1re image Grok -> clé a, dernière -> clé b ; correction progressive entre les deux
    p0, r0 = trouver(g0, ka)
    p1, r1 = trouver(g1, kb, depart=p0)
    if r1 < 0.5:  # dernière image trop loin de la clé : pas de correction hasardeuse
        p1 = p0
    ca, cb = coefs(appliquer(g0, p0), ka), coefs(appliquer(g1, p1), kb)
    journal.append(f"{s['id']}: {n} images, debut corr {r0:.2f}, fin corr {r1:.2f}, "
                   f"decalage fin {np.round(p1 - p0, 2).tolist()}")
    dern = s.get("dernier", False)  # dernier segment du plan : on garde aussi l'image b
    for k in range(a, b + 1 if dern else b):
        f = (T[k] - T[a]) / (T[b] - T[a])
        g = appliquer(charge(fr[FORCE.get(k, int(round(f * (n - 1))))]), (1 - f) * p0 + f * p1)
        out = np.empty_like(g)
        for c in range(3):
            pa, pb = ca[c], cb[c]
            out[..., c] = ((1 - f) * pa[0] + f * pb[0]) * g[..., c] + ((1 - f) * pa[1] + f * pb[1])
        images[k] = out
print("\n".join(journal))
# images clés seules (gros plan final de 2 images)
for k in range(N):
    if k not in images:
        images[k] = charge(f"{ICI}/cles/cle-{k:05d}.png")
if not deja:
    for k in range(N):
        Image.fromarray(np.clip(images[k], 0, 255).astype(np.uint8)).save(f'{ST}/{k:05d}.png')

# légendes d'origine : lettres (blanc fixe sur toute leur durée) remplacées, contour sombre en « obscurcir »
S = {k: charge(f"{SRC}/{k:05d}.jpg") for k in range(N)}
groupes = {(0, 0): None, (4, 59): None, (60, 104): None, (105, 109): None}
for (a, b) in groupes:
    tous = np.all([S[k].min(axis=2) > (215 if a == b else 200) for k in range(a, b + 1)], axis=0)
    m = tous
    if a != b:
        ys, xs = np.where(tous); cadre = np.zeros_like(tous)
        cadre[ys.min() - 3:ys.max() + 4, xs.min() - 3:xs.max() + 4] = True
        frac = np.mean([S[k].min(axis=2) > 190 for k in range(a, b + 1)], axis=0)
        m = (tous | (frac >= 0.85)) & cadre
    if a == 105:  # « 10/10 » : intérieur des zéros repris aussi
        m = ndi.binary_fill_holes(ndi.binary_dilation(m, iterations=1))
    if a == b:  # « Throws itself » : une seule image, bande de la légende
        bande = np.zeros_like(m); bande[338:372, 100:300] = True
        sk = S[0]
        main = (sk[..., 0] - sk[..., 2] > 45) & (sk[..., 0] > 170)  # émoji main (couleur peau)
        emo = np.zeros_like(m); emo[330:374, 255:300] = True
        m = (m & bande) | ndi.binary_closing(main & emo, iterations=2)
    groupes[(a, b)] = m
# 12-11 : Raji veut la vidéo SANS texte. Légendes recollées seulement avec TEXTE=1.
TEXTE = os.environ.get('TEXTE', '0') == '1'
for k in range(N):
    out = images[k]
    for (a, b), m in groupes.items():
        if TEXTE and a <= k <= b:
            src = S[k]
            mn, mx = src.min(axis=2), src.max(axis=2)
            # lettres + leurs pixels gris clairs (barre fine des « e ») de CETTE image, sans le crème du chien
            coeur = ndi.binary_dilation(m, iterations=1) | (ndi.binary_dilation(m, iterations=2) & (mn > 150) & (mx - mn < 35))
            anneau = ndi.binary_dilation(m, iterations=3) & ~coeur
            src = S[k]
            out[coeur] = src[coeur]
            lum_o, lum_s = out.mean(axis=2), src.mean(axis=2)
            sombre = anneau & (lum_s < lum_o)
            out[sombre] = src[sombre]
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(f"{AS}/{k:05d}.png")

# WebP animé (durées du GIF) et MP4 (400x712 : H.264 exige une hauteur paire)
webp = os.path.join(ICI, "../tdl-video-W2-grok.webp")
cmd = ["img2webp", "-loop", "0", "-lossy", "-q", "80", "-m", "4"]
for k in range(N):
    cmd += ["-d", str(DUR[k]), f"{AS}/{k:05d}.png"]
subprocess.run(cmd + ["-o", webp], check=True, capture_output=True)
liste = os.path.join(ICI, "concat.txt")
with open(liste, "w") as fh:
    for k in range(N):
        fh.write(f"file '{AS}/{k:05d}.png'\nduration {DUR[k]/1000:.3f}\n")
    fh.write(f"file '{AS}/{N-1:05d}.png'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste,
                "-vf", "pad=400:712:0:0,fps=100", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                "-t", "7.34", "-movflags", "+faststart", os.path.join(ICI, "../tdl-video-W2-grok.mp4")], check=True)
print("ok", webp)
