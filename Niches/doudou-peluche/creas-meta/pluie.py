#!/usr/bin/env python3
"""Carrousel TikTok « sous la pluie » : l'ours boucle abandonne qui regarde un enfant dormir (Raji, 30/10).

  python3 pluie.py --scenes     genere les 10 scenes (pilote ChatGPT img2img)
  python3 pluie.py --monter     assemble les 8 carrousels de 7 slides
  python3 pluie.py              les deux

Sept slides. Quatre ouvertures a tester (la peluche cachee sous quelque chose, meconnaissable) et
deux fins (l'enfant la prend, ou elle attend encore) : 4 x 2 = huit carrousels depuis le meme pool
d'images. Les slides 02 a 05 sont communs, generes une seule fois.

L'ours est TREMPE mais INTACT : aucune dechirure, aucune tache, aucune couture defaite. On vend du
neuf, montrer le produit abime serait une description fausse. La pluie fait la tristesse, pas l'usure.
L'ours est assis au catalogue : il ne marche jamais (ruling du 29/10).

Fichier separe de tiktok.py : une autre session y travaille, on se clobberait.
"""
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parent
sys.path.insert(0, str(NICHE / "build-theme"))
sys.path.insert(0, str(NICHE.parents[1] / "_Scripts"))

from tiktok import CADRE, COMMUN, CREME, ENCRE, HAUTEUR, LARGEUR, LOT, RATIO, TITRE, _cadrer, _chrome, _poser

# carte finale posee SUR la photo : voile en bas, le produit reste visible en entier
CARTE = COMMUN + """
.marque{{position:absolute;left:0;right:0;top:96px;margin:0;text-align:center;
  font:700 58px/1 F,Georgia,serif;letter-spacing:-.01em;text-shadow:0 2px 18px rgba(12,24,38,.55)}}
.voile{{position:absolute;left:0;right:0;bottom:0;height:720px;
  background:linear-gradient(to top,rgba(12,24,38,.90),rgba(12,24,38,.62) 42%,rgba(12,24,38,0))}}
.nom{{position:absolute;left:80px;right:80px;bottom:376px;margin:0;text-align:center;
  font:700 54px/1.18 F,Georgia,serif;text-shadow:0 2px 14px rgba(12,24,38,.6)}}
.port{{position:absolute;left:0;right:0;bottom:308px;margin:0;text-align:center;
  font:600 32px/1 N,sans-serif;letter-spacing:.14em;text-transform:uppercase;opacity:.86}}
.cta{{position:absolute;left:50%;bottom:150px;transform:translateX(-50%);
  padding:38px 104px;border-radius:999px;background:{creme};color:{encre};
  font:700 46px/1 N,sans-serif;letter-spacing:.06em}}
</style><div class="voile"></div>
<p class="marque">Calinuage.com</p><p class="nom">{nom}</p>
<p class="port">Livraison offerte</p><div class="cta">Je l'adopte</div>"""

POLICES = NICHE / "build-theme" / "theme" / "assets"
PRODUIT = "ours-boucle"
NOM = "Peluche ours beige tout bouclé · 29\u00a0cm"   # insecable : sinon « 29 » et « cm » se separent
PAGE = "/products/peluche-ours-beige-tout-boucle"
DOSSIER = "pluie-tiktok"

TREMPE = (" The teddy bear is soaked by the rain, its curly beige plush darkened and flattened with water, "
          "but the toy itself is perfectly intact: no tear, no missing eye, no loose seam, no dirt, no mud, "
          "no stain, no damage of any kind. It is always SITTING, never standing, never walking.")
NUIT = (" Night in a quiet residential street, heavy rain falling, wet pavement mirroring the warm orange "
        "light of a street lamp, deep blue and amber palette, cinematic, photorealistic.")
DECOR = ("a rainy night street and a warm lit bedroom window above it, deep blue outside and warm amber "
         "inside, in the same soft photographic style as image 1")

