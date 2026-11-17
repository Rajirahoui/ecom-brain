# Remplace la prise de l'image 12 (fond essai 2 : ronde à deux trous mais à griffes de terre en haut et en bas, modèle allemand)
# par la prise française (broche de terre en haut, rien en bas) que le moteur a dessinée dans 01-ilot-deux-tabourets.png (essai 3),
# même décor D19, même mur de briques au-dessus du plan du fond. Deux fonds de l'image 12 ont donné la prise allemande
# (brief § 5 : la prise seule est reprise en PIL). Copie de ../../tabouret-velours-noir-accoudoirs-60-cm-v2/_travail/prise_francaise.py,
# coordonnées mesurées (pixels clairs de la plaque) : plaque française x 1036-1091, y 122-174 dans l'image 1 ;
# plaque allemande x 810-847, y 185-221 dans le fond de l'image 12.
# Usage : prise_francaise.py <12-fond-avis.png> <01-ilot-deux-tabourets.png> <sortie>
import sys
from PIL import Image, ImageFilter
SRC, DON, OUT = sys.argv[1:4]
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
CIBLE = (809, 184, 849, 223)              # plaque allemande dans le fond de l'image 12, avec 1 px de marge
PLAQUE = (1035, 121, 1093, 176)           # plaque française dans l'image 1, avec 1 px de marge
p = img.load()
ref = [p[x, y] for x in range(812, 816) for y in range(190, 216)]             # bord gauche de la plaque d'origine, uniforme
tr = [sum(c[i] for c in ref) / len(ref) for i in range(3)]
pl = don.crop(PLAQUE)
q = pl.load(); W, H = pl.size
bord = [q[x, y] for x in range(3, 7) for y in range(6, H - 6)]
m = [sum(c[i] for c in bord) / len(bord) for i in range(3)]
g = [tr[i] / max(m[i], 1) for i in range(3)]
for y in range(H):
    for x in range(W):
        q[x, y] = tuple(min(255, int(q[x, y][i] * g[i])) for i in range(3))
pl = pl.resize((CIBLE[2] - CIBLE[0], CIBLE[3] - CIBLE[1]), Image.LANCZOS)
masque = Image.new('L', pl.size, 0); masque.paste(255, (1, 1, pl.size[0] - 1, pl.size[1] - 1))
masque = masque.filter(ImageFilter.GaussianBlur(0.7))
img.paste(pl, CIBLE[:2], masque)
img.save(OUT)
