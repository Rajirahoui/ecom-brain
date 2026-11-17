# Retouche au pixel de la prise murale (25 px de large dans l'image) : le moteur dessine une prise allemande (Schuko,
# deux clips sombres en haut et en bas du puits) malgré le prompt. On efface les clips et le point central (seuls les
# pixels sombres de chaque zone, remplis par leurs voisins clairs : le bord du puits reste), puis on pose la broche de
# terre française en haut du puits. La prise devient une prise française, rien d'autre ne bouge.
# Usage : python3 prise_fr.py <image> <sortie> <x_broche> <y_broche> <zones à effacer x0,y0,x1,y1 ...>
import sys
from PIL import Image, ImageDraw
src, out, xb, yb = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
im = Image.open(src).convert('RGB'); px = im.load()
lum = lambda p: 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]
for z in sys.argv[5:]:
    x0, y0, x1, y1 = map(int, z.split(','))
    fond = sorted(lum(px[x, y]) for x in range(x0 - 3, x1 + 4) for y in range(y0 - 3, y1 + 4))
    seuil = fond[len(fond) * 3 // 4] - 22                  # plus sombre que le fond clair du puits = clip
    sombres = {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) if lum(px[x, y]) < seuil}
    while sombres:                                         # remplissage de proche en proche par les voisins clairs
        suivants = set()
        for (x, y) in sombres:
            v = [px[x + i, y + j] for i in (-1, 0, 1) for j in (-1, 0, 1)
                 if (i or j) and (x + i, y + j) not in sombres]
            if len(v) >= 3:
                px[x, y] = tuple(sum(p[k] for p in v) // len(v) for k in range(3))
            else:
                suivants.add((x, y))
        if suivants == sombres: break
        sombres = suivants
# broche de terre : petit plot métallique rond, ombre portée dessous
grand = 8
zone = (int(xb) - 4, int(yb) - 4, int(xb) + 5, int(yb) + 6)
patch = im.crop(zone).resize(((zone[2] - zone[0]) * grand, (zone[3] - zone[1]) * grand), Image.LANCZOS)
d = ImageDraw.Draw(patch)
cx, cy = (xb - zone[0]) * grand, (yb - zone[1]) * grand
d.ellipse([cx - 13, cy - 6, cx + 13, cy + 20], fill=(125, 119, 111))
d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(200, 197, 190), outline=(140, 135, 128), width=3)
im.paste(patch.resize((zone[2] - zone[0], zone[3] - zone[1]), Image.LANCZOS), zone[:2])
im.save(out)
