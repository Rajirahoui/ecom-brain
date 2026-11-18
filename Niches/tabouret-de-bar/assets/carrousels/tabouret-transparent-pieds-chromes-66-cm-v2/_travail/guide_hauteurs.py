# Guide « quelle hauteur d'assise » pour le tabouret de bar transparent à pieds chromés, assise FIXE à 66 cm (Temu 603524406589858).
# Copie de ../../tabouret-cannage-rotin-bois-66-cm-v2/_travail/guide_hauteurs.py (même assise fixe à 66 cm, même plan conseillé
# de 90 à 96 cm dans la fiche), cas « hauteur fixe » du brief du 17-11 : un seul panneau, recentré sur la planche.
# 66 cm + 25 à 30 cm = un plan de 91 à 96 cm. Panneau « Îlot de cuisine, plan de 90 à 96 cm » : le plan conseillé de la fiche
# (fiches-produits/tabouret-transparent-pieds-chromes-66-cm.json, « Plan conseillé|90 à 96 cm », puce « Assise à 66 cm, pour un
# plan de 90 à 96 cm »), pour que la page ne dise pas deux choses. Comptoir dessiné à 93 cm (27 cm d'écart). Pas de table haute.
# Silhouette = masque de 06-profil.png, entière (pas de vérin à raccourcir). Panneau de 612 px, comme le cannage.
#
# Masque : remplissage du fond depuis les coins, plus des points pris dans le fond enfermé (entre les pieds, l'anneau et l'assise) ;
# près du sol, seuls le chrome et les patins noirs sont gardés (pas l'ombre portée grise).
# Coque transparente : l'intérieur de la coque est presque blanc, comme le fond. Voir TRANSPARENT plus bas.
#
# Usage : [MASQUE=1] python3 guide_hauteurs.py <polices> <06-profil.png> <05-guide-hauteurs.png> <SOL> <SEAT> [x,y;x,y… points du fond enfermé] [seuil]
#   SOL  = y du bas des pieds sur 06-profil.png ; SEAT = y du dessus de l'assise sur 06-profil.png.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS = sys.argv[1]; SRC = sys.argv[2]; OUT = sys.argv[3]
SOL = int(sys.argv[4]); SEAT = int(sys.argv[5])
GRAINES = [tuple(int(v) for v in p.split(',')) for p in sys.argv[6].split(';') if p] if len(sys.argv) > 6 else []
SEUIL = int(sys.argv[7]) if len(sys.argv) > 7 else 6
# Code couleur demandé par Raji le 16/11 : celui du guide de Maison Pavane (fond #FBF9F7, brun #554433).
CREME = (251, 249, 247); NOIR = (85, 68, 51); GRIS = (112, 108, 104); TIRET = (176, 170, 163)
G = lambda s: ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', s)
def D(s, w='Regular'):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

# --- silhouette
src = Image.open(SRC).convert('RGB'); W, H = src.size; px = src.load()
ff = src.copy()
for c in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)] + GRAINES:
    ImageDraw.floodfill(ff, c, (255, 0, 255), thresh=SEUIL)
# TRANSPARENT : l'intérieur de la coque est un gris très clair (242 à 245) et le fond un blanc de 253 à 255. Avec un seuil de 6
# (14 chez le cannage), le remplissage depuis les coins s'arrête au bord de la coque : la coque entière reste dans la silhouette.
# Les points GRAINES vident le fond enfermé entre les deux pieds, l'anneau et l'assise.
# Près du sol, seuls les patins noirs sont gardés : le chrome y touche l'ombre grise portée, qu'on ne veut pas.
fp = ff.load(); m = Image.new('L', (W, H), 0); mp = m.load()
for y in range(H):
    for x in range(W):
        p = px[x, y]
        if y > SOL - 20:   # près du sol : les patins noirs seuls, pas l'ombre grise portée sous les pieds
            if max(p) < 90: mp[x, y] = 255
        elif fp[x, y] != (255, 0, 255): mp[x, y] = 255
m = m.filter(ImageFilter.MedianFilter(5))
bb = m.getbbox(); TOP = bb[1]
def silhouette(assise_cm):
    return m.crop((0, TOP, W, SOL + 1)), SEAT - TOP
import os
if os.environ.get('MASQUE'): m.save(OUT.replace('.png', '-masque.png'))   # MASQUE=1 : garde le masque pour le contrôler

