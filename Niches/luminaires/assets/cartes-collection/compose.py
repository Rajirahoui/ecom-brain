"""Packshots fond blanc pur pour les cartes de collection (1254 x 1254)."""
from PIL import Image, ImageFilter
import numpy as np
N = 1254

def sur_blanc(sujet, largeur_max, hauteur_max, ombre=True, decal_y=0):
    """Pose un sujet RGBA détouré, centré, sur blanc pur, avec ombre douce optionnelle."""
    bbox = sujet.split()[3].getbbox(); sujet = sujet.crop(bbox)
    k = min(largeur_max / sujet.width, hauteur_max / sujet.height)
    sujet = sujet.resize((round(sujet.width * k), round(sujet.height * k)), Image.LANCZOS)
    fond = Image.new("RGBA", (N, N), (255, 255, 255, 255))
    x = (N - sujet.width) // 2; y = (N - sujet.height) // 2 + decal_y
    if ombre:
        a = np.asarray(sujet.split()[3]).astype(float) * 0.13
        o = Image.new("RGBA", (N, N), (0, 0, 0, 0))
        calque = Image.new("RGBA", sujet.size, (40, 32, 24, 0)); calque.putalpha(Image.fromarray(a.astype("uint8")))
        o.alpha_composite(calque, (x, y + 18)); o = o.filter(ImageFilter.GaussianBlur(22))
        fond.alpha_composite(o)
    fond.alpha_composite(sujet, (x, y))
    return fond.convert("RGB")

# Pivot 350 : détourage Vision de la vue rapprochée (galerie n° 7)
sur_blanc(Image.open("pivot-7-cut.png").convert("RGBA"), 820, 760).save("carte-pivot-350.png")

# Nébuleuse 32 : détourage Vision de l'ancienne couverture beige (galerie n° 0), cordon compris
neb = Image.open("nebuleuse-0-cut.png").convert("RGBA")
bb = neb.split()[3].getbbox()
fond = Image.new("RGBA", (N, N), (255, 255, 255, 255))
neb_c = neb.crop(bb)
k = 1.0  # même échelle que l'original : le cordon part du bord haut
fond.alpha_composite(neb_c, (bb[0], bb[1]))
fond.convert("RGB").save("carte-nebuleuse-32.png")

# Trait : barre de 60 cm du visuel « Tailles disponibles » (galerie n° 8),
# cote et taquets effacés, fond beige ramené au blanc par balance des niveaux.
im = Image.open("trait-8.png").convert("RGB")
a = np.asarray(im).astype(float)
for x0, x1 in ((214, 224), (1029, 1039)):           # taquets de cote verticaux
    a[440:497, x0:x1] = a[440:497, x0 - 12:x0 - 2].mean(axis=1, keepdims=True)
c = a[469:660, 190:1065]
bg = np.median(np.concatenate([c[:, :8].reshape(-1, 3), c[:, -8:].reshape(-1, 3), c[-8:].reshape(-1, 3)]), axis=0)
c = np.clip(c / bg, 0, 1)
c = np.where(c > 0.965, 1.0, c / 0.965)              # le fond résiduel part au blanc franc
barre = Image.fromarray((c * 255).astype("uint8"))
canvas = Image.new("RGB", (N, N), (255, 255, 255))
k = 1000 / barre.width
barre = barre.resize((round(barre.width * k), round(barre.height * k)), Image.LANCZOS)
canvas.paste(barre, ((N - barre.width) // 2, (N - barre.height) // 2))
canvas.save("carte-trait.png")
print("ok")
