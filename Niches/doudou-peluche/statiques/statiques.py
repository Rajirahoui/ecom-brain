#!/usr/bin/env python3
"""Trois statiques Meta Calinuage, une par angle (Raji, 24/10). Aucune pub n'est creee ici.

  python3 statiques.py --bases    fonds sans texte, img2img ChatGPT (pilote de carrousel_peluches)
  python3 statiques.py --rendre   titre pose par code (Fraunces du site), 1080 x 1350

Le texte ne passe jamais par le modele : seule la photo est generee, avec un vrai produit du catalogue.
"""
import shutil
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parent
sys.path.insert(0, str(NICHE / "build-theme"))
sys.path.insert(0, str(NICHE.parents[1] / "_Scripts"))

CALME = (" Leave the upper fifth of the image calm and empty (plain wall or window) for a title added later, and keep "
         "the subject inside the central 80% of the width.")

# cle -> (titre, base produit dans carrousel_peluches, ambiance, scene, photo d'enfant ou None)
STATIQUES = {
    "meta-cadeau": ("Ses yeux. Ce moment.", "ours-boucle", "cal-age-1-3.jpg",
                    "A little boy about five years old sits on the fluffy cream rug: he has just unwrapped a gift, torn plain "
                    "kraft paper and an open cream gift box beside him. He hugs the beige curly teddy bear against his cheek "
                    "with both arms, eyes closed, a radiant smile, in simple light blue pyjamas. The bear is clearly visible, "
                    "its face turned towards the camera. Natural soft daylight, candid family photo feeling. No other toy." + CALME,
                    "vivants/garcon-calin-pexels-27176097.jpg"),
    "meta-double": ("Jamais\nsans lui.", "doudou-plat-lapin", "cal-age-0-12.jpg",
                    "Exactly two strictly identical comforters of image 2, same print, lying side by side on the fluffy cream "
                    "rug, seen from slightly above: one next to a small light blue canvas backpack ready for daycare, the other "
                    "next to a folded pale blue knitted blanket. Daylight. No toy other than the two comforters." + CALME, None),
    "meta-soir": ("Bonne nuit,\nloulou.", "westie-42", "cal-hero.jpg",
                  "Evening in the same bedroom: the plush lying on the pillow of a child's bed, a pale blue blanket, warm soft "
                  "light from a small cloud-shaped night light, the window deep blue outside, cosy and calm. No other toy." + CALME,
                  None),
}


def bases():
    import carrousel_peluches as cp
    for cle, (_, produit, amb, scene, enfant) in STATIQUES.items():
        conf = dict(cp.PRODUITS[produit])
        conf["dossier"] = "statiques-meta"
        conf["slides"] = [("01", f"{cle}.png", amb, None, scene) + ((enfant,) if enfant else ())]
        if produit == "doudou-plat-lapin":
            conf["image3"] = "Image 3 = the same comforter in other prints, for reference only: never show another print."
        cp.PRODUITS[cle] = conf
        cp.generer(cle)
        shutil.copy(cp.dossier_de(cle) / f"{cle}.png", ICI / f"base-{cle}.png")


PAGE = """<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:F;src:url('{police}') format('woff2');font-weight:400 700}}
html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}
body{{background:url('{fond}') center/cover no-repeat}}
h1{{position:absolute;left:84px;top:84px;margin:0;font:600 124px/1.02 F,Georgia,serif;color:{couleur};
  font-variation-settings:'SOFT' 100;letter-spacing:-.015em;white-space:pre-line;{style}}}
</style><h1>{titre}</h1>"""
STYLE = {"meta-cadeau": "left:0;right:0;top:56px;text-align:center;font-size:88px;white-space:nowrap"}  # une ligne, au-dessus de la tete du garcon


def rendre():
    from cdp_headless import Chrome
    from PIL import Image
    police = NICHE / "build-theme" / "theme" / "assets" / "fraunces-latin.woff2"
    c = Chrome(port=9351, profile=tempfile.mkdtemp())
    try:
        c.emulate(1080, 1350, dpr=1, mobile=False)
        for cle, (titre, *_r) in STATIQUES.items():
            fond = ICI / f"base-{cle}.png"
            couleur = "#FBF8F2" if cle == "meta-soir" else "#3D6A8E"
            html = ICI / f"{cle}.html"
            html.write_text(PAGE.format(police=police.as_uri(), fond=fond.as_uri(), couleur=couleur, titre=titre,
                                         style=STYLE.get(cle, "")))
            c.goto(html.as_uri(), wait=2)
            sortie = ICI / f"{cle}.png"
            c.shot(str(sortie))
            html.unlink()
            assert Image.open(sortie).size == (1080, 1350), sortie
            print("rendu :", sortie.name)
    finally:
        c.close()


if __name__ == "__main__":
    {"--bases": bases, "--rendre": rendre}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
