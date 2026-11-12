"""W1 « vrai jouet », méthode exacte sans crédit : le jouet du GIF (même pixels, même position, même taille,
même trajectoire, mêmes occultations) reçoit les couleurs du vrai jouet de la référence (pub 1, 48,5 s) :
balle et corde rouge vif (teinte ~352°, saturation ~0,95), capot transparent sans voile rose.
Base : ../W1-exact/_travail/creme-png (chien crème exact). Seuls les pixels rouges/rosés du jouet, dans le
masque SAM2 du jouet (_travail/masques-jouet), changent ; le parquet (teinte 15-35°) n'est jamais touché.
Usage : python3 recolorer_jouet.py -> _travail/assemble/*.png, tdl-video-W1-jouet.webp, tdl-video-W1-jouet.mp4"""
import json, os, subprocess
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ICI = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(ICI, "../W1-exact/_travail")
TR = os.path.join(ICI, "_travail")
AS = f"{TR}/assemble"; os.makedirs(AS, exist_ok=True)
N = 127
H_CIBLE = 352.0 / 360.0          # teinte du rouge de la référence (RGB médian balle 160,1,22)
S_CIBLE = 0.95

def rgb2hsv(x):
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    mx = x.max(-1); mn = x.min(-1); d = mx - mn
    h = np.zeros_like(mx)
    m = d > 1e-6
    rr = m & (mx == r); gg = m & (mx == g) & ~rr; bb = m & ~rr & ~gg
    h[rr] = ((g - b)[rr] / d[rr]) % 6
    h[gg] = (b - r)[gg] / d[gg] + 2
    h[bb] = (r - g)[bb] / d[bb] + 4
    h = h / 6.0
    s = np.where(mx > 1e-6, d / np.maximum(mx, 1e-6), 0)
    return h, s, mx

