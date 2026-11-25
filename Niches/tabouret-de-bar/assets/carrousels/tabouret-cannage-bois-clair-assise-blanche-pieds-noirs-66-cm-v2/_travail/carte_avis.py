# Carte d'avis posée sur le fond de l'image 12. Copie de ../../tabouret-annees-50-simili-noir-noyer-embouts-dores-66-cm-v2/_travail/carte_avis.py (PC, 25-11).
# Avis réel du modèle, Temu 605913649933470 (refs/temu-605913649933470/avis.md) : 5 étoiles, en français, Catherine Robert, 31-05-2026, coloris NOIR (même modèle, même annonce ; seul avis, le blanc n'en a pas).
# Texte entier, mots inchangés, fautes comprises (« sembles », « réglages fin ») : « Très bon rapport qualité prix. Les chaises sembles solides. Elles sont bien finies, structure bois lamelles et pieds en acier avec réglages fin pour la stabilité. Conformes aux photos de présentation. Ravie de mon achat ».
#
# Usage : python3 carte_avis.py <dossier polices> <fond 12-fond-avis.png> <sortie 12-avis-client.png> [y du haut de la carte, 330 par défaut]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
CY0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (40, 28, 18); GRIS = (90, 88, 84); CARTE = (250, 247, 240); ETOILE = (244, 165, 28)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
def D(s, w):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
lignes = ['« Très bon rapport qualité prix.', 'Les chaises sembles solides.', 'Elles sont bien finies, structure bois', 'lamelles et pieds en acier avec réglages', 'fin pour la stabilité. Conformes', 'aux photos de présentation.', 'Ravie de mon achat »']
mesure = ImageDraw.Draw(img)
cw = max(390, int(max(mesure.textlength(l, font=G) for l in lignes)) + 64)
ch = 125 + 46 * len(lignes) + 11
cx0 = (W - cw) // 2; cy0 = CY0
# ombre douce
om = Image.new('L', (W, H), 0); ImageDraw.Draw(om).rounded_rectangle([cx0 + 6, cy0 + 12, cx0 + cw + 6, cy0 + ch + 12], 28, fill=90)
om = om.filter(ImageFilter.GaussianBlur(18)); img.paste((0, 0, 0), (0, 0), om)
d = ImageDraw.Draw(img)
d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], 28, fill=CARTE)
# étoiles
import math
def etoile(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=ETOILE)
for i in range(5): etoile(W / 2 + (i - 2) * 56, cy0 + 70, 24)
y = cy0 + 125
# Les « + » de Gloock sont minces et pâles (24-11) : les « +++ » sont dessinés en DM Sans demi-gras, même couleur.
P = D(30, 'SemiBold')
for l in lignes:
    morceaux = [(m, P if m == '+++' else G) for m in l.replace('+++', '|+++|').split('|') if m]
    w = sum(d.textlength(m, font=f) for m, f in morceaux); x = (W - w) / 2
    for m, f in morceaux:
        d.text((x, y + (3 if f is P else 0)), m, font=f, fill=NOIR); x += d.textlength(m, font=f)
    y += 46
# Ni trait, ni nom, ni date, ni ligne de modèle : demande de Raji du 16/11, la carte porte les étoiles et l'avis, c'est tout.
print('carte', cw, 'x', ch, 'en y =', cy0)
img.save(OUT)
