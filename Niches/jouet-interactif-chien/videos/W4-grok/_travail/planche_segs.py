"""Une ligne par segment, toutes les images de a à b. python3 planche_segs.py <sortie> a-b a-b ..."""
import sys
from PIL import Image, ImageDraw
out = sys.argv[1]; segs = [tuple(map(int, s.split('-'))) for s in sys.argv[2:]]
W, H = 130, 231
cols = max(b - a + 1 for a, b in segs)
S = Image.new('RGB', (W * cols, (H + 14) * len(segs)), 'black'); d = ImageDraw.Draw(S)
for r, (a, b) in enumerate(segs):
    for c, i in enumerate(range(a, b + 1)):
        S.paste(Image.open(f'../_source/frames-gif/{i:05d}.jpg').convert('RGB').resize((W, H)), (c * W, r * (H + 14) + 14))
        d.text((c * W + 3, r * (H + 14) + 1), str(i), fill='yellow')
S.save(out, quality=85)
