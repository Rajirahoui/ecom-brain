# Remet des marges blanches aux vues sur fond blanc que Codex cadre trop serré (93 à 98 % de la hauteur pour 75 % demandés),
# précision du coordinateur du 18-11. L'image est réduite pour que le tabouret occupe CIBLE de la hauteur, puis recentrée sur une
# toile de la couleur du fond (médiane des bords, 254 ou 255 : aucun cadre ne se voit). L'original est gardé en _travail/<nom>-brut.png.
# Usage : python3 _travail/marges.py <image.png> [cible=0.80]
import sys, shutil
from pathlib import Path
from PIL import Image
import numpy as np
src = Path(sys.argv[1]); CIBLE = float(sys.argv[2]) if len(sys.argv) > 2 else 0.80
brut = src.parent / '_travail' / (src.stem + '-brut.png')
if not brut.exists():
    shutil.copy(src, brut)
im = Image.open(brut).convert('RGB'); W, H = im.size; a = np.array(im)
bords = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
fond = tuple(int(v) for v in np.median(bords, axis=0))
ys, xs = np.where(a.min(axis=2) < 200)            # le tabouret (tubes et assise foncés), sans l'ombre douce
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
avant = (y1 - y0 + 1) / H
f = CIBLE / avant
if f >= 1:
    print(f'{src.name} : {avant:.0%} de la hauteur, rien à réduire'); sys.exit(0)
petit = im.resize((round(W * f), round(H * f)), Image.LANCZOS)
toile = Image.new('RGB', (W, H), fond)
cx, cy = (x0 + x1) / 2 * f, (y0 + y1) / 2 * f      # centre du tabouret dans l'image réduite
toile.paste(petit, (round(W / 2 - cx), round(H / 2 - cy)))
toile.save(src)
print(f'{src.name} : {avant:.0%} -> {CIBLE:.0%} de la hauteur (facteur {f:.3f}, fond {fond}), original : {brut.name}')
