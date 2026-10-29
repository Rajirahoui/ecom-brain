#!/usr/bin/env python3
"""Statiques Meta Calinuage : trois angles du 24/10 + six repliques concurrents du 29/10.

  python3 statiques.py --bases    fonds sans texte, img2img ChatGPT (pilote de carrousel_peluches)
  python3 statiques.py --rendre   titre pose par code (Fraunces du site), 1080 x 1350

Le texte ne passe jamais par le modele : seule la photo est generee, avec un vrai produit du catalogue.
Scene None = pas de generation (base reutilisee ou collage par code). Titre vide = la base est la statique.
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
    # repliques concurrents du 29/10 (modeles dans refs/ads-concurrents/)
    "meta-callouts": ("Pour toute\nune vie.", "ours-boucle", "cal-age-3-6.jpg",
                      "The beige curly teddy bear sitting alone in sharp focus on the fluffy cream rug, facing the camera, soft "
                      "daylight, plenty of calm empty space around it on all sides for text badges added later." + CALME, None),
    "meta-heros": ("Aussi doux\nqu'un câlin.", "singe-rouge", "cal-age-3-6.jpg",
                   "The red monkey plush standing alone in the middle of a plain uniform sky blue studio background, a small "
                   "wooden toy plane flying beside it, one soft studio drop shadow under the plush, playful and minimal, "
                   "nothing else in frame." + CALME, None),
    "meta-jumeau": ("", "doudou-plat-lapin", None, None, None),       # base-meta-double + post-it, zero generation
    "meta-collection": ("Un câlin\npour chacun.", None, None, None, None),  # collage par code, --collection
    "meta-coffret": ("Prêt à offrir.", "couverture-doudou", "cal-hero.jpg",
                     "A kraft gift box tied with natural twine, a small BLANK paper tag attached (no writing at all), resting "
                     "on the folded pale blue knitted blanket of image 2, dried flowers beside, warm golden light, "
                     "gift-ready mood." + CALME, None),
    "meta-banc": ("", "doudou-plat-lapin", "cal-age-0-12.jpg",
                  "Casual smartphone photo, realistic iPhone grain and depth: the comforter of image 2 left alone on a wooden "
                  "public bench in a park, late afternoon light, slightly imperfect framing, no people, no text anywhere.",
                  None),
}
FONDS = {"meta-jumeau": "base-meta-double.png"}  # cle -> base reutilisee


def bases():
    import carrousel_peluches as cp
    for cle, (_, produit, amb, scene, enfant) in STATIQUES.items():
        if scene is None or (ICI / f"base-{cle}.png").exists():
            continue
        conf = dict(cp.PRODUITS[produit])
        conf["dossier"] = "statiques-meta"
        conf["slides"] = [("01", f"{cle}.png", amb, None, scene) + ((enfant,) if enfant else ())]
        if produit == "doudou-plat-lapin":
            conf["image3"] = "Image 3 = the same comforter in other prints, for reference only: never show another print."
        cp.PRODUITS[cle] = conf
        cp.generer(cle)
        shutil.copy(cp.dossier_de(cle) / f"{cle}.png", ICI / f"base-{cle}.png")


def collection():
    """base-meta-collection.png : mosaique des couvertures maison (ambiance uniforme), jamais genere ici."""
    from PIL import Image, ImageOps
    produits = ["ours-boucle", "singe-rouge", "doudou-plat-lapin", "phoque-40", "requin", "oie-50"]
    fond = Image.new("RGB", (1080, 1350), "#FFFFFF")
    marge, haut, gouttiere, cw, ch = 20, 320, 20, 510, 323
    for n, p in enumerate(produits):
        src = NICHE / "assets" / p / "01-couverture.png"
        assert src.exists(), src
        img = ImageOps.fit(Image.open(src).convert("RGB"), (cw, ch))
        fond.paste(img, (marge + (n % 2) * (cw + gouttiere), haut + (n // 2) * (ch + gouttiere)))
    fond.save(ICI / "base-meta-collection.png")
    print("collage :", "base-meta-collection.png")


PAGE = """<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:F;src:url('{police}') format('woff2');font-weight:400 700}}
html,body{{margin:0;width:1080px;height:1350px;overflow:hidden;font-family:F,Georgia,serif}}
body{{background:url('{fond}') center/cover no-repeat}}
h1{{position:absolute;left:84px;top:84px;margin:0;font:600 124px/1.02 F,Georgia,serif;color:{couleur};
  font-variation-settings:'SOFT' 100;letter-spacing:-.015em;white-space:pre-line;{style}}}
</style>{h1}{blocs}"""
STYLE = {"meta-cadeau": "left:0;right:0;top:56px;text-align:center;font-size:88px;white-space:nowrap",  # une ligne, au-dessus de la tete du garcon
         "meta-collection": "left:0;right:0;text-align:center"}
COULEURS = {"meta-soir": "#FBF8F2", "meta-heros": "#FBF8F2", "meta-coffret": "#FBF8F2"}
PASTILLE = ("display:inline-block;background:rgba(255,255,255,.93);color:#3D6A8E;border-radius:999px;"
            "font:600 40px/1 F,Georgia,serif;padding:26px 40px;margin:0 10px")
BLOCS = {
    "meta-jumeau": ('<div style="position:absolute;left:84px;top:84px;transform:rotate(-4deg);background:#FDF3B4;'
                    'box-shadow:0 14px 30px rgba(0,0,0,.25);padding:48px 56px;font:600 96px/1.05 F,Georgia,serif;'
                    'color:#2E2A20;white-space:pre-line">Le jumeau\nà −5 €</div>'),
    "meta-callouts": ('<div style="position:absolute;left:0;right:0;bottom:96px;text-align:center">'
                      f'<span style="{PASTILLE}">Poil bouclé très doux</span>'
                      f'<span style="{PASTILLE}">29 cm de câlins</span>'
                      f'<span style="{PASTILLE}">Livraison offerte</span></div>'),
    "meta-coffret": ('<div style="position:absolute;left:84px;top:236px;font:600 46px/1 F,Georgia,serif;'
                     'color:#FBF8F2">Livraison offerte</div>'),
}


def rendre():
    from cdp_headless import Chrome
    from PIL import Image
    police = NICHE / "build-theme" / "theme" / "assets" / "fraunces-latin.woff2"
    c = Chrome(port=9351, profile=tempfile.mkdtemp())
    try:
        c.emulate(1080, 1350, dpr=1, mobile=False)
        for cle, (titre, *_r) in STATIQUES.items():
            fond = ICI / FONDS.get(cle, f"base-{cle}.png")
            if not fond.exists():
                print("base absente, saute :", cle)
                continue
            couleur = COULEURS.get(cle, "#3D6A8E")
            h1 = f"<h1>{titre}</h1>" if titre else ""
            html = ICI / f"{cle}.html"
            html.write_text(PAGE.format(police=police.as_uri(), fond=fond.as_uri(), couleur=couleur, titre=titre,
                                         style=STYLE.get(cle, ""), h1=h1, blocs=BLOCS.get(cle, "")))
            c.goto(html.as_uri(), wait=2)
            sortie = ICI / f"{cle}.png"
            c.shot(str(sortie))
            html.unlink()
            assert Image.open(sortie).size == (1080, 1350), sortie
            print("rendu :", sortie.name)
    finally:
        c.close()


if __name__ == "__main__":
    {"--bases": bases, "--rendre": rendre, "--collection": collection}.get(
        sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
