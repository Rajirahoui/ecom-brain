# Aide à la mesure des coordonnées de cotes.py sur la base générée (balayage des pixels non blancs, comme le gris).
# Usage : python3 _travail/mesurer_cotes.py _travail/03-cotes-base.png [aperçu.png]
# Imprime : les coins gauche, arrière et droit du dessus de l'assise (pixels non blancs extrêmes du haut du tabouret), le bas de chaque
# pied (colonnes sombres qui descendent jusqu'au sol), et le dessous du barreau le plus bas juste à droite du pied le plus proche.
# L'aperçu marque ces points en rouge : le regarder avant de recopier les valeurs dans cotes.py (une ombre, un reflet ou deux pieds
# qui se touchent en colonnes peuvent fausser une mesure).
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; px = im.load()
plein = lambda p: min(p) < 190          # pas le fond blanc ni l'ombre douce
sombre = lambda p: max(p) < 80          # acier noir
P = [(x, y) for y in range(H) for x in range(W) if plein(px[x, y])]
assert P, 'image vide'
haut = min(y for _, y in P); bas = max(y for x, y in P if sombre(px[x, y]))
# assise = la tranche du haut du tabouret (15 % de sa hauteur)
A_ = [(x, y) for x, y in P if y <= haut + 0.15 * (bas - haut)]
xmin = min(x for x, _ in A_); xmax = max(x for x, _ in A_)
coin_g = min(((x, y) for x, y in A_ if x <= xmin + 2), key=lambda p: p[1])
coin_d = min(((x, y) for x, y in A_ if x >= xmax - 2), key=lambda p: p[1])
coin_a = min(((x, y) for x, y in A_ if y <= haut + 2), key=lambda p: abs(p[0] - (xmin + xmax) / 2))
print('COIN_G =', coin_g); print('COIN_A =', coin_a); print('COIN_D =', coin_d)
# pieds : colonnes dont le pixel sombre le plus bas est proche du sol (à moins de 18 % de la hauteur) ; les barreaux, plus hauts, sont écartés
basc = {}
for x in range(W):
    ys = [y for y in range(haut, H) if sombre(px[x, y])]
    if ys: basc[x] = max(ys)
cols = [x for x, y in basc.items() if y >= bas - 0.18 * (bas - haut)]
groupes, g = [], []
for x in cols:
    if g and x != g[-1] + 1: groupes.append(g); g = []
    g.append(x)
if g: groupes.append(g)
pieds = [((g[0] + g[-1]) // 2, max(basc[x] for x in g), g[0], g[-1]) for g in groupes if len(g) >= 6]
for p in pieds: print('pied : x', p[2], 'à', p[3], ', bas y', p[1])
barre = None
if pieds:
    proche = max(pieds, key=lambda p: p[1])
    print('PIED_G =', (pieds[0][0], pieds[0][1]), '(pied le plus à gauche)')
    print('PIED_P =', (proche[0], proche[1]), '(pied le plus bas = le plus proche)')
    xr = min(W - 1, proche[3] + 60)
    barre = next((y for y in range(proche[1] - 5, haut, -1) if sombre(px[xr, y])), None)
    print('X23 =', xr); print('BARRE_P =', barre, '(premier noir au-dessus du sol dans la colonne X23)')
if len(sys.argv) > 2:
    a = im.copy(); d = ImageDraw.Draw(a)
    for (x, y) in (coin_g, coin_a, coin_d) + tuple((p[0], p[1]) for p in pieds):
        d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=(230, 0, 0), width=3)
    if barre: d.line([(xr - 15, barre), (xr + 15, barre)], fill=(230, 0, 0), width=3)
    a.save(sys.argv[2])
