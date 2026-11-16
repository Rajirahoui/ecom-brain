# Guide « quelle hauteur d'assise » pour le tabouret velours crème réglable (55 à 77 cm).
# Silhouette = masque de 05-profil.png ; colonne raccourcie pour l'assise basse.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS = sys.argv[1]; SRC = sys.argv[2]; OUT = sys.argv[3]
CREME = (242, 241, 231); NOIR = (23, 23, 23); GRIS = (95, 95, 90)
G = lambda s: ImageFont.truetype(f'{FONTS}/Gloock-Regular.ttf', s)
def D(s, w='Regular'):
    f = ImageFont.truetype(f'{FONTS}/DMSans.ttf', s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

# --- silhouette
src = Image.open(SRC).convert('RGB'); W, H = src.size; px = src.load()
ff = src.copy()
for c in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]:
    ImageDraw.floodfill(ff, c, (255, 0, 255), thresh=28)
fp = ff.load(); m = Image.new('L', (W, H), 0); mp = m.load()
for y in range(H):
    for x in range(W):
        if fp[x, y] != (255, 0, 255): mp[x, y] = 255
m = m.filter(ImageFilter.MedianFilter(5))
bb = m.getbbox(); TOP, SOL = bb[1], 1146          # sol = bas du socle
SEAT = 302                                         # dessus de l'assise
K = (SOL - SEAT) / 77.0                            # px par cm : la photo = assise au plus haut

def silhouette(assise_cm):
    retire = int(round((77 - assise_cm) * K))
    if retire <= 0: return m.crop((0, TOP, W, SOL + 1)), SEAT - TOP
    c1, c2 = 560, 560 + retire                     # tronçon de colonne seule, sous la manette
    haut = m.crop((0, TOP, W, c1)); bas = m.crop((0, c2, W, SOL + 1))
    out = Image.new('L', (W, haut.height + bas.height), 0)
    out.paste(haut, (0, 0)); out.paste(bas, (0, haut.height))
    return out, SEAT - TOP

# --- planche
S = 1254; img = Image.new('RGB', (S, S), CREME); d = ImageDraw.Draw(img)
def centre(txt, y, f, col=NOIR):
    w = d.textlength(txt, font=f); d.text(((S - w) / 2, y), txt, font=f, fill=col)
centre("Quelle hauteur d'assise", 70, G(64)); centre("pour votre plan ?", 145, G(64))
centre("Comptez 25 à 30 cm entre l'assise et le dessus du plan.", 245, D(30), GRIS)

g = 5.0                    # px par cm sur la planche
FLOOR = 1010
def tirets_v(x, y1, y2, col=GRIS):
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
    slab_x = front + 190
    d.rectangle([slab_x, top_y, slab_x + 60, FLOOR], fill=NOIR)
    d.rectangle([front - 40, top_y, slab_x + 60, top_y + 16], fill=NOIR)
    xg = front + 95
    tirets_v(xg, seat_y, FLOOR); label(xg, (seat_y + FLOOR) / 2, plage_assise)
    tirets_v(xg, top_y + 16, seat_y); label(xg, (top_y + 16 + seat_y) / 2, '25 à 30 cm', D(24, 'SemiBold'))
    xp = x1 - 22
    tirets_v(xp, top_y, FLOOR); label(xp, top_y - 34, f'{plan_cm} cm', ancre='r')
    d.rectangle([x0, 1060, x1, 1150], fill=NOIR)
    f1 = G(40); f2 = D(26)
    d.text((x0 + 28, 1080), titre, font=f1, fill=CREME)
    w = d.textlength(sous_titre, font=f2); d.text((x1 - 28 - w, 1092), sous_titre, font=f2, fill=CREME)

panneau(50, 602, 90, 62, '60 à 65 cm', 'Îlot', "plan d'environ 90 cm")
panneau(652, 1204, 105, 77, '75 à 77 cm', 'Table haute', "plan d'environ 105 cm")
centre('Ce tabouret se règle de 55 à 77 cm : il convient aux deux.', 1180, D(30, 'Medium'))
img.save(OUT)
