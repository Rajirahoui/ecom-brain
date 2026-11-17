# Remplace la prise du fond de l'image 12 (3e essai : broche en haut mais une griffe en bas, lecture ambiguë, type allemand refusé)
# par la prise française (broche de terre en haut, rien en bas) que le moteur a dessinée dans 01-ilot-deux-tabourets.png, même décor D18,
# même face d'îlot blanche. Trois essais du fond 12 ont donné une prise à griffes (brief § 5 : 2 essais en plus au plus) : la prise seule est reprise.
# Copie de ../../tabouret-velours-noir-accoudoirs-60-cm-v2/_travail/prise_francaise.py : chaque ligne de la plaque donneuse est ramenée
# à la teinte de la plaque d'origine (le bas de l'îlot est plus sombre que le haut de l'image 1).
# Usage : prise_francaise.py <12-fond-avis essai 3> <01-ilot-deux-tabourets.png> <sortie>
import sys
from PIL import Image, ImageFilter
SRC, DON, OUT = sys.argv[1:4]
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
CIBLE = (278, 750, 334, 804)              # plaque à griffes dans le fond 12 (mesurée : x 278-333, y 750-803)
PLAQUE = (105, 360, 172, 424)             # plaque française dans 01-ilot-deux-tabourets.png (x 105-171, y 360-423)
p = img.load()
ref = [p[x, y] for x in range(281, 287) for y in range(756, 798)]             # bord gauche de la plaque d'origine, uniforme
tr = [sum(c[i] for c in ref) / len(ref) for i in range(3)]
pl = don.crop(PLAQUE); q = pl.load(); W, H = pl.size
for y in range(H):
    bord = [q[x, y] for x in list(range(3, 7)) + list(range(W - 8, W - 4))]
    m = [sum(c[i] for c in bord) / len(bord) for i in range(3)]
    g = [tr[i] / max(m[i], 1) for i in range(3)]
    for x in range(W):
        q[x, y] = tuple(min(255, int(q[x, y][i] * g[i])) for i in range(3))
pl = pl.resize((CIBLE[2] - CIBLE[0], CIBLE[3] - CIBLE[1]), Image.LANCZOS)
masque = Image.new('L', pl.size, 0); masque.paste(255, (1, 1, pl.size[0] - 1, pl.size[1] - 1))
masque = masque.filter(ImageFilter.GaussianBlur(0.8))
img.paste(pl, CIBLE[:2], masque)
img.save(OUT)
