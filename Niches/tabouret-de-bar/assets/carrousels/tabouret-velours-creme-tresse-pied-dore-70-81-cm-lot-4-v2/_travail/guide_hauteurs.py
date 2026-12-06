# Guide « quelle hauteur d'assise » du tabouret en velours crème, dossier large tressé en losanges, vérin, boucle repose-pieds et socle dorés,
# réglable de 70 à 81 cm (Temu 605563962411782). PC, 06-12. Copie du guide du N133 : deux panneaux, bar et table haute (un îlot de 90 cm est
# trop bas pour ce tabouret). Constantes reprises sur _travail/06-profil-brut.png : échelle prise sur le socle rond, 37 cm (fiche) : x 375 à 898,
# soit 14,1 px/cm (contrôle : dossier 21 cm au-dessus de l'assise, y = 50). Dessus de l'assise y = 347, levier jusqu'à y = 585, colonne nue
# 592-800, repose-pieds 805-845, colonne nue 850-1040, cône 1045-1120, socle vu de haut 1120-1209. Repose-pieds supposé fixe.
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
src = Image.open(SRC).convert('RGB'); W, H = src.size; px = src.load()
ff = src.copy()
for c in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]:
    ImageDraw.floodfill(ff, c, (255, 0, 255), thresh=28)
fp = ff.load(); m = Image.new('L', (W, H), 0); mp = m.load()
for y in range(H):
    for x in range(W):
        if fp[x, y] != (255, 0, 255): mp[x, y] = 255
# Vides fermés que le remplissage depuis les coins laisse pleins : entre le bas du dossier tressé et l'assise (dossier ouvert en bas), et
# l'intérieur de la boucle du repose-pieds. Seul le blanc pur de la photo (min > 240) y est retiré : le velours crème reste.
for (x0, y0, x1, y1) in [(370, 330, 600, 400), (655, 812, 860, 832)]:
    for y in range(y0, y1):
        for x in range(x0, x1):
            if min(px[x, y]) > 240: mp[x, y] = 0
# Socle rond vu un peu de haut (y 1120 à 1209) : sur un profil, colonne, cône puis plaque plate.
for y in range(1045, H):
    for x in range(W): mp[x, y] = 0
dm = ImageDraw.Draw(m)
dm.rectangle([604, 1045, 668, 1120], fill=255)
dm.polygon([(604, 1120), (668, 1120), (740, 1190), (532, 1190)], fill=255)
dm.rectangle([375, 1190, 898, 1209], fill=255)
m = m.filter(ImageFilter.MedianFilter(5))
bb = m.getbbox(); TOP, SOL = bb[1], 1209         # sol = bas de la plaque redessinée
SEAT = 347                                         # dessus de l'assise
K = (898 - 375) / 37.0                             # px par cm : socle rond de 37 cm
PHOTO_CM = (SOL - SEAT) / K                        # hauteur d'assise de la photo (~61 cm)

# Colonne seule, sans levier ni repose-pieds : 592-800 (entre le levier et le repose-pieds) puis 850-1040 (sous le repose-pieds).
ZONES = [(592, 800), (850, 1040)]
TRANCHE = (600, 790)                               # tranche de colonne nue, répétée pour rallonger
def silhouette(assise_cm):
    delta = int(round((assise_cm - PHOTO_CM) * K))
    if delta >= 0:                                   # rallonger : la tranche est insérée sous le repose-pieds
        haut = m.crop((0, TOP, W, TRANCHE[0])); bas = m.crop((0, TRANCHE[0], W, SOL + 1))
        tr = m.crop((0, TRANCHE[0], W, TRANCHE[1])); morceaux = [haut]
        reste = delta
        while reste > 0:
            h = min(reste, tr.height); morceaux.append(tr.crop((0, 0, W, h))); reste -= h
        morceaux.append(bas)
    else:                                            # raccourcir, comme le bordeaux
        retire = -delta; morceaux, debut = [], TOP
        for a, b in ZONES:
            if retire <= 0: break
            r = min(retire, b - a)
            morceaux.append(m.crop((0, debut, W, a))); debut = a + r; retire -= r
        morceaux.append(m.crop((0, debut, W, SOL + 1)))
    out = Image.new('L', (W, sum(x.height for x in morceaux)), 0); y = 0
    for x in morceaux: out.paste(x, (0, y)); y += x.height
    return out, SEAT - TOP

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
    f1 = G(40); f2 = D(24)   # 24 au lieu de 26 : « Table haute » et « plan d'environ 102 cm » ne laissaient que 12 px
    d.text((x0 + 28, 944), titre, font=f1, fill=CREME)
    w = d.textlength(sous_titre, font=f2); d.text((x1 - 28 - w, 956), sous_titre, font=f2, fill=CREME)

panneau(50, 602, 100, 72, '70 à 75 cm', 'Bar', "plan d'environ 100 cm")
panneau(652, 1204, 105, 78, '75 à 81 cm', 'Table haute', "plan d'environ 105 cm")
centre('Ce tabouret se règle de 70 à 81 cm : pour un plan de 95 à 110 cm.', 1030, D(28, 'Medium'))
# logo de la boutique, comme dans l'en-tête du thème (.logo2) : LE / Tabouret / DE BAR
def espace(txt, f, y, track):
    w = sum(d.textlength(c, font=f) for c in txt) + track * (len(txt) - 1); x = (S - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=NOIR); x += d.textlength(c, font=f) + track
espace('LE', D(20, 'Regular'), 1094, 7)
centre('Tabouret', 1110, G(60))
espace('DE BAR', D(22, 'Medium'), 1176, 2)
import os
if os.environ.get('MASQUE'): m.save(OUT.replace('.png', '-masque.png'))
img.save(OUT)
