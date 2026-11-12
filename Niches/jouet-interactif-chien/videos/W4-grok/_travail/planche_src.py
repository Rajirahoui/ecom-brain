"""Planche source : python3 planche_src.py <sortie.jpg> <colonnes> <id> <id> ..."""
import sys
from PIL import Image, ImageDraw
out, cols = sys.argv[1], int(sys.argv[2]); ids = [int(x) for x in sys.argv[3:]]
W, H = 160, 284
rows = (len(ids) + cols - 1) // cols
S = Image.new('RGB', (W * cols, (H + 14) * rows), 'black'); d = ImageDraw.Draw(S)
for k, i in enumerate(ids):
    x, y = (k % cols) * W, (k // cols) * (H + 14)
    S.paste(Image.open(f'../_source/frames-gif/{i:05d}.jpg').convert('RGB').resize((W, H)), (x, y + 14))
    d.text((x + 3, y + 1), str(i), fill='yellow')
S.save(out, quality=85)
