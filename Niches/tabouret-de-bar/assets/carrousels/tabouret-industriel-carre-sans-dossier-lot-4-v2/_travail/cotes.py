# Trace les cotes fournisseur (Temu 603562541170348, refs/5-cotes-fournisseur.jpg = galerie/02.jpg, identique à detail/01.jpg)
# sur la base générée _travail/03-cotes-base.png. Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/cotes.py.
# Valeurs du fournisseur seulement (fiche et galerie/02) : assise carrée de 30 x 30 cm, hauteur 72 cm (assise fixe, pas de dossier :
# c'est aussi la hauteur totale), repose-pieds à 23 cm du sol. Jamais de « Ø ».
# Pas tracé : le plan conseillé (89 à 99 cm), qui n'est pas une cote du tabouret ; le poids et la charge.
# La base est un trois-quarts vu un peu d'en haut, comme la planche du fournisseur : les deux côtés de 30 cm de l'assise se lisent,
# tracés en oblique, parallèles aux deux bords arrière du dessus de l'assise (comme le fournisseur), au-dessus de l'assise.
# 72 cm : verticale à gauche, du coin gauche du dessus de l'assise au bas du pied gauche (le pied est sous ce coin).
# 23 cm : verticale juste à droite du pied le plus proche, du sol au dessous du barreau repose-pieds le plus bas sur ce pied
# (la flèche du fournisseur va du sol au dessous du barreau).
#
# COORDONNÉES À MESURER sur _travail/03-cotes-base.png avant de lancer (python3 _travail/mesurer_cotes.py _travail/03-cotes-base.png
# donne les coins du dessus de l'assise et le bas des pieds ; le barreau se lit sur la colonne imprimée par ce script) :
COIN_G = (377, 243)    # coin GAUCHE du dessus de l'assise (avant gauche)
COIN_A = (525, 155)    # coin ARRIÈRE gauche, sommet de l'arrondi (le bord arrière est presque plat : l'extrême du script glissait à x 562)
COIN_D = (859, 188)    # coin DROIT du dessus de l'assise (arrière droit)
PIED_G = (396, 1044)   # bas du pied avant gauche (bord gauche), sous COIN_G
PIED_P = (702, 1092)   # bas du pied avant droit, le plus proche (bord gauche)
X23 = 688              # cote 23 cm : juste à gauche du pied avant droit (x 702-739) ; la base est sortie face large à GAUCHE,
                       # le vide à droite de ce pied (40 px) est trop étroit : étiquette posée à gauche de la ligne (LX23)
LX23 = 618             # x du centre de l'étiquette « 23 cm » (boîte d'environ 575 à 660, entre le pied arrière gauche et la ligne)
BARRE_P = 852          # dessous du barreau avant dans la colonne X23 (barreau de y 817 à 852)
DECAL = 46       # écart entre les bords de l'assise et les cotes obliques, en px
from PIL import Image, ImageDraw, ImageFont
import sys, math
assert None not in (COIN_G, COIN_A, COIN_D, PIED_G, PIED_P, X23, BARRE_P), "mesurer les coordonnées d'abord (voir l'en-tête)"
base = Image.open(sys.argv[1]).convert('RGB')
d = ImageDraw.Draw(base)
F = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 34, index=5)  # Medium
C = (34, 34, 34); LW = 2

def tirets(x1, y1, x2, y2, dash=9, gap=7):
    L = math.hypot(x2 - x1, y2 - y1); n = 0.0
    while n < L:
        a = n / L; b = min(n + dash, L) / L
        d.line([(x1 + (x2 - x1) * a, y1 + (y2 - y1) * a), (x1 + (x2 - x1) * b, y1 + (y2 - y1) * b)], fill=C, width=LW)
        n += dash + gap

def etiquette(cx, cy, txt):
    w = d.textlength(txt, font=F); h = 34
    d.rectangle([cx - w / 2 - 10, cy - h / 2 - 6, cx + w / 2 + 10, cy + h / 2 + 6], fill=(255, 255, 255))
    d.text((cx - w / 2, cy - h / 2 - 7), txt, font=F, fill=C)

def verticale(x, y1, y2, txt, tick=14, lx=None):
    d.line([(x, y1), (x, y2)], fill=C, width=LW)
    d.line([(x - tick, y1), (x + tick, y1)], fill=C, width=LW)
    d.line([(x - tick, y2), (x + tick, y2)], fill=C, width=LW)
    etiquette(x if lx is None else lx, (y1 + y2) / 2, txt)

def oblique(p1, p2, txt, decal=DECAL, tick=14, hors=0):
    # Cote parallèle au bord p1-p2, décalée de `decal` px vers le HAUT de l'image (hors de l'assise),
    # traits de rappel en tirets depuis les deux coins, petits traits perpendiculaires aux bouts.
    # `hors` > 0 pousse l'étiquette au-delà de la ligne si le bord est trop court pour la porter.
    (x1, y1), (x2, y2) = p1, p2
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = uy, -ux
    if ny > 0: nx, ny = -nx, -ny
    a = (x1 + nx * decal, y1 + ny * decal); b = (x2 + nx * decal, y2 + ny * decal)
    tirets(x1 + nx * 8, y1 + ny * 8, a[0] + nx * 10, a[1] + ny * 10)
    tirets(x2 + nx * 8, y2 + ny * 8, b[0] + nx * 10, b[1] + ny * 10)
    d.line([a, b], fill=C, width=LW)
    for (qx, qy) in (a, b):
        d.line([(qx - nx * tick, qy - ny * tick), (qx + nx * tick, qy + ny * tick)], fill=C, width=LW)
    etiquette((a[0] + b[0]) / 2 + nx * hors, (a[1] + b[1]) / 2 + ny * hors, txt)


# 30 cm et 30 cm : les deux côtés du carré de l'assise, sur les deux bords arrière du dessus
oblique(COIN_G, COIN_A, '30 cm', hors=30)   # bord court : étiquette poussée hors de la ligne, sinon elle mord sur le coin de l'assise
oblique(COIN_A, COIN_D, '30 cm')
# 72 cm : hauteur d'assise (= hauteur totale), à gauche
xv = min(COIN_G[0], PIED_G[0]) - 70
tirets(COIN_G[0] - 10, COIN_G[1], xv - 14, COIN_G[1]); tirets(PIED_G[0] - 10, PIED_G[1], xv - 14, PIED_G[1])
verticale(xv, COIN_G[1], PIED_G[1], '72 cm')
# 23 cm : repose-pieds, du sol (bas du pied avant droit) au dessous du barreau avant, le long du pied avant droit
verticale(X23, BARRE_P, PIED_P[1], '23 cm', tick=10, lx=LX23)
base.save(sys.argv[2])
