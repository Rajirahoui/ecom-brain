"""planche.py <dossier carrousel> [sortie.jpg] [--cote N] : planche 4 colonnes des NN-*.png (ou des fichiers donnés)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
args = [a for a in sys.argv[1:] if not a.startswith('--')]
cote = 400
for a in sys.argv[1:]:
    if a.startswith('--cote='): cote = int(a.split('=')[1])
d = Path(args[0])
out = Path(args[1]) if len(args) > 1 else d / 'planche-contact.jpg'
imgs = sorted(p for p in d.glob('[0-9][0-9]-*.png'))
cols = 4; rows = (len(imgs) + cols - 1) // cols; m = 8
W = cols * cote + (cols + 1) * m; H = rows * cote + (rows + 1) * m
pl = Image.new('RGB', (W, H), 'white')
for i, p in enumerate(imgs):
    im = Image.open(p).convert('RGB'); im.thumbnail((cote, cote))
    x = m + (i % cols) * (cote + m); y = m + (i // cols) * (cote + m)
    pl.paste(im, (x + (cote - im.width) // 2, y + (cote - im.height) // 2))
pl.save(out, quality=88)
print(out, len(imgs), 'images')
