"""planche_v2.py <dossier v2> : planche-contact.jpg 4 x 3 des 12 images NN-*.png du carrousel (PC, 21-11)."""
import sys
from pathlib import Path
from PIL import Image
d = Path(sys.argv[1]); fs = sorted(d.glob("[0-9][0-9]-*.png")); W = 400
p = Image.new("RGB", (W * 4, W * 3), "white")
for i, f in enumerate(fs[:12]):
    p.paste(Image.open(f).convert("RGB").resize((W, W)), ((i % 4) * W, (i // 4) * W))
p.save(d / "planche-contact.jpg", quality=85); print(d.name, len(fs), "images")
