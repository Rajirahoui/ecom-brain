"""Met les pages brutes de Codex (brut/*.png) au format A4 prêt à imprimer.
  - noir et blanc STRICT (niveaux de gris seulement : aucune couleur ne peut sortir) ;
  - marges blanches recadrées, dessin centré sur A4 portrait 300 dpi (2480 x 3508 px), marge 12 mm ;
  - signale une page qui contient de la couleur ou des aplats gris (ombres) : à régénérer.
Sorties : a4/<nom>.png, Pack-de-dessin-Tildane.pdf (10 pages A4), planche.png (aperçu).
    python -I -X utf8 pack-dessin/mettre_en_a4.py      (depuis cadeaux-23-11/)"""
from pathlib import Path
from PIL import Image, ImageChops, ImageFilter, ImageOps, ImageStat

ICI = Path(__file__).resolve().parent
W, H, MARGE = 2480, 3508, 142  # A4 à 300 dpi, 12 mm


def niveaux(v):
    """Encre franche, papier blanc franc, bord des traits adouci (pas d'escalier)."""
    return 0 if v < 80 else 255 if v > 205 else round((v - 80) * 255 / 125)


def page(src):
    rgb = Image.open(src).convert('RGB')
    hsv = rgb.convert('HSV')
    s = hsv.getchannel('S').point(lambda x: 255 if x > 60 else 0)
    v = hsv.getchannel('V').point(lambda x: 255 if x > 60 else 0)
    couleur = ImageStat.Stat(ImageChops.multiply(s, v)).mean[0] / 255  # part de pixels vraiment colorés

    g = ImageOps.autocontrast(rgb.convert('L'), cutoff=0.5)
    encre = g.point(lambda x: 255 if x < 200 else 0)
    x0, y0, x1, y1 = encre.getbbox()
    g = g.crop((max(0, x0 - 8), max(0, y0 - 8), min(g.width, x1 + 8), min(g.height, y1 + 8)))

    k = min((W - 2 * MARGE) / g.width, (H - 2 * MARGE) / g.height)
    g = g.resize((round(g.width * k), round(g.height * k)), Image.LANCZOS)
    g = g.filter(ImageFilter.GaussianBlur(0.6)).point(niveaux)
    gris = sum(g.histogram()[40:216]) / (g.width * g.height)  # traits adoucis ~1-3 % ; ombres/aplats au-delà

    a4 = Image.new('L', (W, H), 255)
    a4.paste(g, ((W - g.width) // 2, (H - g.height) // 2))
    return a4, couleur, gris


def main():
    sources = sorted((ICI / 'brut').glob('*.png'))
    (ICI / 'a4').mkdir(exist_ok=True)
    pages = []
    for src in sources:
        a4, couleur, gris = page(src)
        a4.save(ICI / 'a4' / src.name, dpi=(300, 300))
        pages.append(a4)
        alerte = '  <-- COULEUR' if couleur > 0.002 else '  <-- OMBRES/APLATS GRIS ?' if gris > 0.04 else ''
        print(f'{src.stem:28} couleur {couleur:.2%}  gris {gris:.2%}{alerte}')
    if not pages:
        return print('aucune page dans brut/')

    pdf = ICI / 'Pack-de-dessin-Tildane.pdf'
    pages[0].save(pdf, save_all=True, append_images=pages[1:], resolution=300.0, quality=95)
    print(f'{pdf.name} : {len(pages)} pages, {pdf.stat().st_size / 1e6:.1f} Mo')

    t = 400  # planche d'aperçu 5 x 2
    planche = Image.new('L', (5 * t + 60, 2 * round(t * H / W) + 30), 200)
    for i, p in enumerate(pages):
        m = p.resize((t, round(t * H / W)), Image.LANCZOS)
        planche.paste(m, (10 + (i % 5) * (t + 10), 10 + (i // 5) * (m.height + 10)))
    planche.save(ICI / 'planche.png')


if __name__ == '__main__':
    main()
