# Carte d'avis posée sur le fond de l'image 12. Copie de ../../tabouret-industriel-carre-sans-dossier-lot-4-v2/_travail/carte_avis.py
# (elle-même tirée du gris).
# Avis réel de CE modèle, Temu 601099666161500, avis n° 1 de refs/temu-601099666161500/avis.json, coloris 【Brun】 (celui de la fiche),
# 5 étoiles, 23 oct. 2025 :
# « Çe siège est parfait dans la cuisine et me permet de préparer les repas avec moins de fatigue: beaucoup de choses peuvent se faire
#   assise, éplucher les légumes, tourner des confitures ou une sauce, etc, le toutca bonne hauteur. Il est de bonne facture, solide,
#   bien équilibré, beau et confortable. Il est cependant dommage que le schéma de montage qui l'accompagne concerne une chaise à
#   4 pieds! On a perdu un peu de temps à monter, démonter et remonter… »
# Gardé : la phrase qui parle du produit, en entier, mots inchangés : « Il est de bonne facture, solide, bien équilibré, beau et
# confortable. » Pas de […] : c'est une phrase complète. Écartés : le début (« Çe » et « toutca », fautes qu'on ne peut pas corriger),
# la fin (la notice de montage d'une autre chaise). Les autres avis en français : n° 2 « très très bon produit […] très bien emballé »
# (général, l'emballage), n° 3 (la notice qui manque), n° 4 « très belle article / assise tout bois plein » (coloris Bois foncé, faute
# d'accord), n° 20 (3 étoiles, assise abîmée). Les n° 5 à 8 sont en allemand ou en espagnol.
# 5 étoiles pleines ; la carte prend la largeur de sa plus longue ligne et la hauteur de ses lignes (3 lignes ici).
# Usage : python3 _travail/carte_avis.py <dossier des polices> _travail/12-fond-avis.png 12-avis-client.png [haut de la carte, px]
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
CY0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (40, 28, 18); CARTE = (250, 247, 240); ETOILE = (244, 165, 28); ETOILE_VIDE = (222, 214, 200)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
NOTE = 5
lignes = ['« Il est de bonne facture,', 'solide, bien équilibré,', 'beau et confortable. »']
mesure = ImageDraw.Draw(img)
cw = max(390, int(max(mesure.textlength(l, font=G) for l in lignes)) + 64)
ch = 125 + 46 * len(lignes) + 11
cx0 = (W - cw) // 2; cy0 = CY0
# ombre douce
om = Image.new('L', (W, H), 0); ImageDraw.Draw(om).rounded_rectangle([cx0 + 6, cy0 + 12, cx0 + cw + 6, cy0 + ch + 12], 28, fill=90)
om = om.filter(ImageFilter.GaussianBlur(18)); img.paste((0, 0, 0), (0, 0), om)
d = ImageDraw.Draw(img)
d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], 28, fill=CARTE)
def etoile(cx, cy, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)
for i in range(5): etoile(W / 2 + (i - 2) * 56, cy0 + 70, 24, ETOILE if i < NOTE else ETOILE_VIDE)
y = cy0 + 125
for l in lignes:
    w = d.textlength(l, font=G); d.text(((W - w) / 2, y), l, font=G, fill=NOIR); y += 46
# Ni trait, ni nom, ni date, ni ligne de modèle : demande de Raji du 16/11, la carte porte les étoiles et l'avis, c'est tout.
img.save(OUT)
print('carte', cw, 'x', ch, 'en haut à', cy0)
