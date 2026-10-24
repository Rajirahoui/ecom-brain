"""Planche de contact d'un carrousel (assets/<dossier>/_planche.jpg) + controle des doublons md5.

Usage : python3 outils/planche_carrousel.py <dossier>
"""
import hashlib
import sys
from pathlib import Path
from PIL import Image, ImageDraw

d = Path(__file__).resolve().parents[2] / "assets" / sys.argv[1]
fs = sorted(d.glob("[0-9]*.png"))
md5 = [hashlib.md5(f.read_bytes()).hexdigest() for f in fs]
assert len(set(md5)) == len(md5), "doublon dans la serie"
W, G = 420, 10
pl = Image.new("RGB", (W * 4 + G * 5, (W + G) * -(-len(fs) // 4) + G), "#FBF8F2")
dr = ImageDraw.Draw(pl)
for i, f in enumerate(fs):
    x, y = G + (i % 4) * (W + G), G + (i // 4) * (W + G)
    pl.paste(Image.open(f).convert("RGB").resize((W, W)), (x, y))
    dr.rectangle([x, y, x + 28, y + 22], fill="#3D6A8E")
    dr.text((x + 8, y + 5), f.name[:2], fill="white")
pl.save(d / "_planche.jpg", quality=88)
print(len(fs), "images, aucun doublon :", d / "_planche.jpg")
