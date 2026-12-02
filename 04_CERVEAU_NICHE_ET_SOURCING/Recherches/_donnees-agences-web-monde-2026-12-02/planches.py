"""Planches de miniatures (3 x 3) des captures d'accueil, pour juger le look de nombreux sites d'un coup.

usage : python planches.py visites.json <dossier captures> <dossier planches> [suffixe=d] [ids séparés par des virgules]
suffixe d = ordinateur, m = mobile, p = page de prix.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

vis, cap, dst = sys.argv[1], sys.argv[2], sys.argv[3]
suf = sys.argv[4] if len(sys.argv) > 4 else 'd'
filtre = set(sys.argv[5].split(',')) if len(sys.argv) > 5 and sys.argv[5] else None
data = json.load(open(vis, encoding='utf-8'))
os.makedirs(dst, exist_ok=True)

W, H = (600, 375) if suf != 'm' else (260, 563)
COLS = 3 if suf != 'm' else 6
LIG = 3 if suf != 'm' else 2
BANDE = 26
try:
    font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 15)
except OSError:
    font = ImageFont.load_default()

ids = [k for k in data if (not filtre or k in filtre) and os.path.exists(os.path.join(cap, f'{k}-{suf}.jpg'))]
par = COLS * LIG
for n in range(0, len(ids), par):
    lot = ids[n:n + par]
    img = Image.new('RGB', (COLS * W, LIG * (H + BANDE)), 'white')
    d = ImageDraw.Draw(img)
    for i, k in enumerate(lot):
        x, y = (i % COLS) * W, (i // COLS) * (H + BANDE)
        im = Image.open(os.path.join(cap, f'{k}-{suf}.jpg')).convert('RGB')
        im.thumbnail((W, H))
        img.paste(im, (x, y + BANDE))
        r = data[k]
        note = f" {r['rating']}/{r['reviews']}" if r.get('rating') else ''
        d.rectangle([x, y, x + W - 1, y + BANDE - 1], fill='black')
        d.text((x + 6, y + 5), f"{k} {r['name'][:38]}{note}", fill='white', font=font)
    nom = os.path.join(dst, f'planche-{suf}-{n // par + 1:02d}.jpg')
    img.save(nom, quality=80)
    print(nom, ','.join(lot))
