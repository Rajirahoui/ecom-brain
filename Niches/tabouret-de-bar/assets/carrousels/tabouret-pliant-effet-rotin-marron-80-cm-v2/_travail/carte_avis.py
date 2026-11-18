# NON UTILISÉ (18-11) : l'image 12 est une photo en situation, sans carte (décision du coordinateur : l'avis n° 5 ne se coupe pas
# sans retirer sa réserve sur les vis, ce qui en changerait le sens). Gardé pour mémoire.
# Carte d'avis posée sur le fond de l'image 12. Copie de ../../tabouret-metal-noir-empilable-76-cm-lot-4-v2/_travail/carte_avis.py
# (elle-même issue du gris), avec la note à 4 étoiles comme l'industriel noir et bois.
# Avis réel de CE modèle, Temu 604085990334732, avis n° 5 de refs/temu-604085990334732/avis.json :
# « Ça rend super bien mais les vis ont donné du fil à retordre » — 4 étoiles, 25 août 2026, variante « 2 pcs. Tabourets de bar en
# bois d'acacia » (le lot de 2 que vend la fiche ; un seul coloris, l'acacia).
# Choix : seuls les avis n° 1, 2 et 5 sont rattachés à cette fiche (goodsId 604085990334732) ; les autres viennent de fiches voisines
# et ne sont pas en français. Le n° 1 est le même texte, du même client, sur la variante « 4 pcs » ; le n° 2 (« fait le job ») ne dit
# rien du produit. Le n° 5 dit qu'il est beau. Coupé avec […], mots inchangés : la suite parle des vis du montage.
# Quatre étoiles pleines et une grisée, la citation, rien d'autre (ni nom, ni date, ni modèle).
# Lancer : python3 _travail/carte_avis.py <polices> _travail/12-fond-avis.png 12-avis-client.png [haut de la carte, défaut 330]
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS, FOND, OUT = sys.argv[1:4]
CY0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
img = Image.open(FOND).convert('RGB'); W, H = img.size
NOIR = (40, 28, 18); CARTE = (250, 247, 240); ETOILE = (244, 165, 28); ETOILE_VIDE = (222, 214, 200)
G = ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', 32)
NOTE = 4
lignes = ['« Ça rend super bien […] »']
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
print('carte', cw, 'x', ch)
