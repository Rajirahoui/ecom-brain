# Remplace la prise du fond de l'image 12 (essai 2 : ronde à deux trous, mais avec une marque en haut et une en bas, lisible
# comme des griffes de terre allemandes) par la prise française (broche de terre en haut, rien en bas) que le moteur a dessinée
# dans 01-ilot-deux-tabourets.png (essai 2), même décor D17, même face d'îlot en terrazzo, même plaque carrée.
# Trois essais du fond 12 ont tous raté la prise (brief § 5 : 2 essais en plus au plus) : la prise seule est reprise.
# Copie de ../../tabouret-velours-noir-accoudoirs-60-cm-v2/_travail/prise_francaise.py : chaque ligne de la plaque donneuse est
# ramenée à la teinte de la plaque d'origine (bord gauche), pour garder la lumière de la scène.
# Usage : prise_francaise.py <fond 12 essai 2> <01-ilot-deux-tabourets.png> <sortie>
import sys
from PIL import Image, ImageFilter
SRC, DON, OUT = sys.argv[1:4]
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
CIBLE = (1166, 405, 1217, 456)            # plaque à remplacer dans le fond 12 (mesurée : x 1166-1216, y 405-455)
PLAQUE = (1104, 399, 1160, 454)           # plaque française de l'image 1 (x 1104-1159, y 399-453)
p = img.load()
ref = [p[x, y] for x in range(1168, 1172) for y in range(412, 450)]           # bord gauche de la plaque d'origine, uniforme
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