# cle de scene -> (legende, ambiance de rendu, scene, reference vivante)
SCENES = {
    "01a": ("Personne ne l'a cherché.", "cal-paysage-hiver.png",
            "A soaked cardboard box, collapsed and dark with water, left against a wall on a wet pavement. "
            "One round beige curly plush ear and one small round paw stick out from under the flap; the rest "
            "of the toy stays hidden, so the viewer can tell a stuffed toy is under there but cannot tell "
            "which one. No other object." + NUIT, None),
    "01b": ("Personne ne l'a cherché.", "cal-paysage-hiver.png",
            "A transparent plastic bag, fogged and streaked with rain, left on a wet pavement. A soft rounded "
            "beige shape is visible through the plastic, blurred and completely unidentifiable. No other "
            "object." + NUIT, None),
    "01c": ("Personne ne l'a cherché.", "cal-paysage-hiver.png",
            "A gutter full of soaked dead leaves along a wet pavement. A rounded beige plush shape is half "
            "buried under the leaves, only a curve of wet fur showing, the toy unidentifiable. No other "
            "object." + NUIT, None),
    "01d": ("Personne ne l'a cherché.", "cal-paysage-hiver.png",
            "Seen from inside, through a window pane running with rain: a small dark rounded silhouette "
            "sitting alone on the pavement outside, completely unidentifiable through the water and the "
            "blur. Warm reflections on the glass." + NUIT, None),
    "02":  ("Lui, il n'a jamais eu de chambre.", "cal-paysage-hiver.png",
            "The teddy bear of image 2 sitting alone in the middle of a wet pavement, facing the camera, "
            "seen at its own eye level, rain falling on it, a puddle around it reflecting the street "
            "lamp." + TREMPE + NUIT, None),
    "03":  ("Il connaît le bruit des portes qui se ferment.", "cal-paysage-hiver.png",
            "Wide shot of an empty residential street at night in the rain, closed doors and dark facades, "
            "long reflections of the street lamps on the soaked asphalt. The teddy bear is very small in the "
            "frame, sitting alone at the kerb on the right." + TREMPE + NUIT, None),
    "04":  ("Et puis il y a cette fenêtre.", "cal-paysage-hiver.png",
            "Low angle from the wet street looking up: one single lit window on the first floor of a house, "
            "warm amber light behind the curtain, rain falling through the beam of the street lamp. The teddy "
            "bear sits small and slightly out of focus in the bottom of the frame, seen from behind, looking "
            "up at the window." + TREMPE + NUIT, None),
    "05":  ("Quelqu'un, là-haut, dort bien.", "cal-emotion-calin.png",
            "Seen from outside, through the lit window streaked with rain: a boy about five years old asleep "
            "in his bed under a pale blue knitted blanket, a soft plush toy held in his arms but seen only "
            "from behind, blurred and unidentifiable. A warm bedside lamp, the rain running on the glass in "
            "the foreground. The teddy bear is not in this image." + CADRE,
            "vivants/garcon-calin-pexels-27176097.jpg"),
    "06a": ("Cette nuit, ils sont deux à ne plus avoir froid.", "cal-emotion-calin.png",
            "Night in the child's bedroom: a boy about five years old asleep in his bed under the pale blue "
            "knitted blanket, both arms wrapped around the teddy bear of image 2 held against his chest. The "
            "bear is now completely DRY and clean, its beige curly plush soft and full again. A warm night "
            "light, the dark rainy window behind." + CADRE,
            "vivants/garcon-calin-pexels-27176097.jpg"),
    "06b": ("Il attend encore.", "cal-paysage-hiver.png",
            "The teddy bear of image 2 sitting alone on the wet pavement, seen from behind at its own eye "
            "level, looking up at the window above which is now completely dark. Only the street lamp lights "
            "the rain." + TREMPE + NUIT, None),
    "07":  ("", "cal-chambre.jpg",
            "Morning in a bright child's bedroom: the teddy bear of image 2 sitting in the middle of a made "
            "bed, completely DRY and clean, its beige curly plush soft and full, a pale blue knitted blanket "
            "folded beside it, soft daylight from the window, cream and sky blue palette, warm and calm. The "
            "bear fills the central third of the frame and is sharp and fully visible. Keep the lower third "
            "of the image calm and uncluttered: a plain bedspread only, for a caption added later." + CADRE,
            None),
}
# noms parlants : c'est Raji qui publie, il doit savoir quel carrousel il poste
OUVERTURES = {"01a": "carton", "01b": "sac", "01c": "feuilles", "01d": "vitre"}
FINS = {"06a": "adopte", "06b": "attend"}


