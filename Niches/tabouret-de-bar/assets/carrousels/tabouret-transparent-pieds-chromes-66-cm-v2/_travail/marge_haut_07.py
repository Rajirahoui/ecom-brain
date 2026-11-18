# Image 7, essai 3 (le bon : X diagonal, coupé à droite et en bas) : le haut du dossier est à 4 % du bord, pour 12 % demandés.
# L'image est réduite à 0,92 en gardant son coin bas droit au coin bas droit : la coupe à droite et en bas reste, une bande
# blanche s'ajoute en haut et à gauche (haut du dossier vers 12 %). Fond poussé à 255 à partir de 250, comme _travail/marges.py
# (l'intérieur de la coque, 242 à 245, n'est pas touché). Original : _travail/07-gros-plan-dossier-assise-brut.png.
# Usage (depuis le dossier v2) : python3 _travail/marge_haut_07.py
import shutil
from pathlib import Path
from PIL import Image
nom = '07-gros-plan-dossier-assise'; F = 0.92
src = Path(f'{nom}.png'); brut = Path(f'_travail/{nom}-brut.png')
if not brut.exists(): shutil.copy(src, brut)
im = Image.open(brut).convert('RGB'); W, H = im.size; px = im.load()
for y in range(H):
    for x in range(W):
        if min(px[x, y]) >= 250: px[x, y] = (255, 255, 255)
pt = im.resize((round(W * F), round(H * F)), Image.LANCZOS)
toile = Image.new('RGB', (W, H), (255, 255, 255)); toile.paste(pt, (W - pt.width, H - pt.height))
toile.save(src)
print(nom, 'boîte', toile.convert('L').point(lambda v: 255 if v < 235 else 0).getbbox())
