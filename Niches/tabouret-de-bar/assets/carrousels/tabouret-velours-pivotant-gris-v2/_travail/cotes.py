# Trace les cotes fournisseur (Temu 601100684549472, refs/5-cotes-fournisseur.jpg = galerie/05.jpg) sur la base générée 03-cotes-base.png.
# Copie de ../../tabouret-velours-pivotant-noir-v2/_travail/cotes.py (même modèle, mêmes cotes) ; base presque de face, comme le marron
# (../../tabouret-velours-pivotant-marron-v2/_travail/cotes.py), donc coordonnées refaites.
# Valeurs du fournisseur : 51 cm accoudoirs compris, dossier 41 cm de large et 37 cm au-dessus de l'assise, assise de 53 à 73 cm du sol,
# socle 41 cm. Pas de profondeur d'assise (38 cm) : elle ne se lit pas sur cette vue presque de face. Pas de hauteur totale : le
# fournisseur ne la donne pas. Toutes ces valeurs sont aussi celles de la fiche (caracteristiques), aucune contradiction.
# Coordonnées mesurées sur la base (balayage des lignes non blanches, seuil 225) : haut du dossier y 163, dossier de x 244 à 555 (y 200),
# accoudoirs de x 216 à 753, bord avant du dessus de l'assise y 500 (de x 242 à 741), socle de x 286 à 662 (y 1065), bas du socle y 1122.
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2
SOL = 1122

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

HAUT, ASSISE = 163, 500
# 51 cm : largeur accoudoirs compris
horizontale(216, 753, 40, '51 cm')
tirets(216, 54, 216, 380); tirets(753, 54, 753, 420)
# 41 cm : largeur du dossier, en haut
horizontale(244, 555, 100, '41 cm')
tirets(244, 114, 244, 195); tirets(555, 114, 555, 195)
# 37 cm : dossier au-dessus de l'assise
tirets(70, HAUT, 465, HAUT); tirets(70, ASSISE, 236, ASSISE); verticale(84, HAUT, ASSISE, '37 cm')
# 53 à 73 cm : hauteur d'assise
tirets(745, ASSISE, 880, ASSISE); verticale(888, ASSISE, SOL, '53 à 73 cm')
# 41 cm : socle
tirets(286, 1075, 286, 1200); tirets(662, 1075, 662, 1200); horizontale(286, 662, 1205, '41 cm')
# sol
tirets(84, SOL, 888, SOL, dash=4, gap=8)
base.save(sys.argv[2])
