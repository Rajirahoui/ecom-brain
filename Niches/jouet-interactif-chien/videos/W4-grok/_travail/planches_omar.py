"""Planches et mesures de contrôle W4 pour omar (lit assemble/ et le GIF).
Sorties : omar-1-cote-a-cote.jpg, omar-2-zoom-jouet.jpg, omar-3-raccords.jpg, omar-4-pastille-161.jpg,
omar-5-chien-pelage.jpg, mesures.txt"""
import json
import numpy as np
from PIL import Image, ImageDraw

SRC = '../_source/frames-gif'; AS = 'assemble'; N = 161
DUR = json.load(open('../_source/durees.json'))
SEG = json.load(open('segments.json'))
COUP = {37, 63, 78, 103, 134}  # premières images de plan (coupures franches du GIF, 134 = saut caché)
def im(p): return Image.open(p).convert('RGB')
def t(i): return sum(DUR[:i]) / 1000
out = []

# 1. côte à côte, 17 instants
ids = [0, 9, 20, 31, 40, 50, 60, 70, 82, 92, 100, 108, 120, 130, 140, 152, 160]
W, H = 160, 284
P = Image.new('RGB', (W * 9, (H * 2 + 18) * 2), 'black'); d = ImageDraw.Draw(P)
for k, i in enumerate(ids):
    x, y = (k % 9) * W, (k // 9) * (H * 2 + 18)
    P.paste(im(f'{SRC}/{i:05d}.jpg').resize((W, H)), (x, y + 18)); P.paste(im(f'{AS}/{i:05d}.png').resize((W, H)), (x, y + 18 + H))
    d.text((x + 3, y + 3), f'img {i} t={t(i):.2f}s', fill='yellow')
P.save('omar-1-cote-a-cote.jpg', quality=90)

# 2. zoom jouet, 4 instants (haut GIF, bas nous) + 4 instants voisins dans nos images
Z = {0: (120, 230, 260, 350), 86: (180, 270, 300, 370), 94: (100, 270, 240, 370), 141: (0, 300, 120, 400)}
T = 260
Q = Image.new('RGB', (T * 4, 2 * 200 + 18), 'black'); d = ImageDraw.Draw(Q)
for k, (i, b) in enumerate(Z.items()):
    h = int(T * (b[3] - b[1]) / (b[2] - b[0]))
    Q.paste(im(f'{SRC}/{i:05d}.jpg').crop(b).resize((T, h), Image.LANCZOS), (k * T, 18))
    Q.paste(im(f'{AS}/{i:05d}.png').crop(b).resize((T, h), Image.LANCZOS), (k * T, 18 + 200))
    d.text((k * T + 4, 3), f'img {i} jouet (haut GIF, bas nous)', fill='yellow')
Q.save('omar-2-zoom-jouet.jpg', quality=90)

# 3. raccords entre segments d'un même plan : b-1 | b | b+1
R = [s['b'] for s in SEG if not s['dernier']]
W2, H2 = 130, 231
cols = 4
Rr = Image.new('RGB', (W2 * 3 * cols, (H2 + 16) * ((len(R) + cols - 1) // cols)), 'black'); d = ImageDraw.Draw(Rr)
for k, b in enumerate(R):
    x0, y0 = (k % cols) * W2 * 3, (k // cols) * (H2 + 16)
    for j, i in enumerate([b - 1, b, b + 1]):
        Rr.paste(im(f'{AS}/{i:05d}.png').resize((W2, H2)), (x0 + j * W2, y0 + 16))
    d.text((x0 + 4, y0 + 2), f'raccord {b}: {b-1}|{b}|{b+1}', fill='yellow')
Rr.save('omar-3-raccords.jpg', quality=88)

# 4. mesures : écart moyen image -> image, raccords contre le reste, nous contre GIF
A = [np.array(im(f'{AS}/{i:05d}.png')).astype(float) for i in range(N)]
G = [np.array(im(f'{SRC}/{i:05d}.jpg')).astype(float) for i in range(N)]
masque = np.ones((711, 400), bool); masque[158:225, 58:342] = False  # pastille du GIF exclue des deux côtés
def ecart(X, i): return float(np.abs(X[i] - X[i - 1])[masque].mean())
aut = [(ecart(A, i), ecart(G, i)) for i in range(1, N) if i not in COUP and i not in R]
out.append('ecart image->image (moyenne) hors raccords et coupures : nous %.1f / GIF %.1f' % tuple(np.mean(aut, axis=0)))
for b in R:
    out.append('raccord %d : nous %.1f / GIF %.1f' % (b, ecart(A, b), ecart(G, b)))
for c in sorted(COUP):
    out.append('coupure %d (voulue) : nous %.1f / GIF %.1f' % (c, ecart(A, c), ecart(G, c)))
# pires sauts hors coupures, rapportés au GIF
sauts = sorted(((ecart(A, i) - ecart(G, i), i) for i in range(1, N) if i not in COUP), reverse=True)[:6]
out.append('6 plus gros sauts (nous - GIF) : ' + ', '.join(f'img {i} +{v:.1f}' for v, i in sauts))

# 5. texte : plus aucune pastille blanche ni lettre noire dans la zone de la pastille, sur les 161 images
zone = (slice(158, 225), slice(58, 342))
blanc = [float((A[i][zone].min(axis=2) > 235).mean() * 100) for i in range(N)]
blanc_gif = float(np.mean([(G[i][zone].min(axis=2) > 235).mean() * 100 for i in range(N)]))
out.append('TEXTE : blanc pur dans la zone pastille, max sur 161 images %.2f %% (img %d), GIF %.1f %%' % (max(blanc), int(np.argmax(blanc)), blanc_gif))
Wb = 200; hb = int(Wb * 67 / 284)
S5 = Image.new('RGB', (Wb * 10, (hb + 12) * 17), 'black'); d = ImageDraw.Draw(S5)
for i in range(N):
    x, y = (i % 10) * Wb, (i // 10) * (hb + 12)
    S5.paste(Image.fromarray(A[i][zone].astype(np.uint8)).resize((Wb, hb)), (x, y + 12)); d.text((x + 2, y), str(i), fill='yellow')
S5.save('omar-4-pastille-161.jpg', quality=85)

# 6. pelage : zoom sur le chien (GIF | nous) toutes les 7 images ; boîte = zone où nous différons du GIF
from scipy import ndimage as ndi
Zi = list(range(0, N, 7)) + [160]
T6 = 150
S6 = Image.new('RGB', (T6 * 2 * 6, (T6 + 14) * ((len(Zi) + 5) // 6)), 'black'); d = ImageDraw.Draw(S6)
for k, i in enumerate(Zi):
    dd = np.abs(A[i] - G[i]).mean(axis=2); dd[158:225, 58:342] = 0
    m = ndi.binary_opening(dd > 45, iterations=2)
    lab, n = ndi.label(m)
    if n:
        tt = ndi.sum(m, lab, range(1, n + 1)); ys, xs = np.where(lab == int(np.argmax(tt)) + 1)
        cx, cy, r = (xs.min() + xs.max()) // 2, (ys.min() + ys.max()) // 2, max(xs.max() - xs.min(), ys.max() - ys.min()) // 2 + 25
    else:
        cx, cy, r = 200, 355, 100
    b = (cx - r, cy - r, cx + r, cy + r)
    x, y = (k % 6) * T6 * 2, (k // 6) * (T6 + 14)
    S6.paste(im(f'{SRC}/{i:05d}.jpg').crop(b).resize((T6, T6)), (x, y + 14)); S6.paste(im(f'{AS}/{i:05d}.png').crop(b).resize((T6, T6)), (x + T6, y + 14))
    d.text((x + 2, y + 1), f'img {i} GIF | nous', fill='yellow')
S6.save('omar-5-chien-zoom.jpg', quality=88)
open('mesures.txt', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
