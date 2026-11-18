# Remplace la prise de l'image 12 « situation » (2e essai : un point en haut, un au centre et un en bas, façon prise allemande ;
# 1er essai : prise allemande à griffes) par la prise française de l'image 1 (01-ilot-deux-tabourets.png, après prise_nettoyage.py),
# même décor D26, même crédence en travertin. Deux essais ont raté la prise : brief § 5, la prise seule est reprise.
# Copie de ../../tabouret-simili-cuir-marron-v2/_travail/prise_francaise.py (lui-même du velours noir).
# La plaque de l'image 1 est dans une lumière plus orangée : chaque ligne est ramenée à la teinte de la plaque d'origine.
# Usage : prise_francaise.py <12-situation avant prise> <01-ilot-deux-tabourets.png> <sortie>
import sys
from PIL import Image, ImageFilter
SRC, DON, OUT = sys.argv[1:4]
img = Image.open(SRC).convert('RGB'); don = Image.open(DON).convert('RGB')
CIBLE = (472, 45, 532, 103)               # plaque à remplacer dans l'image 12 (mesurée : x 472-531, y 45-102)
PLAQUE = (1070, 112, 1128, 169)           # plaque française dans l'image 1 (x 1070-1127, y 112-168)
p = img.load()
ref = [p[x, y] for x in range(474, 480) for y in range(50, 98)]               # bord gauche de la plaque d'origine, uniforme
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
