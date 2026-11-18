# Remplace la prise de l'image 1 (trois essais, trois prises allemandes : une marque en haut ET une en bas, plus des marques sur
# les côtés) par la prise française (deux trous côte à côte, broche de terre en haut, rien en bas) que le moteur a dessinée dans
# 12-situation.png, même décor D27, même mur blanc enduit, même hauteur au-dessus de la plinthe. Brief § 5 : après deux essais
# ratés en plus, la prise seule est reprise en PIL. Copie de ../../tabouret-bois-assise-selle-reglable-v2/_travail/prise_francaise.py
# (lui-même repris du velours noir 60 cm). La plaque de l'image 12 est sur un mur plus clair : chaque ligne est ramenée à la
# teinte de la plaque d'origine.
# Usage : prise_francaise.py <01 essai 1> <12-situation.png> <sortie>
import sys
from PIL import Image, ImageFilter
SRC, DON, OUT = sys.argv[1:4]
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
CIBLE = (1150, 762, 1203, 815)            # plaque à remplacer dans l'image 1, essai 1 (mesurée : x 1151-1202, y 763-814)
PLAQUE = (1165, 716, 1218, 770)           # plaque française dans 12-situation.png (x 1166-1217, y 717-769)
p = img.load()
ref = [p[x, y] for x in range(1153, 1158) for y in range(770, 806)]           # bord gauche de la plaque d'origine
tr = [sum(c[i] for c in ref) / len(ref) for i in range(3)]
pl = don.crop(PLAQUE); q = pl.load(); W, H = pl.size
for y in range(H):
    bord = [q[x, y] for x in list(range(2, 6))]
    m = [sum(c[i] for c in bord) / len(bord) for i in range(3)]
    g = [tr[i] / max(m[i], 1) for i in range(3)]
    for x in range(W):
        q[x, y] = tuple(min(255, int(q[x, y][i] * g[i])) for i in range(3))
pl = pl.resize((CIBLE[2] - CIBLE[0], CIBLE[3] - CIBLE[1]), Image.LANCZOS)
masque = Image.new('L', pl.size, 0); masque.paste(255, (1, 1, pl.size[0] - 1, pl.size[1] - 1))
masque = masque.filter(ImageFilter.GaussianBlur(0.8))
img.paste(pl, CIBLE[:2], masque)
img.save(OUT)
