# marges.py mesure <png...> : part du cadre occupée par le tabouret (pixels non blancs, < 235) sur fond blanc.
# marges.py reduire <png> <brut.png> <cible> : garde l'original en <brut.png>, pousse les blancs >= 240 vers 255, réduit l'image pour que
#   le tabouret occupe <cible> (part de la hauteur, ex. 0.80) et la recentre sur une toile blanche de même taille.
#   Même méthode que le marron (../../tabouret-simili-cuir-marron-v2/README.md, « Marges blanches »).
import sys, shutil
from PIL import Image
def boite(im):
    g = im.convert('L').point(lambda v: 255 if v < 235 else 0)
    return g.getbbox()
if sys.argv[1] == 'mesure':
    for f in sys.argv[2:]:
        im = Image.open(f); W, H = im.size; b = boite(im)
        print(f.split('/')[-1], b, 'hauteur %.0f %%' % (100 * (b[3] - b[1]) / H), 'largeur %.0f %%' % (100 * (b[2] - b[0]) / W),
              'marges h/b/g/d', b[1], H - b[3], b[0], W - b[2])
else:
    src, brut, cible = sys.argv[2], sys.argv[3], float(sys.argv[4])
    shutil.copy(src, brut)
    im = Image.open(brut).convert('RGB'); W, H = im.size
    im = Image.eval(im, lambda v: 255 if v >= 240 else v)
    b = boite(im); h = b[3] - b[1]
    k = cible * H / h
    if k >= 1: print('déjà sous la cible'); sys.exit()
    p = im.resize((round(W * k), round(H * k)), Image.LANCZOS)
    t = Image.new('RGB', (W, H), (255, 255, 255))
    # centre de la boîte du tabouret au centre de la toile
    cx = (b[0] + b[2]) / 2 * k; cy = (b[1] + b[3]) / 2 * k
    t.paste(p, (round(W / 2 - cx), round(H / 2 - cy)))
    t.save(src)
    print(src.split('/')[-1], 'réduite à %.0f %%' % (100 * k))
