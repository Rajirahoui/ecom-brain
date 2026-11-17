# Guide « quelle hauteur d'assise » pour le tabouret en rotin tressé naturel, assise FIXE à 66 cm (Temu 604384222104195).
# Copie du guide du gris (et de l'adaptation à quatre pieds du scandinave). Hauteur fixe (brief § 3) : un seul panneau, recentré.
# Règle du brief : 25 à 30 cm entre l'assise et le plan, soit 66 + 25 à 30 = un plan de 91 à 96 cm. Le panneau dessine donc
# un îlot de 95 cm (et pas 90 cm : l'écart ne serait que de 24 cm). Le fabricant conseille un plan de 89 à 99 cm, idéalement 96 cm.
# Silhouette = masque de 06-profil.png, entière (rien à raccourcir : pas de colonne).
# Usage : guide_hauteurs.py <polices> <06-profil.png> <sortie> <y du sol> <y du dessus de l'assise>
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
# Coque tressée ajourée et pieds fins : on garde ce qui n'est pas du fond blanc (rotin saturé ou acier sombre),
# puis on referme les jours du tressage pour que la coque se lise comme une forme pleine. L'ombre grise sous les pieds
# (claire et peu saturée) reste dehors.
src = Image.open(SRC).convert('RGB'); W, H = src.size; px = src.load()
m = Image.new('L', (W, H), 0); mp = m.load()
for y in range(H):
    for x in range(W):
        r, g, b = px[x, y]
        if max(r, g, b) - min(r, g, b) > 45 or max(r, g, b) < 120: mp[x, y] = 255
m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))   # fermeture : bouche les jours du tressage
# La coque (au-dessus du cadre d'assise, y < 580 sur 06-profil.png) est refermée plus fort : il restait des jours blancs dans le tressage.
haut = m.crop((0, 0, W, 580)).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.MinFilter(17)); m.paste(haut, (0, 0))
m = m.filter(ImageFilter.MedianFilter(5))
bb = m.getbbox(); TOP = bb[1]
SOL = int(sys.argv[4]); SEAT = int(sys.argv[5])   # bas des pieds et dessus de l'assise, mesurés sur 06-profil.png
def silhouette(assise_cm):
    return m.crop((0, TOP, W, SOL + 1)), SEAT - TOP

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

def panneau(x0, x1, plan_cm, assise_cm, plage_assise, titre, sous_titre):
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
    tirets_v(xg, seat_y, FLOOR); label(xg, (seat_y + FLOOR) / 2, plage_assise, D(24, 'SemiBold'))
    tirets_v(xg, top_y + 16, seat_y); label(xg, (top_y + 16 + seat_y) / 2, '25 à 30 cm', D(24, 'SemiBold'))
    xp = x1 - 22
    tirets_v(xp, top_y, FLOOR); label(xp, top_y - 34, f'{plan_cm} cm', ancre='r')
    d.rectangle([x0, 932, x1, 1010], fill=NOIR)
    f1 = G(40); f2 = D(26)
    d.text((x0 + 28, 944), titre, font=f1, fill=CREME)
    w = d.textlength(sous_titre, font=f2); d.text((x1 - 28 - w, 956), sous_titre, font=f2, fill=CREME)

X0 = (S - 552) // 2                                 # un seul panneau, même largeur que ceux du gris, centré
panneau(X0, X0 + 552, 95, 66, '66 cm', 'Îlot', "plan d'environ 95 cm")
centre('Assise fixe à 66 cm : ce tabouret va avec un plan de 91 à 96 cm.', 1030, D(28, 'Medium'))
# logo de la boutique, comme dans l'en-tête du thème (.logo2) : LE / Tabouret / DE BAR
def espace(txt, f, y, track):
    w = sum(d.textlength(c, font=f) for c in txt) + track * (len(txt) - 1); x = (S - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=NOIR); x += d.textlength(c, font=f) + track
espace('LE', D(20, 'Regular'), 1094, 7)
centre('Tabouret', 1110, G(60))
espace('DE BAR', D(22, 'Medium'), 1176, 2)
img.save(OUT)
