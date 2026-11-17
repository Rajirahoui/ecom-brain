# Guide « quelle hauteur d'assise » pour le tabouret simili cuir marron cognac capitonné, assise FIXE à 66,5 cm (Temu 601102599222829).
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/guide_hauteurs.py, dans sa version « hauteur fixe » à quatre pieds
# de ../../tabouret-plastique-noir-ajoure-65-cm-v2/_travail/guide_hauteurs.py : un seul panneau, recentré sur la planche, celui de l'îlot.
# 66,5 cm + 25 à 30 cm = un îlot de 90 à 95 cm (le plan conseillé de la fiche). Pas de table haute de 105 cm (38,5 cm d'écart).
# Silhouette = masque de 06-profil.png, entière : pas de colonne à raccourcir (quatre pieds, pas de vérin).
# Masque en deux parties : au-dessus du bas de l'assise, remplissage depuis les coins (dossier et assise pleins) ;
# en dessous, seuil (le blanc enfermé entre les pieds, le repose-pieds et l'assise reste vide).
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

# --- silhouette : SEAT = dessus de l'assise à l'avant, COUPE = bas du coussin d'assise, mesurés sur 06-profil.png
#     (balayage des lignes non blanches). À remplir une fois l'image générée : le script refuse de tourner sans.
SEAT, COUPE = None, None
assert SEAT and COUPE, 'mesurer SEAT et COUPE sur 06-profil.png'
src = Image.open(SRC).convert('RGB'); W, H = src.size; px = src.load()
ff = src.copy()
for c in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]:
    ImageDraw.floodfill(ff, c, (255, 0, 255), thresh=28)
fp = ff.load(); m = Image.new('L', (W, H), 0); mp = m.load()
for y in range(H):
    for x in range(W):
        if y < COUPE:
            if fp[x, y] != (255, 0, 255): mp[x, y] = 255
        elif min(px[x, y]) < 200: mp[x, y] = 255
m = m.filter(ImageFilter.MedianFilter(3))
bb = m.getbbox(); TOP = bb[1]
sil = m.crop(bb); seat_off = SEAT - TOP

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

# Un seul panneau, recentré : même largeur que ceux du gris (552 px), plus 60 px pour l'étiquette « 90 à 95 cm ».
# Plan dessiné à 93 cm (milieu de 90 à 95) : 26,5 cm au-dessus de l'assise.
LP = 612; X0 = (S - LP) // 2
panneau(X0, X0 + LP, 93, 66.5, '66,5 cm', '90 à 95 cm', 'Îlot', "plan de 90 à 95 cm")
centre('Assise fixe à 66,5 cm : pour un îlot de 90 à 95 cm.', 1030, D(28, 'Medium'))
# logo de la boutique, comme dans l'en-tête du thème (.logo2) : LE / Tabouret / DE BAR
def espace(txt, f, y, track):
    w = sum(d.textlength(c, font=f) for c in txt) + track * (len(txt) - 1); x = (S - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=NOIR); x += d.textlength(c, font=f) + track
espace('LE', D(20, 'Regular'), 1094, 7)
centre('Tabouret', 1110, G(60))
espace('DE BAR', D(22, 'Medium'), 1176, 2)
img.save(OUT)
