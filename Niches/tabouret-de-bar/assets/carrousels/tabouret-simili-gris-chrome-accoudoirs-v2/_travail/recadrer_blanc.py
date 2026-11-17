# Recadre une vue sur fond blanc dont le produit touche presque le cadre (08 et 09 sortent à 96-98 % de la hauteur) :
# l'image entière est réduite pour que le produit fasse 86 % de la hauteur, puis centrée sur un fond blanc.
# L'original est gardé dans _travail/<nom>-brut.png.
import sys, shutil
from pathlib import Path
from PIL import Image
for f in sys.argv[1:]:
    p = Path(f); brut = p.parent / '_travail' / (p.stem + '-brut.png')
    if not brut.exists(): shutil.copy(p, brut)
    im = Image.open(brut).convert('RGB'); W, H = im.size
    bb = im.convert('L').point(lambda v: 255 if v < 240 else 0).getbbox()
    s = 0.86 * H / (bb[3] - bb[1])
    if s >= 1: print(p.name, 'déjà assez petit'); continue
    r = im.resize((round(W * s), round(H * s)), Image.LANCZOS)
    cx, cy = (bb[0] + bb[2]) / 2 * s, (bb[1] + bb[3]) / 2 * s
    out = Image.new('RGB', (W, H), (255, 255, 255))
    out.paste(r, (round(W / 2 - cx), round(H / 2 - cy)))
    out.save(p); print(p.name, 'échelle', round(s, 3))