# --- planche
S = 1254; img = Image.new('RGB', (S, S), CREME); d = ImageDraw.Draw(img)
def centre(txt, y, f, col=NOIR):
    w = d.textlength(txt, font=f); d.text(((S - w) / 2, y), txt, font=f, fill=col)
centre("Quelle hauteur d'assise", 40, G(58)); centre("pour votre plan ?", 108, G(58))
centre("Comptez 25 à 30 cm entre l'assise et le dessus du plan.", 198, D(30), GRIS)

g = 4.5                    # px par cm sur la planche
FLOOR = 890
def tirets_v(x, y1, y2, col=TIRET):
    y = y1
    while y < y2: d.line([(x, y), (x, min(y + 10, y2))], fill=col, width=2); y += 17
    d.line([(x - 10, y1), (x + 10, y1)], fill=col, width=2); d.line([(x - 10, y2), (x + 10, y2)], fill=col, width=2)
def label(x, y, txt, f=None, ancre='m'):
    f = f or D(28, 'SemiBold'); w = d.textlength(txt, font=f)
    xx = x - w / 2 if ancre == 'm' else (x - w if ancre == 'r' else x)
    d.rectangle([xx - 8, y - 20, xx + w + 8, y + 20], fill=CREME)
    d.text((xx, y - 19), txt, font=f, fill=NOIR)

def panneau(x0, x1, plan_cm, assise_cm, txt_assise, txt_plan, titre, sous_titre):
    d.line([(x0, FLOOR), (x1, FLOOR)], fill=NOIR, width=6)
    sil, seat_off = silhouette(assise_cm)
    sc = (assise_cm * g) / (sil.height - seat_off)
    sil = sil.resize((int(sil.width * sc), int(sil.height * sc)), Image.LANCZOS)
    sil = sil.crop(sil.getbbox())
    sx = x0 + 20; sy = FLOOR - sil.height
    img.paste(Image.new('RGB', sil.size, NOIR), (sx, sy), sil)
    seat_y = FLOOR - assise_cm * g; front = sx + sil.width
    top_y = FLOOR - plan_cm * g
    slab_x = min(front + 190, x1 - 100)   # le comptoir reste dans le panneau
    d.rectangle([slab_x, top_y, slab_x + 60, FLOOR], fill=NOIR)
    d.rectangle([front - 40, top_y, slab_x + 60, top_y + 16], fill=NOIR)
    xg = (front + slab_x) // 2
    tirets_v(xg, seat_y, FLOOR); label(xg, (seat_y + FLOOR) / 2, txt_assise, D(24, 'SemiBold'))
    tirets_v(xg, top_y + 16, seat_y); label(xg, (top_y + 16 + seat_y) / 2, '25 à 30 cm', D(24, 'SemiBold'))
    xp = x1 - 22
    tirets_v(xp, top_y, FLOOR); label(xp, top_y - 34, txt_plan, ancre='r')
    d.rectangle([x0, 932, x1, 1010], fill=NOIR)
    f1 = G(40); f2 = D(26)
    d.text((x0 + 28, 944), titre, font=f1, fill=CREME)
    w = d.textlength(sous_titre, font=f2); d.text((x1 - 28 - w, 956), sous_titre, font=f2, fill=CREME)

# Un seul panneau, recentré : largeur des panneaux du gris (552 px) plus 60 px, comme le scandinave et l'industriel.
LP = 612; X0 = (S - LP) // 2
panneau(X0, X0 + LP, 93, 66, '66 cm', '90 à 96 cm', 'Îlot de cuisine', "plan de 90 à 96 cm")
centre('Assise fixe à 66 cm : pour un plan de 90 à 96 cm.', 1030, D(28, 'Medium'))
# logo de la boutique, comme dans l'en-tête du thème (.logo2) : LE / Tabouret / DE BAR
def espace(txt, f, y, track):
    w = sum(d.textlength(c, font=f) for c in txt) + track * (len(txt) - 1); x = (S - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=NOIR); x += d.textlength(c, font=f) + track
espace('LE', D(20, 'Regular'), 1094, 7)
centre('Tabouret', 1110, G(60))
espace('DE BAR', D(22, 'Medium'), 1176, 2)
img.save(OUT)
