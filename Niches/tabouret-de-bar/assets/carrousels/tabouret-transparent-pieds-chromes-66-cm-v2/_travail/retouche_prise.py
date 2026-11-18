# Images 1 (essai 2) et 12 : la prise est française (deux trous côte à côte, broche de terre en haut, vis au centre), mais le moteur
# a laissé de petites marques sur le bord de l'alvéole, à 3 h et à 6 h (3 à 5 px), sur les deux images. Pour qu'aucune ne se lise
# comme une griffe de prise allemande, chacune est recouverte par le bord d'alvéole voisin, pris le long du même arc.
# Originaux gardés : _travail/<nom>-avant-retouche.png. Coordonnées relevées au zoom sur une grille (18-11).
# Usage (depuis le dossier v2) : python3 _travail/retouche_prise.py 01-ilot-deux-tabourets | 12-situation
import shutil, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
# nom -> liste de ((zone à couvrir x0, y0, x1, y1), (décalage de la source dx, dy))
PATCHS = {
    '01-ilot-deux-tabourets': [((182, 464, 190, 471), (0, -7)),     # 3 h : bord pris juste au-dessus
                               ((164, 485, 173, 491), (-9, 0))],    # 6 h : bord pris juste à gauche
    '12-situation': [((1148, 431, 1155, 438), (0, -7)),             # 3 h : trait sur le bord, pris au-dessus
                     ((1124, 457, 1131, 465), (-8, 0))],            # 6 h : marque, prise juste à gauche
}
nom = sys.argv[1]
src = Path(f'{nom}.png'); avant = Path(f'_travail/{nom}-avant-retouche.png')
if not avant.exists(): shutil.copy(src, avant)
im = Image.open(avant).convert('RGB')
for (x0, y0, x1, y1), (dx, dy) in PATCHS[nom]:
    morceau = im.crop((x0 + dx, y0 + dy, x1 + dx, y1 + dy))
    m = Image.new('L', morceau.size, 0); ImageDraw.Draw(m).ellipse([1, 1, morceau.width - 2, morceau.height - 2], fill=255)
    im.paste(morceau, (x0, y0), m.filter(ImageFilter.GaussianBlur(1)))
im.save(src)
print('retouché', src)
