# Guide « quelle hauteur d'assise » pour le tabouret de bar pliant noir à haut dossier, assise FIXE à 77 cm (Temu 604195763654611).
# Copie de ../../tabouret-pliant-effet-rotin-marron-80-cm-v2/_travail/guide_hauteurs.py (cas « hauteur fixe » du brief du 17-11,
# issu du gris ../../tabouret-tissu-lin-gris-clair-v2/_travail/guide_hauteurs.py) : un seul panneau, recentré sur la planche, celui du
# plan qui va avec l'assise. 77 cm + 25 à 30 cm = un plan de 102 à 107 cm : table haute (règle du brief : assise vers 75-80 cm, table
# haute de 105 cm). Panneau « Table haute, plan de 105 à 110 cm » : le plan conseillé de la fiche
# (fiches-produits/tabouret-pliant-noir-haut-dossier-77-cm.json, « Plan conseillé|105 à 110 cm », puce « Assise à 77 cm, pour une
# table haute de 105 à 110 cm »), pour que la page ne dise pas deux choses. Plan dessiné à 105 cm (28 cm d'écart).
# Silhouette = masque de 06-profil.png par seuil (tabouret noir), comme le pliant effet rotin : le blanc entre les tubes reste vide ;
# seules les zones claires enfermées de moins de 100 px (reflets) seraient bouchées : le triangle de l'articulation et le creux
# de l'arceau restent ouverts. Ce tabouret a un dossier : l'échelle se prend sur la hauteur d'assise,
# du dessus de l'assise (SEAT, mesuré sur 06-profil.png) au bas des pieds (SOL), comme le cannage.
# Usage : python3 guide_hauteurs.py <polices> <06-profil.png> <05-guide-hauteurs.png> <SOL> <SEAT>
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from scipy import ndimage
FONTS = sys.argv[1]; SRC = sys.argv[2]; OUT = sys.argv[3]
SOL = int(sys.argv[4]); SEAT = int(sys.argv[5])
# Code couleur demandé par Raji le 16/11 : celui du guide de Maison Pavane (fond #FBF9F7, brun #554433).
CREME = (251, 249, 247); NOIR = (85, 68, 51); GRIS = (112, 108, 104); TIRET = (176, 170, 163)
G = lambda s: ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', s)
def D(s, w='Regular'):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

# --- silhouette : seuil (tubes et résine noirs), ombre douce exclue
src = Image.open(SRC).convert('RGB'); W, H = src.size
a = np.array(src).min(axis=2)
m = Image.fromarray(((a < 200) * 255).astype('uint8'))
m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
fg = np.array(m) > 0
fg[SOL + 1:, :] = False                       # rien sous le bas des pieds
lab, n = ndimage.label(~fg)
tailles = ndimage.sum(np.ones_like(lab), lab, index=range(1, n + 1))
bord = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
for i, t in enumerate(tailles, start=1):
    if i not in bord and t < 100: fg[lab == i] = True   # 06-profil : trois zones enfermées (125, 678, 1287 px) = vides réels
                                                        # (triangle de l'articulation, creux de l'arceau) : on les garde ouvertes
m = Image.fromarray((fg * 255).astype('uint8')).filter(ImageFilter.MedianFilter(3))
bb = m.getbbox(); TOP = bb[1]
sil = m.crop((bb[0], TOP, bb[2], SOL + 1)); seat_off = SEAT - TOP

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
    sc = (assise_cm * g) / (sil.height - seat_off)
    s2 = sil.resize((max(1, int(sil.width * sc)), int(sil.height * sc)), Image.LANCZOS)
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
    print('silhouette', s2.size, 'en', (sx, sy), '; assise y', seat_y, '; plan y', top_y, '; avant', front, '; comptoir x', slab_x)

# Un seul panneau, recentré : même largeur que le pliant effet rotin (612 px).
LP = 612; X0 = (S - LP) // 2
panneau(X0, X0 + LP, 105, 77, '77 cm', '105 à 110 cm', 'Table haute', "plan de 105 à 110 cm")
centre('Assise fixe à 77 cm : pour un plan de 105 à 110 cm.', 1030, D(28, 'Medium'))
# logo de la boutique, comme dans l'en-tête du thème (.logo2) : LE / Tabouret / DE BAR
def espace(txt, f, y, track):
    w = sum(d.textlength(c, font=f) for c in txt) + track * (len(txt) - 1); x = (S - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=NOIR); x += d.textlength(c, font=f) + track
espace('LE', D(20, 'Regular'), 1094, 7)
centre('Tabouret', 1110, G(60))
espace('DE BAR', D(22, 'Medium'), 1176, 2)
img.save(OUT)
