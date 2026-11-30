"""Bannière de confiance Le Tabouret de Bar, sur le modèle Tildane : logo, pastille d'avis réels, 3 promesses réelles."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).parent
POL = Path(r"c:/Users/redle/OneDrive/Bureau/Ecom Brain Reda/Niches/tabouret-de-bar/assets/carrousels/_polices")
NOIR, BLANC, VERT, GRIS = (23, 23, 23), (255, 255, 255), (49, 94, 73), (90, 90, 90)
K = 2                       # dessin à 2x puis réduction : bords nets
W, H = 1100 * K, 300 * K


def dm(taille, graisse=b"Regular"):
    f = ImageFont.truetype(str(POL / "DMSans.ttf"), taille * K)
    f.set_variation_by_name(graisse)
    return f


def gloock(taille):
    return ImageFont.truetype(str(POL / "Gloock-Regular.ttf"), taille * K)


def tabouret(h):
    """Le tabouret du favicon (variante G), noir sur fond transparent, hauteur h."""
    S = 2048; u = S / 512
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda *v: [c * u for c in v]
    seat, bas, lw = (116, 36, 396, 110), 476, 44
    for xt, xb in ((172, 104), (340, 408)):
        d.polygon(R(xt - lw / 2, seat[3] - 10, xt + lw / 2, seat[3] - 10, xb + lw / 2, bas, xb - lw / 2, bas), fill=NOIR)
    x_at = lambda xt, xb, y: xt + (xb - xt) * (y - (seat[3] - 10)) / (bas - (seat[3] - 10))
    d.rectangle(R(x_at(172, 104, 344), 344 - 18, x_at(340, 408, 344), 344 + 18), fill=NOIR)
    d.rounded_rectangle(R(*seat), radius=28 * u, fill=NOIR)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def avatar(chemin, diam, bord):
    D = diam * K; B = bord * K
    if chemin and Path(chemin).exists():
        ph = Image.open(chemin).convert("RGB")
        c = int(min(ph.size) * 0.66); cx, cy = ph.width // 2, int(ph.height * 0.42); ph = ph.crop((cx - c // 2, cy - c // 2, cx + c // 2, cy + c // 2))
        ph = ph.resize((D - 2 * B, D - 2 * B), Image.LANCZOS)
    else:
        ph = Image.new("RGB", (D - 2 * B, D - 2 * B), (200, 200, 200))
    out = Image.new("RGBA", (D, D), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.ellipse((0, 0, D - 1, D - 1), fill=BLANC)
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).ellipse((0, 0, ph.width - 1, ph.height - 1), fill=255)
    out.paste(ph, (B, B), m)
    return out


def icone(nom, t):
    T = t * K; im = Image.new("RGBA", (T, T), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    w = max(2, round(T * 0.085)); c = NOIR
    if nom == "camion":
        d.rounded_rectangle((T*.04, T*.24, T*.62, T*.70), radius=T*.05, outline=c, width=w)
        d.line((T*.62, T*.38, T*.80, T*.38, T*.95, T*.54, T*.95, T*.70, T*.62, T*.70), fill=c, width=w, joint="curve")
        for x in (.24, .78):
            d.ellipse((T*(x-.11), T*.62, T*(x+.11), T*.84), fill=BLANC, outline=c, width=w)
    elif nom == "colis":
        d.polygon((T*.5, T*.08, T*.92, T*.28, T*.5, T*.48, T*.08, T*.28), outline=c, width=w)
        d.line((T*.08, T*.28, T*.08, T*.72, T*.5, T*.92, T*.92, T*.72, T*.92, T*.28), fill=c, width=w, joint="curve")
        d.line((T*.5, T*.48, T*.5, T*.92), fill=c, width=w)
    elif nom == "cadenas":
        d.arc((T*.26, T*.06, T*.74, T*.56), 180, 360, fill=c, width=w)
        d.line((T*.26, T*.31, T*.26, T*.46), fill=c, width=w); d.line((T*.74, T*.31, T*.74, T*.46), fill=c, width=w)
        d.rounded_rectangle((T*.14, T*.44, T*.86, T*.94), radius=T*.08, outline=c, width=w)
        d.ellipse((T*.44, T*.6, T*.56, T*.72), fill=c); d.line((T*.5, T*.66, T*.5, T*.82), fill=c, width=w)
    return im


def centre_texte(d, xy, txt, f, fill):
    b = d.textbbox((0, 0), txt, font=f)
    d.text((xy[0] - (b[2] - b[0]) / 2 - b[0], xy[1] - (b[3] - b[1]) / 2 - b[1]), txt, font=f, fill=fill)


def banniere(avatars, nb_txt, note_txt, promesses, sortie):
    im = Image.new("RGBA", (W, H), BLANC + (255,)); d = ImageDraw.Draw(im)
    # 1. logo : tabouret + logo en 3 étages du site
    ic = tabouret(96 * K)
    f1, f2, f3 = dm(15, b"Regular"), gloock(48), dm(16, b"Medium")
    l1, l2, l3 = "L E", "Tabouret", "D E   B A R"
    larg = max(d.textbbox((0, 0), t, font=f)[2] for t, f in ((l1, f1), (l2, f2), (l3, f3)))
    gap = 22 * K
    x0 = (W - (ic.width + gap + larg)) // 2; y0 = 22 * K
    im.alpha_composite(ic, (x0, y0)); xt = x0 + ic.width + gap + larg // 2
    centre_texte(d, (xt, y0 + 14 * K), l1, f1, NOIR)
    centre_texte(d, (xt, y0 + 50 * K), l2, f2, NOIR)
    centre_texte(d, (xt, y0 + 86 * K), l3, f3, NOIR)
    # 2. pastille d'avis
    ph = 72 * K; dia, chev = 62, 20
    ft, fn = dm(33, b"Bold"), dm(26, b"SemiBold")
    lt = d.textlength(nb_txt, font=ft); ln = d.textlength(note_txt, font=fn)
    etoile = 24 * K; esp = 18 * K
    total = lt + esp + etoile + 8 * K + ln
    larg_av = (3 * dia - 2 * chev) * K
    pw = int(6 * K + larg_av + 22 * K + total + 32 * K); px, py = (W - pw) // 2, 136 * K
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=ph // 2, fill=VERT)
    ax = px + 6 * K
    for i, a in enumerate(avatars):
        im.alpha_composite(avatar(a, dia, 3), (ax + i * (dia - chev) * K, py + (ph - dia * K) // 2))
    tx = ax + larg_av + 22 * K; cy = py + ph // 2
    d.text((tx, cy), nb_txt, font=ft, fill=BLANC, anchor="lm")
    bt = (0, 0, lt, 0)
    ex = tx + (bt[2] - bt[0]) + esp
    import math
    pts = [(ex + etoile/2 + (etoile/2 if k % 2 == 0 else etoile/4.6) * math.cos(math.radians(-90 + k*36)),
            cy - 2 * K + (etoile/2 if k % 2 == 0 else etoile/4.6) * math.sin(math.radians(-90 + k*36))) for k in range(10)]
    d.polygon(pts, fill=(255, 205, 64))
    d.text((ex + etoile + 8 * K, cy), note_txt, font=fn, fill=BLANC, anchor="lm")
    # 3. promesses
    fp = dm(22, b"Medium"); it = 28
    blocs = []
    for nom, txt in promesses:
        b = None; blocs.append((nom, txt, int(it * K + 10 * K + d.textlength(txt, font=fp)), b))
    sep = 46 * K
    tot = sum(b[2] for b in blocs) + sep * (len(blocs) - 1)
    x = (W - tot) // 2; cy = 250 * K
    for i, (nom, txt, lw_, b) in enumerate(blocs):
        im.alpha_composite(icone(nom, it), (x, cy - it * K // 2 - 1 * K))
        d.text((x + it * K + 10 * K, cy), txt, font=fp, fill=NOIR, anchor="lm")
        x += lw_
        if i < len(blocs) - 1:
            d.line((x + sep // 2, cy - 15 * K, x + sep // 2, cy + 15 * K), fill=(150, 150, 150), width=2 * K)
            x += sep
    out = im.convert("RGB").resize((W // K, H // K), Image.LANCZOS)
    out.save(sortie)
    im.convert("RGB").save(str(sortie).replace(".png", "@2x.png"))


if __name__ == "__main__":
    av = [ICI / "portraits" / f"portrait-{i}.jpg" for i in (1, 2, 3)]
    banniere(av, "2 870 AVIS CLIENTS", "4,7/5",
             [("camion", "Livraison offerte"), ("colis", "Expédié sous 2 jours"), ("cadenas", "Paiement sécurisé")],
             ICI / sys.argv[1] if len(sys.argv) > 1 else ICI / "banniere.png")
    print("ok")
