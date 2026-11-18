# Remplace la prise du fond de l'image 12 (essai 1 : deux trous l'un au-dessus de l'autre et deux points sur les côtés, pas française)
# par la prise française (deux trous côte à côte, broche de terre en haut) que le moteur a dessinée dans 01-ilot-deux-tabourets.png,
# même décor D20, même mur blanc. Deux fonds ont raté la prise (essai 2 : quatre trous, sur le flanc de l'îlot), brief § 5 :
# la prise seule est reprise. Copie de ../../tabouret-velours-noir-accoudoirs-60-cm-v2/_travail/prise_francaise.py.
# La plaque de l'image 1 est sur un mur plus clair : chaque ligne est ramenée à la teinte de la plaque d'origine.
# Usage : prise_francaise.py <12-fond-avis essai 1> <01-ilot-deux-tabourets.png> <sortie>
import sys
from PIL import Image, ImageFilter
SRC, DON, OUT = sys.argv[1:4]
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
CIBLE = (1145, 296, 1202, 356)            # plaque à remplacer dans le fond 12 (mesurée : x 1145-1201, y 296-355)
PLAQUE = (1164, 642, 1227, 704)           # plaque française dans l'image 1 (x 1164-1226, y 642-703)
p = img.load()
ref = [p[x, y] for x in range(1147, 1153) for y in range(302, 350)]           # bord gauche de la plaque d'origine, uniforme
tr = [sum(c[i] for c in ref) / len(ref) for i in range(3)]
pl = don.crop(PLAQUE); q = pl.load(); W, H = pl.size
for y in range(H):
    bord = [q[x, y] for x in list(range(3, 7)) + list(range(W - 7, W - 3))]
    m = [sum(c[i] for c in bord) / len(bord) for i in range(3)]
    g = [tr[i] / max(m[i], 1) for i in range(3)]
    for x in range(W):
        q[x, y] = tuple(min(255, int(q[x, y][i] * g[i])) for i in range(3))
pl = pl.resize((CIBLE[2] - CIBLE[0], CIBLE[3] - CIBLE[1]), Image.LANCZOS)
masque = Image.new('L', pl.size, 0); masque.paste(255, (1, 1, pl.size[0] - 1, pl.size[1] - 1))
masque = masque.filter(ImageFilter.GaussianBlur(0.8))
img.paste(pl, CIBLE[:2], masque)
img.save(OUT)