def _poser_carte(c, sortie):
    """Comme _poser, mais le point de transparence est teste EN HAUT : le voile de la carte est
    en bas, et le controle de tiktok._poser vise y=1400, donc en plein dedans."""
    from PIL import Image
    html = ICI / "_pluie-carte.html"
    html.write_text(CARTE.format(fraunces=(POLICES / "fraunces-latin.woff2").as_uri(),
                                 nunito=(POLICES / "nunito-latin.woff2").as_uri(),
                                 nom=NOM, creme=CREME, encre=ENCRE))
    c.goto(html.as_uri(), wait=2)
    c.shot(str(sortie))
    html.unlink()
    image = Image.open(sortie)
    assert image.size == (LARGEUR, HAUTEUR), f"{sortie} : {image.size}"
    assert image.mode == "RGBA" and image.getpixel((5, 600))[3] == 0, \
        f"{sortie} : calque opaque au-dessus du voile, il masquerait le produit"


def _conf(cle):
    """Conf produit temporaire pour le pilote ChatGPT : 9:16 et hors chambre par defaut."""
    import carrousel_peluches as cp
    conf = dict(cp.PRODUITS[PRODUIT])
    conf["dossier"] = DOSSIER
    conf["ratio"], conf["decor"] = RATIO, DECOR
    legende, amb, scene, vivant = SCENES[cle]
    conf["slides"] = [(cle, f"{cle}.png", amb, None, scene) + ((vivant,) if vivant else ())]
    return conf


def scenes():
    """Genere les onze scenes du pool. Reprend ou ca s'est arrete : cp.generer saute l'existant."""
    import carrousel_peluches as cp
    for cle in SCENES:
        cp.PRODUITS[f"pluie-{cle}"] = _conf(cle)
        cp.generer(f"pluie-{cle}")


def monter():
    """Huit carrousels : quatre ouvertures x deux fins, meme pool, slides 02 a 05 partages."""
    from PIL import Image
    gen = NICHE / "assets" / DOSSIER
    calq, sorties = LOT / "calques", LOT / "sorties"
    calq.mkdir(parents=True, exist_ok=True)
    manquantes = [c for c in SCENES if not (gen / f"{c}.png").exists()]
    if manquantes:
        print("scenes absentes, rien n'est monte :", ", ".join(sorted(manquantes)))
        return
    c = _chrome()
    try:
        titres = {}
        for cle, (legende, _a, _s, _v) in SCENES.items():
            if not legende:                    # la slide 07 porte la carte, pas un titre
                continue
            titres[cle] = calq / f"pluie-{cle}.png"
            _poser(c, TITRE, {"titre": legende}, titres[cle])
        carte = calq / "pluie-cta.png"
        _poser_carte(c, carte)
    finally:
        c.close()
    fin_de_carrousel = _cadrer(Image.open(gen / "07.png").convert("RGBA"))
    fin_de_carrousel = Image.alpha_composite(fin_de_carrousel, Image.open(carte).convert("RGBA"))

    for ouverture in OUVERTURES:
        for fin in FINS:
            nom = f"pluie-{OUVERTURES[ouverture]}-{FINS[fin]}"
            dossier = sorties / nom
            dossier.mkdir(parents=True, exist_ok=True)
            suite = [ouverture, "02", "03", "04", "05", fin]
            for numero, cle in enumerate(suite, start=1):
                fond = _cadrer(Image.open(gen / f"{cle}.png").convert("RGBA"))
                fond = Image.alpha_composite(fond, Image.open(titres[cle]).convert("RGBA"))
                # JPEG : huit carrousels de sept slides en PNG pesaient 140 Mo dans le depot
                fond.convert("RGB").save(dossier / f"{numero:02d}.jpg", quality=92, optimize=True)
            fin_de_carrousel.convert("RGB").save(dossier / "07.jpg", quality=92, optimize=True)
            slides = sorted(dossier.glob("*.jpg"))
            assert len(slides) == 7, f"{nom} : {len(slides)} slides au lieu de 7"
            for s in slides:
                assert Image.open(s).size == (LARGEUR, HAUTEUR), f"{s} : {Image.open(s).size}"
            print("carrousel :", nom, "7 slides ->", PAGE)


if __name__ == "__main__":
    etapes = {"--scenes": scenes, "--monter": monter}
    for etape in [etapes[a] for a in sys.argv[1:] if a in etapes] or list(etapes.values()):
        etape()