def hsv2rgb(h, s, v):
    i = np.floor(h * 6).astype(int) % 6
    f = h * 6 - np.floor(h * 6)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    out = np.zeros(h.shape + (3,))
    for k, (a, b, c) in enumerate([(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]):
        m = i == k
        out[m] = np.stack([a[m], b[m], c[m]], -1)
    return out

def recolorer(rgb, masque, chien, remplir_balle=True):
    x = rgb.astype(np.float64) / 255
    # tramage du GIF lissé avant de décider (sinon rouge moucheté)
    lisse = np.stack([ndi.gaussian_filter(x[..., c], 0.9) for c in range(3)], -1)
    h, s, v = rgb2hsv(lisse)
    md = ndi.binary_dilation(masque, iterations=1)
    anneau = ndi.binary_dilation(masque, iterations=7) & ~ndi.binary_dilation(masque, iterations=3) & ~chien
    parquet = np.median(lisse[anneau], 0) if anneau.sum() > 20 else np.median(lisse[~chien], 0)
    ecart = np.sqrt(((lisse - parquet) ** 2).sum(-1)) * 255                    # distance au parquet local
    # pixel du jouet = différent du parquet local ET plus rouge que lui (l'ombre du parquet garde sa teinte)
    w = np.clip(ndi.gaussian_filter(md.astype(float), 0.6) * 1.2, 0, 1)
    h_parquet = rgb2hsv(parquet[None, None, :])[0][0, 0]
    dh = ((h_parquet - h + 0.5) % 1.0 - 0.5) * 360                              # >0 : plus rouge que le parquet
    t = np.clip((ecart - 12) / 28, 0, 1)
    r = np.clip((dh - 3) / 7, 0, 1) * np.clip((s - 0.12) / 0.08, 0, 1)
    w_capot = np.clip((v - 0.68) / 0.08, 0, 1) * np.clip((0.40 - s) / 0.08, 0, 1) * t   # plastique clair
    chien_d = ndi.binary_dilation(chien, iterations=1)
    hd = np.minimum(np.abs(h - H_CIBLE), 1 - np.abs(h - H_CIBLE)) * 360
    rougeatre = np.clip((28 - hd) / 10, 0, 1) * np.clip((s - 0.22) / 0.1, 0, 1)
    # partie épaisse du masque = la balle : remplie en rouge plein (la palette du GIF l'a souvent rendue couleur parquet)
    yy, xx = np.mgrid[-3:4, -3:4]; disque = (xx ** 2 + yy ** 2) <= 10
    balle = ndi.binary_opening(masque, structure=disque) if remplir_balle else np.zeros_like(masque)
    lab, nb = ndi.label(balle)                       # une balle est ronde : on écarte les morceaux de corde allongés
    for k in range(1, nb + 1):
        ys, xs = np.where(lab == k)
        if len(ys) < 5: balle[lab == k] = False; continue
        val = np.linalg.eigvalsh(np.cov(np.stack([xs, ys])))
        if np.sqrt(val[1] / max(val[0], 1e-6)) > 2.0: balle[lab == k] = False
    w_balle = np.clip(ndi.gaussian_filter(balle.astype(float), 0.6) * 1.3, 0, 1) * md
    w_cap_b = np.clip((v - 0.68) / 0.08, 0, 1) * np.clip((0.40 - s) / 0.08, 0, 1)
    a_r = np.maximum(w * t * r * (1 - w_capot), w_balle * (1 - w_cap_b))
    a_r = np.where(chien_d, w * t * r * rougeatre, a_r)
    a_c = np.where(chien_d, 0, np.maximum(w * w_capot, w_balle * w_cap_b))
    a_r = np.clip(ndi.gaussian_filter(a_r, 0.5) * 1.15, 0, 1)
    # balle vue en anneau (centre couleur parquet dans le GIF) : on bouche le trou
    sel = (a_r > 0.4) | (a_c > 0.4)
    trous = ndi.binary_fill_holes(sel) & ~sel & md
    a_r = np.maximum(a_r, np.clip(ndi.gaussian_filter(trous.astype(float), 0.5) * 1.3, 0, 1) * md)
    v_rouge = np.clip(v * 1.10, 0.30, 0.78)
    rouge_rgb = hsv2rgb(np.full_like(h, H_CIBLE), np.full_like(s, S_CIBLE), v_rouge)
    capot_rgb = hsv2rgb(h, s * 0.15, np.clip(v * 1.03, 0, 1))
    out = x * (1 - a_r[..., None]) + rouge_rgb * a_r[..., None]
    out = out * (1 - a_c[..., None]) + capot_rgb * a_c[..., None]
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8), float(a_r.sum())

# relevé à l'œil sur les planches de contrôle (zoom x3, toutes les images du jouet)
ECLAIRS = {11, 89}          # jouet presque invisible, seul sur sa séquence : on garde l'origine
FUITE_PARQUET = {37}        # le masque SAM2 déborde sur le parquet : pas de remplissage de balle
stats = []
for n in range(N):
    base = np.array(Image.open(f"{EX}/creme-png/{n:05d}.png").convert("RGB"))
    p = f"{TR}/masques-jouet/{n:05d}.png"
    masque = (np.array(Image.open(p)) > 127) if os.path.exists(p) else np.zeros(base.shape[:2], bool)
    chien = np.array(Image.open(f"{EX}/masques-chien/{n:05d}.png")) > 127
    if n in ECLAIRS: masque = np.zeros_like(masque)        # jouet quasi invisible sur 1 image : pas d'éclair rouge
    if masque.any():
        out, poids = recolorer(base, masque, chien, remplir_balle=n not in FUITE_PARQUET)
    else:
        out, poids = base, 0.0
    Image.fromarray(out).save(f"{AS}/{n:05d}.png")
    stats.append((n, int(masque.sum()), round(poids, 1)))
json.dump(stats, open(f"{TR}/stats-recolor.json", "w"))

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
print("images avec jouet :", sum(1 for s in stats if s[1]), "| sans pixel recoloré malgré un masque :",
      [s[0] for s in stats if s[1] and s[2] < 5])
