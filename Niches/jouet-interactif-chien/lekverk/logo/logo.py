"""Logo Tildane « dans l'esprit » du logo du concurrent (blocs de jeu + mot en Poppins SemiBold, mêmes couleurs),
mais redessiné : trois blocs plats arrondis en pyramide (2 + 1), pas une tour de cubes isométriques.
Sorties : tildane-logo-clair.png (fond clair), tildane-logo-fonce.png (fond foncé), tildane-icone.png,
tildane-favicon-512.png, tildane-favicon-32.png.  Usage : python logo.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent
X = 4                      # suréchantillonnage, réduit à la fin
MARINE, CREME = (32, 47, 78), (255, 249, 239)
BLOCS = [  # (couleur, ombre)
    ((54, 166, 154), (29, 141, 129)),   # sarcelle
    ((240, 114, 92), (204, 84, 66)),    # corail
    ((245, 200, 66), (209, 151, 28)),   # jaune
]

def icone(cote):
    """Pyramide de 3 blocs dans un carré de `cote` px (déjà suréchantillonné)."""
    im = Image.new('RGBA', (cote, cote), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    b = int(cote * 0.43); g = int(cote * 0.05); r = int(b * 0.22); o = int(b * 0.09)
    x0 = (cote - (2 * b + g + o)) // 2; y_bas = cote - b - o
    places = [(x0, y_bas, 0), (x0 + b + g, y_bas, 1), (x0 + (b + g) // 2, y_bas - b - g, 2)]
    for x, y, k in places:
        c, ombre = BLOCS[k]
        d.rounded_rectangle((x + o, y + o, x + b + o, y + b + o), r, fill=ombre)     # épaisseur
        d.rounded_rectangle((x, y, x + b, y + b), r, fill=c)
        reflet = tuple(int(v + (255 - v) * 0.38) for v in c)
        d.rounded_rectangle((x + b * 0.18, y + b * 0.16, x + b * 0.5, y + b * 0.27), r // 3, fill=reflet)  # reflet opaque
    return im

def logo(couleur_texte, h=280, texte='Tildane'):
    H = h * X
    police = ImageFont.truetype(str(ICI / 'polices/Poppins-SemiBold.ttf'), int(H * 0.62))
    gauche, haut, droite, bas = police.getbbox(texte)
    ic = icone(int(H * 0.86))
    marge = int(H * 0.08); esp = int(H * 0.10)
    W = marge + ic.width + esp + (droite - gauche) + marge
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    im.alpha_composite(ic, (marge, (H - ic.height) // 2))
    d = ImageDraw.Draw(im)
    # mot centré sur la hauteur des majuscules et des ascendantes
    d.text((marge + ic.width + esp - gauche, (H - (bas - haut)) // 2 - haut), texte, font=police, fill=couleur_texte)
    im = im.crop(im.getbbox())
    return im.resize((im.width // X, im.height // X), Image.LANCZOS)

if __name__ == '__main__':
    logo(MARINE).save(ICI / 'tildane-logo-clair.png')
    logo(CREME).save(ICI / 'tildane-logo-fonce.png')
    ic = icone(512 * X); ic.resize((512, 512), Image.LANCZOS).save(ICI / 'tildane-icone.png')
    fav = Image.new('RGBA', (512 * X, 512 * X), (0, 0, 0, 0)); dd = ImageDraw.Draw(fav)
    dd.rounded_rectangle((0, 0, 512 * X - 1, 512 * X - 1), 110 * X, fill=CREME + (255,))
    fav.alpha_composite(icone(400 * X), (56 * X, 50 * X))
    fav = fav.resize((512, 512), Image.LANCZOS); fav.save(ICI / 'tildane-favicon-512.png')
    fav.resize((32, 32), Image.LANCZOS).save(ICI / 'tildane-favicon-32.png')
    # planche de contrôle
    a, b = Image.open(ICI / 'tildane-logo-clair.png'), Image.open(ICI / 'tildane-logo-fonce.png')
    p = Image.new('RGB', (max(a.width, b.width) + 80, a.height + b.height + 160), CREME)
    p.paste(a, (40, 40), a); f = Image.new('RGB', (p.width, b.height + 80), (33, 70, 58)); f.paste(b, (40, 40), b); p.paste(f, (0, a.height + 80))
    p.save(ICI / 'planche-logo.png'); print('ok', a.size, b.size)
