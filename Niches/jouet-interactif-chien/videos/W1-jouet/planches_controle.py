"""Planches de contrôle : GIF d'origine | résultat aux mêmes images, plein cadre + zoom x4 sur le jouet.
Usage : python3 planches_controle.py n1 n2 …   -> _controle/planche-jouet.jpg, _controle/planche-entiere-*.jpg"""
import os, sys, glob
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

ICI = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(ICI, "../W1-exact/_travail")
TR = os.path.join(ICI, "_travail")
CT = os.path.join(ICI, "_controle"); os.makedirs(CT, exist_ok=True)
instants = [int(x) for x in sys.argv[1:]]

def centre_jouet(n):
    p = f"{TR}/masques-jouet/{n:05d}.png"
    m = np.array(Image.open(p)) > 127 if os.path.exists(p) else None
    if m is None or not m.any(): return (200, 500)
    ys, xs = np.where(m); return (int(np.median(xs)), int(np.median(ys)))

def etiq(im, t):
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 8 * len(t) + 6, 16], fill="black"); d.text((3, 3), t, fill="yellow"); return im

# 1) zoom x4 sur le jouet : 3 colonnes (origine | résultat | crème avant jouet)
R, Z = 50, 4
lignes = []
for n in instants:
    x, y = centre_jouet(n)
    box = (x - R, y - R, x + R, y + R)
    o = Image.open(f"{EX}/frames-gif/{n:05d}.jpg").convert("RGB").crop(box).resize((2 * R * Z,) * 2, Image.LANCZOS)
    r = Image.open(f"{TR}/assemble/{n:05d}.png").convert("RGB").crop(box).resize((2 * R * Z,) * 2, Image.LANCZOS)
    lignes.append((etiq(o, f"origine {n}"), etiq(r, f"resultat {n}")))
c = 2 * R * Z
s = Image.new("RGB", (2 * c, c * len(lignes)), "white")
for i, (o, r) in enumerate(lignes): s.paste(o, (0, i * c)); s.paste(r, (c, i * c))
# découpe en planches de 4 lignes max
for k in range(0, len(lignes), 4):
    s.crop((0, k * c, 2 * c, min(len(lignes), k + 4) * c)).save(f"{CT}/planche-jouet-{k // 4 + 1}.jpg", quality=88)

# 2) plein cadre origine | résultat, 4 instants par planche
for k in range(0, len(instants), 4):
    lot = instants[k:k + 4]
    s = Image.new("RGB", (800 * len(lot) // 1, 711), "white") if False else Image.new("RGB", (400 * 2 * len(lot), 711), "white")
    for j, n in enumerate(lot):
        s.paste(etiq(Image.open(f"{EX}/frames-gif/{n:05d}.jpg").convert("RGB"), f"origine {n}"), (800 * j, 0))
        s.paste(etiq(Image.open(f"{TR}/assemble/{n:05d}.png").convert("RGB"), f"resultat {n}"), (800 * j + 400, 0))
    s.save(f"{CT}/planche-entiere-{k // 4 + 1}.jpg", quality=85)
print("planches :", sorted(os.path.basename(p) for p in glob.glob(f"{CT}/planche-*.jpg")))
