# Guide « quelle hauteur d'assise » pour le tabouret de bar pliant noir, assise FIXE à 80 cm (Temu 608917560108173).
# PC, 18-11 : copie de ../../tabouret-pliant-effet-rotin-marron-80-cm-v2/_travail/guide_hauteurs.py (Mac), mêmes valeurs (80 cm, plan de 105 à 110 cm,
# « Plan conseillé » de fiches-produits/tabouret-pliant-noir-80-cm.json). Le reste de l'en-tête est celui du marron.
# ---
# Guide « quelle hauteur d'assise » pour le tabouret de bar pliant effet rotin marron, assise FIXE à 80 cm (Temu 603357506816352).
# Copie de ../../tabouret-acacia-rond-75-cm-v2/_travail/guide_hauteurs.py (cas « hauteur fixe » du brief du 17-11, issu du gris
# ../../tabouret-tissu-lin-gris-clair-v2/_travail/guide_hauteurs.py) : un seul panneau, recentré sur la planche, celui du plan qui
# va avec l'assise. 80 cm + 25 à 30 cm = un plan de 105 à 110 cm : table haute (règle du brief : assise vers 75-80 cm, table haute
# de 105 cm), « plan de 105 à 110 cm », le plan conseillé de la fiche (fiches-produits/tabouret-pliant-effet-rotin-marron-80-cm.json).
# Silhouette = masque de 06-profil.png par seuil, entière (pieds en X, rien à raccourcir) : le blanc entre les pieds croisés reste
# vide ; les petites zones claires enfermées (reflets du laquage) sont bouchées.
# Rien à mesurer : le haut du masque est le dessus de l'assise, le bas est le dessous des embouts.
# Lancer : python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS = sys.argv[1]; SRC = sys.argv[2]; OUT = sys.argv[3]
# Code couleur demandé par Raji le 16/11 : celui du guide de Maison Pavane (fond #FBF9F7, brun #554433).
CREME = (251, 249, 247); NOIR = (85, 68, 51); GRIS = (112, 108, 104); TIRET = (176, 170, 163)
G = lambda s: ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', s)
def D(s, w='Regular'):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

# --- silhouette
# Masque par seuil (pas par remplissage depuis les coins comme le gris) : le blanc enfermé entre les pieds et les traverses
# doit rester vide, sinon le piètement devient un trapèze plein.
src = Image.open(SRC).convert('RGB'); W, H = src.size; px = src.load()
m = Image.new('L', (W, H), 0); mp = m.load()
for y in range(H):
    for x in range(W):
        if min(px[x, y]) < 200: mp[x, y] = 255
m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
# Gardé du métal noir : les reflets laissent parfois des îlots clairs DANS les pieds : toute zone claire enfermée de moins de 3000 px
# (reflet) passe en noir ; les grandes zones claires (sous l'assise, entre les pieds) et celles qui touchent le bord restent vides.
import numpy as np
from scipy import ndimage
fg = np.array(m) > 0
lab, n = ndimage.label(~fg)
tailles = ndimage.sum(np.ones_like(lab), lab, index=range(1, n + 1))
bord = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
for i, t in enumerate(tailles, start=1):
    if i not in bord and t < 3000: fg[lab == i] = True
m = Image.fromarray((fg * 255).astype('uint8')).filter(ImageFilter.MedianFilter(3))
# Pas de dossier : le haut du masque est le dessus de l'assise, le bas est le dessous des pieds.
sil = m.crop(m.getbbox())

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
    sc = (assise_cm * g) / sil.height
    s2 = sil.resize((max(1, int(sil.width * sc)), int(sil.height * sc)), Image.LANCZOS)
    s2 = s2.crop(s2.getbbox())
    sx = x0 + 40; sy = FLOOR - s2.height
    img.paste(Image.new('RGB', s2.size, NOIR), (sx, sy), s2)
    seat_y = FLOOR - assise_cm * g; front = sx + s2.width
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

# Un seul panneau, recentré : même largeur que ceux du gris (552 px), plus 60 px pour l'étiquette « 105 à 110 cm ».
# Plan dessiné à 108 cm (milieu de la plage), assise à 80 cm.
LP = 612; X0 = (S - LP) // 2
panneau(X0, X0 + LP, 108, 80, '80 cm', '105 à 110 cm', 'Table haute', "plan de 105 à 110 cm")
centre('Assise fixe à 80 cm : pour un plan de 105 à 110 cm.', 1030, D(28, 'Medium'))
# logo de la boutique, comme dans l'en-tête du thème (.logo2) : LE / Tabouret / DE BAR
def espace(txt, f, y, track):
    w = sum(d.textlength(c, font=f) for c in txt) + track * (len(txt) - 1); x = (S - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=NOIR); x += d.textlength(c, font=f) + track
espace('LE', D(20, 'Regular'), 1094, 7)
centre('Tabouret', 1110, G(60))
espace('DE BAR', D(22, 'Medium'), 1176, 2)
img.save(OUT)
