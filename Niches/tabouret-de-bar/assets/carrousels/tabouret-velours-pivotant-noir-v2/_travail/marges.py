# Remet de la marge blanche autour des vues sur fond blanc que Codex a cadrées trop serré (85 à 98 % de la hauteur, 75 % demandés).
# Copie de ../../tabouret-velours-pivotant-gris-v2/_travail/marges.py (18-11, image 9 du dos corrigé), elle-même copie de ../../tabouret-transparent-pieds-chromes-66-cm-v2/_travail/marges.py (lui-même repris du cannage) ; cible 0,80 (consigne du 18-11 : « vers 80 % »).
# Comme le simili marron (../../tabouret-simili-cuir-marron-v2/README.md, « Marges blanches ») : les blancs de 240 et plus sont
# poussés à 255 pour qu'aucun cadre ne se voie, puis l'image est réduite pour que le tabouret prenne CIBLE de la hauteur,
# et recollée sur une toile blanche, tabouret recentré verticalement. L'original est gardé en _travail/<nom>-brut.png.
# Usage (depuis le dossier v2) : python3 _travail/marges.py <nom sans .png> [cible, 0.78 par défaut]
import sys, shutil
from pathlib import Path
from PIL import Image
nom = sys.argv[1]; CIBLE = float(sys.argv[2]) if len(sys.argv) > 2 else 0.80
src = Path(f'{nom}.png'); brut = Path(f'_travail/{nom}-brut.png')
if not brut.exists(): shutil.copy(src, brut)
# Velours noir (copie du gris profond, 18-11), rien de très clair sur le tabouret : seuil du cannage (240), au lieu des 250 du transparent.
BLANC = 240
im = Image.open(brut).convert('RGB'); W, H = im.size
px = im.load()
for y in range(H):
    for x in range(W):
        p = px[x, y]
        if min(p) >= BLANC: px[x, y] = (255, 255, 255)
bb = im.convert('L').point(lambda v: 255 if v < 235 else 0).getbbox()
f = CIBLE * H / (bb[3] - bb[1])
pt = im.resize((round(W * f), round(H * f)), Image.LANCZOS)
toile = Image.new('RGB', (W, H), (255, 255, 255))
x0 = (W - pt.width) // 2
y0 = round(H / 2 - (bb[1] + bb[3]) / 2 * f)          # centre vertical du tabouret au milieu
toile.paste(pt, (x0, y0))
toile.save(src)
print(nom, f'réduction {f:.3f}', 'boîte', bb, '->', toile.convert('L').point(lambda v: 255 if v < 235 else 0).getbbox())
