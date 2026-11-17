# Aide à la mesure des coordonnées de cotes.py sur la base générée (balayage des pixels, comme le gris).
# Usage : python3 _travail/mesurer_cotes.py _travail/03-cotes-base.png [aperçu.png]
# Imprime : les coins gauche, arrière et droit du dessus de l'assise (pixels bruns extrêmes), le bas de chaque pied (pixels sombres,
# groupés par colonnes), et le dessous du barreau le plus bas juste à droite du pied le plus proche. L'aperçu marque ces points en rouge :
# le regarder avant de recopier les valeurs dans cotes.py (une ombre ou un reflet peut fausser un extrême).
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; px = im.load()
brun = lambda r, g, b: 50 < r < 210 and r - b > 18 and r >= g
sombre = lambda r, g, b: max(r, g, b) < 80
B = [(x, y) for y in range(H) for x in range(W) if brun(*px[x, y])]
assert B, 'aucun pixel brun : assise introuvable'
xmin = min(x for x, _ in B); xmax = max(x for x, _ in B); ymin = min(y for _, y in B)
coin_g = min(((x, y) for x, y in B if x <= xmin + 3), key=lambda p: p[1])
coin_d = min(((x, y) for x, y in B if x >= xmax - 3), key=lambda p: p[1])
coin_a = min(((x, y) for x, y in B if y <= ymin + 3), key=lambda p: p[0])
bas_assise = max(y for _, y in B)
print('COIN_G =', coin_g); print('COIN_A =', coin_a); print('COIN_D =', coin_d); print('(bas du chant de l\'assise : y', bas_assise, ')')
# pieds : colonnes sombres sous l'assise, groupées ; bas = pixel sombre le plus bas de chaque groupe
y0 = bas_assise + 20
cols = [x for x in range(W) if any(sombre(*px[x, y]) for y in range(y0, H, 2))]
groupes, g = [], []
for x in cols:
    if g and x != g[-1] + 1: groupes.append(g); g = []
    g.append(x)
if g: groupes.append(g)
pieds = []
for g in groupes:
    if len(g) < 6: continue
    bas = max(y for x in g for y in range(y0, H) if sombre(*px[x, y]))
    pieds.append(((g[0] + g[-1]) // 2, bas, g[0], g[-1]))
for p in pieds: print('pied : x', p[2], 'à', p[3], ', bas y', p[1])
# Attention : en trois-quarts, deux pieds peuvent se toucher en colonnes ; vérifier sur l'aperçu.
proche = max(pieds, key=lambda p: p[1]) if pieds else None
if proche:
    print('PIED_G =', (pieds[0][0], pieds[0][1])); print('PIED_P =', (proche[0], proche[1]))
    xr = proche[3] + 46
    barre = next((y for y in range(proche[1] - 5, y0, -1) if sombre(*px[xr, y])), None)
    print('BARRE_P =', barre, '(dessous du premier noir au-dessus du sol, colonne x', xr, ')')
if len(sys.argv) > 2:
    a = im.copy(); d = ImageDraw.Draw(a)
    for (x, y) in (coin_g, coin_a, coin_d) + tuple((p[0], p[1]) for p in pieds):
        d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=(230, 0, 0), width=3)
    if proche and barre: d.line([(xr - 15, barre), (xr + 15, barre)], fill=(230, 0, 0), width=3)
    a.save(sys.argv[2])
