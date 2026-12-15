from PIL import Image, ImageDraw, ImageFont
import sys

OUT = sys.argv[1]
W, H = 2700, 1300
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
F = "/System/Library/Fonts/Supplemental/Arial.ttf"
FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
f_center = ImageFont.truetype(FB, 50)
f_title = ImageFont.truetype(FB, 46)
f_item = ImageFont.truetype(F, 39)

DARK = (45, 42, 80)
ORANGE = (242, 135, 5)
LIGHT = (253, 241, 226)
GREY = (90, 90, 90)

cx, cy = W // 2, H // 2

branches = [
    # (titre, éléments, centre de la boîte)
    ("Quoi ?", ["aliments complets et complémentaires", "humide (pâtée), sec (croquettes)",
                "friandises, aliments diététiques", "chaton, adulte, senior, stérilisé"], (470, 215)),
    ("Qui ?", ["ménages qui ont un chat", "fabricants et marques",
               "magasins, animaleries, vétérinaires", "SPF Santé publique, AFSCA, UE"], (2230, 215)),
    ("Où ?", ["Belgique : Wallonie, Flandre, Bruxelles", "supermarchés et hard discount",
              "animaleries spécialisées", "vente en ligne"], (410, 650)),
    ("Quand ?", ["en 2026 (données 2024 à 2026)", "achats réguliers, toute l'année",
                 "prévisions des prochaines années"], (2300, 650)),
    ("Comment ?", ["étiquette : composition, ration", "langues selon la Région",
                   "allégations à prouver", "prix, promotions, formats"], (470, 1085)),
    ("Pourquoi ?", ["nourrir son chat chaque jour", "santé, poids, stérilisation",
                    "budget des ménages, inflation", "confiance dans la marque"], (2230, 1085)),
]

def box_size(title, items):
    w = max([d.textlength(title, font=f_title)] + [d.textlength("• " + t, font=f_item) for t in items]) + 60
    h = 70 + 52 * len(items) + 30
    return w, h

# liens d'abord
for title, items, (bx, by) in branches:
    d.line([(cx, cy), (bx, by)], fill=ORANGE, width=6)

# centre
ct = ["La nourriture pour chats", "en Belgique en 2026"]
cw = max(d.textlength(t, font=f_center) for t in ct) + 230
chh = 170
d.ellipse([cx - cw / 2, cy - chh / 2 - 10, cx + cw / 2, cy + chh / 2 + 10], fill=DARK)
for i, t in enumerate(ct):
    tw = d.textlength(t, font=f_center)
    d.text((cx - tw / 2, cy - 62 + i * 62), t, font=f_center, fill="white")

for title, items, (bx, by) in branches:
    w, h = box_size(title, items)
    x0, y0 = bx - w / 2, by - h / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=22, fill=LIGHT, outline=ORANGE, width=4)
    d.text((x0 + 30, y0 + 16), title, font=f_title, fill=DARK)
    for i, t in enumerate(items):
        d.text((x0 + 30, y0 + 78 + i * 52), "• " + t, font=f_item, fill=GREY)

img = img.crop((0, 40, W, 1265))
img.save(OUT)
print(OUT, img.size)
