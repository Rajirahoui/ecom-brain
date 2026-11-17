# Remplace la prise de l'image 1 (essai 1, ronde à deux trous mais à clips de terre haut et bas, modèle allemand) par la prise
# française (broche de terre en haut) que le moteur a dessinée dans 12-fond-avis.png, même décor D13, même face d'îlot en chêne.
# Trois essais de l'image 1 ont tous donné la prise allemande (brief § 5 : 2 essais en plus au plus) : la prise seule est reprise.
# La plaque de l'image 12 est assombrie en haut par l'ombre du plan : chaque ligne est ramenée à la teinte de la plaque d'origine.
# Usage : prise_francaise.py <01 essai 1> <12-fond-avis.png> <sortie>
import sys
from PIL import Image, ImageFilter
SRC, DON, OUT = sys.argv[1:4]
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
CIBLE = (1134, 393, 1191, 451)            # plaque allemande dans l'image 1 (mesurée : x 1134-1190, y 393-450)
PLAQUE = (884, 428, 935, 478)             # plaque française dans 12-fond-avis.png (x 884-934, y 428-477)
p = img.load()
ref = [p[x, y] for x in range(1137, 1145) for y in range(400, 445)]           # bord gauche de la plaque d'origine, uniforme
tr = [sum(c[i] for c in ref) / len(ref) for i in range(3)]
pl = don.crop(PLAQUE); q = pl.load(); W, H = pl.size
for y in range(H):
    bord = [q[x, y] for x in list(range(2, 5)) + list(range(W - 5, W - 2))]
    m = [sum(c[i] for c in bord) / len(bord) for i in range(3)]
    g = [tr[i] / max(m[i], 1) for i in range(3)]
    for x in range(W):
        q[x, y] = tuple(min(255, int(q[x, y][i] * g[i])) for i in range(3))
pl = pl.resize((CIBLE[2] - CIBLE[0], CIBLE[3] - CIBLE[1]), Image.LANCZOS)
masque = Image.new('L', pl.size, 0); masque.paste(255, (1, 1, pl.size[0] - 1, pl.size[1] - 1))
masque = masque.filter(ImageFilter.GaussianBlur(0.8))
img.paste(pl, CIBLE[:2], masque)
img.save(OUT)
