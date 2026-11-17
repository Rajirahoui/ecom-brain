# Trace les cotes fournisseur (Temu 601099671624751, refs/5-cotes-fournisseur.jpg = galerie/04.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py. Valeurs du fournisseur : dossier 45 cm de large (en haut),
# assise 49 cm de large, assise de 63 à 85 cm du sol, hauteur totale 90,5 à 112,5 cm, socle 41,5 cm.
# Pas de hauteur de dossier (37 cm) : le fournisseur la mesure le long du dossier, de profil ; elle ne se lit pas de face.
# Coordonnées mesurées sur la base (2e essai) par balayage des lignes non blanches : haut du dossier 160,
# dossier le plus large y 298 (316-691), assise la plus large y 466 (219-663), socle le plus large y 1072 (245-632), bas du socle 1130.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1075

def tirets(x1, y1, x2, y2, dash=9, gap=7):
    import math
    L = math.hypot(x2 - x1, y2 - y1); n = 0.0
    while n < L:
        a = n / L; b = min(n + dash, L) / L
        d.line([(x1 + (x2 - x1) * a, y1 + (y2 - y1) * a), (x1 + (x2 - x1) * b, y1 + (y2 - y1) * b)], fill=C, width=LW)
        n += dash + gap

def etiquette(cx, cy, txt):
    w = d.textlength(txt, font=F); h = 34
    d.rectangle([cx - w / 2 - 10, cy - h / 2 - 6, cx + w / 2 + 10, cy + h / 2 + 6], fill=(255, 255, 255))
    d.text((cx - w / 2, cy - h / 2 - 7), txt, font=F, fill=C)

def verticale(x, y1, y2, txt, tick=14):
    d.line([(x, y1), (x, y2)], fill=C, width=LW)
    d.line([(x - tick, y1), (x + tick, y1)], fill=C, width=LW)
    d.line([(x - tick, y2), (x + tick, y2)], fill=C, width=LW)
    etiquette(x, (y1 + y2) / 2, txt)

def horizontale(x1, x2, y, txt, tick=14, fond=True):
    d.line([(x1, y), (x2, y)], fill=C, width=LW)
    d.line([(x1, y - tick), (x1, y + tick)], fill=C, width=LW)
    d.line([(x2, y - tick), (x2, y + tick)], fill=C, width=LW)
    if fond: etiquette((x1 + x2) / 2, y, txt)


# 45 cm : largeur du dossier, en haut
tirets(316, 298, 316, 105); tirets(691, 298, 691, 105); horizontale(316, 691, 112, '45 cm')
# 49 cm : largeur de l'assise
horizontale(219, 663, 466, '49 cm')
# 63 à 85 cm : hauteur d'assise
tirets(670, 466, 860, 466); verticale(868, 466, SOL, '63 à 85 cm')
# 90,5 à 112,5 cm : hauteur totale
tirets(545, 160, 1010, 160); verticale(1018, 160, SOL, '90,5 à 112,5 cm')
# 41,5 cm : socle
tirets(245, 1072, 245, 1190); tirets(632, 1072, 632, 1190); horizontale(245, 632, 1180, '41,5 cm')
# sol
tirets(180, SOL, 1018, SOL, dash=4, gap=8)
base.save(sys.argv[2])
