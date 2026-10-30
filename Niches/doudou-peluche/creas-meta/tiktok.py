#!/usr/bin/env python3
"""Lot TikTok Calinuage : vidéos qui marchent en décor, carrousels univers, photos seules (Raji, 29/10).

  python3 tiktok.py --calques     PNG transparents de legende et de carte de fin, 1080 x 1920
  python3 tiktok.py --monter      composite les rushes -> tiktok/sorties/tk-<cle>-<habillage>.mp4
  python3 tiktok.py --carrousels  pose les titres et assemble les 5 slides par peluche
  python3 tiktok.py --controle    verifie dimensions, durees et presence des fichiers
  python3 tiktok.py               tout dans l'ordre

Deux habillages par base, halloween et automne : meme image, deux sorties, zero generation en double.
La version halloween se publie les 30 et 31/10, la version automne vit jusqu'a decembre.
Le texte ne passe jamais par un modele : il est pose ici, aux polices du site.
Sorties muettes : le son tendance se choisit dans l'app TikTok.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parent
sys.path.insert(0, str(NICHE.parents[1] / "_Scripts"))

THEME = NICHE / "build-theme" / "theme" / "assets"
LOT = ICI / "tiktok"
CREME, ENCRE = "#FBF8F2", "#2F4356"
LARGEUR, HAUTEUR = 1080, 1920
BASCULE = 4.4          # secondes : la legende cede la place a la carte de fin

# cle -> (produit dans assets/, nom affiche, titre halloween, titre automne, marche, carrousel)
# marche=False : peluche assise au catalogue, aucune video, elle ne peut pas marcher sans
# trahir le produit (ruling du 29/10). carrousel=False : video seule, hors test de format.
LOTS = {
    "panda-citrouille": ("kawaii-16-panda-roux", "Peluche panda roux kawaii · 16 cm",
                         "Il a trouvé sa citrouille.", "Il a trouvé son automne.", True, True),
    "renard-automne":   ("kawaii-16-renard", "Peluche renard kawaii · 16 cm",
                         "Le roux de la saison.", "Le roux de la saison.", True, True),
    "pingouin-neige":   ("kawaii-16-pingouin", "Peluche pingouin kawaii · 16 cm",
                         "Premier hiver, premier câlin.", "Premier hiver, premier câlin.", True, False),
    "ours-citrouille":  ("ours-boucle", "Peluche ours beige tout bouclé · 29 cm",
                         "Le seul monstre de la maison.", "Les soirées se font douces.", False, True),
}
HABILLAGES = ("halloween", "automne")


def _habillages(cle):
    """Un seul fichier quand les deux titres sont identiques : pas de doublon a publier."""
    _, _, t_hal, t_aut, _m, _c = LOTS[cle]
    return HABILLAGES if t_hal != t_aut else ("automne",)

COMMUN = """<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:F;src:url('{fraunces}') format('woff2');font-weight:400 700}}
@font-face{{font-family:N;src:url('{nunito}') format('woff2');font-weight:400 700}}
html,body{{margin:0;width:%dpx;height:%dpx;overflow:hidden;background:transparent}}
body{{color:%s;font-family:N,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
""" % (LARGEUR, HAUTEUR, CREME)

# le titre va EN HAUT : c'est le cinquieme laisse calme a la generation
TITRE = COMMUN + """
.voile{{position:absolute;left:0;right:0;top:0;height:460px;
  background:linear-gradient(to bottom,rgba(12,24,38,.60),rgba(12,24,38,0))}}
p{{position:absolute;left:72px;right:72px;top:150px;margin:0;text-align:center;
  font:700 72px/1.16 F,Georgia,serif;text-shadow:0 2px 20px rgba(12,24,38,.55)}}
</style><div class="voile"></div><p>{titre}</p>"""

FIN = COMMUN + """
.haut{{position:absolute;left:0;right:0;top:0;height:560px;
  background:linear-gradient(to bottom,rgba(12,24,38,.70),rgba(12,24,38,0))}}
.bas{{position:absolute;left:0;right:0;bottom:0;height:520px;
  background:linear-gradient(to top,rgba(12,24,38,.66),rgba(12,24,38,0))}}
.marque{{position:absolute;left:0;right:0;top:140px;margin:0;text-align:center;
  font:700 96px/1 F,Georgia,serif;letter-spacing:-.01em;text-shadow:0 2px 20px rgba(12,24,38,.6)}}
.sur{{position:absolute;left:72px;right:72px;top:280px;margin:0;text-align:center;
  font:600 30px/1.3 N,sans-serif;letter-spacing:.16em;text-transform:uppercase;
  text-shadow:0 2px 14px rgba(12,24,38,.6)}}
.cta{{position:absolute;left:50%;bottom:220px;transform:translateX(-50%);
  padding:34px 92px;border-radius:999px;background:{creme};color:{encre};
  font:700 42px/1 N,sans-serif;letter-spacing:.06em}}
</style><div class="haut"></div><div class="bas"></div>
<p class="marque">Calinuage</p><p class="sur">{sur}</p><div class="cta">Je l'adopte</div>"""


def _chrome():
    from cdp_headless import Chrome
    c = Chrome(port=9373, profile=tempfile.mkdtemp())
    c.emulate(LARGEUR, HAUTEUR, dpr=1, mobile=False)
    # sans cet appel la capture sort sur fond blanc et le calque masque l'image
    c.cmd("Emulation.setDefaultBackgroundColorOverride", color={"r": 0, "g": 0, "b": 0, "a": 0})
    return c


def _polices():
    return dict(fraunces=(THEME / "fraunces-latin.woff2").as_uri(),
                nunito=(THEME / "nunito-latin.woff2").as_uri())


def _poser(c, gabarit, champs, sortie):
    from PIL import Image
    html = ICI / f"_tk-{sortie.stem}.html"
    html.write_text(gabarit.format(**_polices(), **champs))
    c.goto(html.as_uri(), wait=2)
    c.shot(str(sortie))
    html.unlink()
    image = Image.open(sortie)
    assert image.size == (LARGEUR, HAUTEUR), f"{sortie} : {image.size}"
    assert image.mode == "RGBA" and image.getpixel((5, 1400))[3] == 0, \
        f"{sortie} : calque opaque, il masquerait l'image"


def calques():
    """Un calque de titre par habillage, une carte de fin par peluche."""
    calq = LOT / "calques"
    calq.mkdir(parents=True, exist_ok=True)
    c = _chrome()
    try:
        for cle, (_, nom, t_hal, t_aut, _m, _c) in LOTS.items():
            titres = dict(zip(HABILLAGES, (t_hal, t_aut)))
            for habillage in _habillages(cle):
                _poser(c, TITRE, {"titre": titres[habillage]}, calq / f"{cle}-titre-{habillage}.png")
            _poser(c, FIN, {"sur": nom, "creme": CREME, "encre": ENCRE}, calq / f"{cle}-fin.png")
            print("calques :", cle)
    finally:
        c.close()


def _duree(chemin):
    sortie = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "default=nw=1:nk=1", str(chemin)],
                            capture_output=True, text=True).stdout.strip()
    return float(sortie or 0)


def monter():
    """Deux sorties par rush : halloween et automne. Muettes."""
    rushes, sorties, calq = LOT / "rushes", LOT / "sorties", LOT / "calques"
    sorties.mkdir(parents=True, exist_ok=True)
    manquants, montes = [], 0
    for cle, (_, _, _, _, marche, _c) in LOTS.items():
        if not marche:
            continue
        rush = rushes / f"tk-{cle}.mp4"
        if not rush.exists():                 # lot partiel : on monte ce qui existe
            manquants.append(rush.name)
            continue
        for habillage in _habillages(cle):
            finale = sorties / f"tk-{cle}-{habillage}.mp4"
            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-i", str(rush),
                 "-i", str(calq / f"{cle}-titre-{habillage}.png"), "-i", str(calq / f"{cle}-fin.png"),
                 "-filter_complex",
                 f"[0:v]scale={LARGEUR}:{HAUTEUR}:force_original_aspect_ratio=increase,"
                 f"crop={LARGEUR}:{HAUTEUR}[b];"
                 f"[b][1:v]overlay=0:0:enable='lt(t,{BASCULE})'[a];"
                 f"[a][2:v]overlay=0:0:enable='gte(t,{BASCULE})'[v]",
                 "-map", "[v]", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                 "-movflags", "+faststart", str(finale)], check=True)
            montes += 1
            print("monte :", finale.name)
    if manquants:
        print("rushes manquants :", ", ".join(manquants))
    assert montes or not manquants, "aucun rush disponible, rien n'a ete monte"


def _cadrer(image):
    """Recadre au centre en 1080 x 1920 : le 9:16 genere est a 1536 x 2752, pas pile au ratio."""
    from PIL import Image
    echelle = max(LARGEUR / image.width, HAUTEUR / image.height)
    image = image.resize((round(image.width * echelle), round(image.height * echelle)), Image.LANCZOS)
    gauche, haut = (image.width - LARGEUR) // 2, (image.height - HAUTEUR) // 2
    return image.crop((gauche, haut, gauche + LARGEUR, haut + HAUTEUR))


def carrousels():
    """Cinq slides par peluche : 01 la base titree, 02-04 les scenes, 05 le packshot catalogue."""
    from PIL import Image
    bases, sorties, calq = LOT / "bases", LOT / "sorties", LOT / "calques"
    for cle, (produit, nom, _, _, _m, carrousel) in LOTS.items():
        if not carrousel:
            continue
        for habillage in _habillages(cle):
            dossier = sorties / f"carrousel-{cle}-{habillage}"
            dossier.mkdir(parents=True, exist_ok=True)
            titre = Image.open(calq / f"{cle}-titre-{habillage}.png").convert("RGBA")
            scenes = sorted(bases.glob(f"tk-{cle}-*.png"))
            for numero, source in enumerate(scenes, start=1):
                fond = _cadrer(Image.open(source).convert("RGBA"))
                if numero == 1:                       # seul le slide 01 porte le titre
                    fond = Image.alpha_composite(fond, titre)
                fond.convert("RGB").save(dossier / f"{numero:02d}.png")
            # la photo seule du test EST le slide 01 titre, et elle se publie meme seule
            if (dossier / "01.png").exists():
                (sorties / f"photo-{cle}-{habillage}.png").write_bytes((dossier / "01.png").read_bytes())
            if len(scenes) < 4:               # lot partiel : pas de carrousel bancal
                for reste in dossier.glob("*.png"):
                    reste.unlink()
                dossier.rmdir()
                print("carrousel incomplet, ecarte :", dossier.name, len(scenes), "scenes sur 4")
                continue
            # le slide 05 est le packshot du catalogue, jamais genere
            packshot = NICHE / "assets" / produit / "01-couverture.png"
            assert packshot.exists(), f"packshot absent : {packshot}"
            cadre = Image.new("RGB", (LARGEUR, HAUTEUR), CREME)
            p = Image.open(packshot).convert("RGB")
            echelle = min(LARGEUR / p.width, (HAUTEUR - 520) / p.height)
            p = p.resize((int(p.width * echelle), int(p.height * echelle)), Image.LANCZOS)
            cadre.paste(p, ((LARGEUR - p.width) // 2, (HAUTEUR - 520 - p.height) // 2 + 120))
            cadre.save(dossier / "05.png")
            print("carrousel :", dossier.name, len(list(dossier.glob("*.png"))), "slides")


def controle():
    """Auto-controle du lot : tout ce qui sort doit etre en 1080 x 1920 et durer entre 5 et 8 s."""
    from PIL import Image
    sorties = LOT / "sorties"
    vus = 0
    for mp4 in sorted(sorties.glob("*.mp4")):
        flux = json.loads(subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
             "stream=width,height", "-of", "json", str(mp4)],
            capture_output=True, text=True).stdout)["streams"][0]
        assert (flux["width"], flux["height"]) == (LARGEUR, HAUTEUR), f"{mp4.name} : {flux}"
        duree = _duree(mp4)
        assert 5 <= duree <= 8, f"{mp4.name} : {duree:.1f} s hors 5-8 s"
        vus += 1
    for png in sorted(sorties.glob("**/*.png")):
        assert Image.open(png).size == (LARGEUR, HAUTEUR), f"{png.name} : {Image.open(png).size}"
        vus += 1
    assert vus, "rien a controler : le lot est vide"
    print(f"controle : {vus} fichiers, tous en {LARGEUR} x {HAUTEUR}")




# --- Histoires Halloween (30/10) : deux carrousels de 5 slides, une legende par slide, CTA en 05 ---
# Meme DA que les photos citrouille du 29/10 : la base Flora de chaque histoire sert d'image
# d'ambiance a toutes ses scenes, pour que le lot ChatGPT ne derive pas vers une autre lumiere.

RATIO = "vertical 9:16"
CADRE = (" Leave the upper quarter of the image calm and uncluttered for a title added later, and keep the "
         "subject inside the central 70% of the width: the sides are cropped to 9:16.")
CITROUILLES = (" Smooth uncarved pumpkins only: no carved faces, no candles, no skulls, no cobwebs, "
               "no Halloween decoration of any kind.")

# cle -> produit, nom affiche, decor de base, puis 4 slides (numero, legende, ambiance, scene, enfant)
# scene None = la base Flora du 29/10 est deja la, aucune generation.
HISTOIRES = {
    "panda-citrouille": {
        "produit": "kawaii-16-panda-roux",
        "nom": "Peluche panda roux kawaii · 16 cm",
        "page": "/products/peluche-panda-roux-kawaii-16-cm",
        "decor": ("an autumn pumpkin field and a cosy family home, warm golden light, cream and rust "
                  "palette, soft natural photography like image 1"),
        "slides": [
            (1, "Dès que la porte claque, il sort.", None, None, None),
            (2, "Il lui faut la plus petite citrouille du champ.", "cal-citrouille-champ.jpg",
             "The plush sits upright in the same golden late afternoon pumpkin field as image 1, seen from a low "
             "angle very close to one huge orange pumpkin that towers over it, so the plush looks tiny beside "
             "it. Short grass, dried leaves, warm backlight, shallow depth of field." + CITROUILLES + CADRE,
             None),
            (3, "Le plus dur, c'est de rentrer avant lui.", "cal-citrouille-champ.jpg",
             "Seen from inside a family entrance hall: the plush sitting upright alone on the doormat just inside a "
             "half open front door, one very small orange pumpkin tucked between its stubby arms. "
             "Late afternoon golden light spills in from outside, a few autumn leaves blown onto the mat, "
             "warm wooden floor." + CITROUILLES + CADRE, None),
            (4, "Il ne saura jamais.", "cal-emotion-calin.png",
             "Evening in the child's bedroom: a boy about five years old lies in his bed under the pale blue "
             "knitted blanket, eyes closed, hugging the plush against his cheek with both arms, calm and "
             "asleep. One very small orange pumpkin sits on the bedside table beside a warm little lamp."
             + CITROUILLES + CADRE, "vivants/garcon-calin-pexels-27176097.jpg"),
        ],
    },
    "ours-citrouille": {
        "produit": "ours-boucle",
        "nom": "Peluche ours beige tout bouclé · 29 cm",
        "page": "/products/peluche-ours-beige-tout-boucle",
        "decor": ("a cosy family home in the evening, cream walls, warm lamp light, pale blue knitted "
                  "blanket, soft natural photography like image 1"),
        "slides": [
            (1, "Cette nuit, il y a un monstre dans la maison.", None, None, None),
            (2, "Il attend que tout le monde dorme.", "cal-citrouille-soir.jpg",
             "The teddy bear SITTING on a window seat in a cosy living room at night, facing the window: deep "
             "blue night sky and bare branches outside, one small smooth orange pumpkin beside it, a warm lamp "
             "glow coming from the side of the room. The bear is sitting, never standing."
             + CITROUILLES + CADRE, None),
            (3, "Il surveille le couloir.", "cal-citrouille-soir.jpg",
             "Seen from inside a dark child's bedroom: the teddy bear SITTING on the wooden floor in a half "
             "open doorway, back to the camera and head turned slightly, the warm hallway light behind it "
             "drawing a long rectangle of light across the floor. The bear is sitting, never standing."
             + CITROUILLES + CADRE, None),
            (4, "Son poste pour la nuit.", "cal-emotion-calin.png",
             "Night in the child's bedroom: a boy about five years old asleep in his bed under the pale blue "
             "knitted blanket, both arms around the teddy bear held against his chest. One small smooth "
             "orange pumpkin on the bedside table, a soft night light, deep blue window behind."
             + CITROUILLES + CADRE, "vivants/garcon-calin-pexels-27176097.jpg"),
        ],
    },
}

# la carte de fin du carrousel : fond creme, packshot du catalogue, et le CTA demande par Raji
CARTE = COMMUN + """
body{{background:transparent;color:{encre}}}
.marque{{position:absolute;left:0;right:0;top:112px;margin:0;text-align:center;
  font:700 68px/1 F,Georgia,serif;letter-spacing:-.01em}}
.nom{{position:absolute;left:80px;right:80px;top:1336px;height:150px;margin:0;text-align:center;
  display:flex;align-items:center;justify-content:center;font:700 52px/1.18 F,Georgia,serif}}
.port{{position:absolute;left:0;right:0;top:1508px;margin:0;text-align:center;
  font:600 34px/1 N,sans-serif;letter-spacing:.14em;text-transform:uppercase;opacity:.72}}
.cta{{position:absolute;left:50%;top:1624px;transform:translateX(-50%);
  padding:38px 104px;border-radius:999px;background:{encre};color:{creme};
  font:700 46px/1 N,sans-serif;letter-spacing:.06em}}
</style>
<p class="marque">Calinuage.com</p><p class="nom">{nom}</p>
<p class="port">Livraison offerte</p><div class="cta">Je l'adopte</div>"""


def _conf_histoire(cle):
    """Conf produit temporaire : meme pilote ChatGPT que les statiques, mais en 9:16 et hors chambre."""
    import carrousel_peluches as cp
    h = HISTOIRES[cle]
    conf = dict(cp.PRODUITS[h["produit"]])
    conf["dossier"] = f"histoires-tiktok/{cle}"
    conf["ratio"], conf["decor"] = RATIO, h["decor"]
    conf["slides"] = [(f"{n:02d}", f"{n:02d}.png", amb, None, scene) + ((enfant,) if enfant else ())
                      for n, _legende, amb, scene, enfant in h["slides"] if scene]
    return conf


def scenes():
    """Genere les scenes 02 a 04 de chaque histoire (ChatGPT img2img). Reprend ou ca s'est arrete."""
    sys.path.insert(0, str(NICHE / "build-theme"))
    import carrousel_peluches as cp
    for cle in HISTOIRES:
        cp.PRODUITS[f"hist-{cle}"] = _conf_histoire(cle)
        cp.generer(f"hist-{cle}")


def histoires():
    """Assemble les deux carrousels : 01 la base Flora, 02-04 les scenes, 05 la carte CTA."""
    from PIL import Image
    sys.path.insert(0, str(NICHE / "build-theme"))
    import carrousel_peluches as cp
    calq, sorties = LOT / "calques", LOT / "sorties"
    calq.mkdir(parents=True, exist_ok=True)
    c = _chrome()
    try:
        for cle, h in HISTOIRES.items():
            dossier = sorties / f"histoire-{cle}"
            dossier.mkdir(parents=True, exist_ok=True)
            gen = NICHE / "assets" / f"histoires-tiktok/{cle}"
            manquantes = [n for n, _l, _a, scene, _e in h["slides"]
                          if scene and not (gen / f"{n:02d}.png").exists()]
            if manquantes:
                print(f"histoire {cle} : scenes {manquantes} absentes, carrousel ecarte")
                for reste in dossier.glob("*.png"):
                    reste.unlink()
                dossier.rmdir()
                continue
            for n, legende, _amb, scene, _e in h["slides"]:
                source = (gen / f"{n:02d}.png") if scene else (LOT / "bases" / f"tk-{cle}-01.png")
                assert source.exists(), f"slide {n} absente : {source}"
                titre = calq / f"hist-{cle}-{n:02d}.png"
                _poser(c, TITRE, {"titre": legende}, titre)
                fond = _cadrer(Image.open(source).convert("RGBA"))
                fond = Image.alpha_composite(fond, Image.open(titre).convert("RGBA"))
                fond.convert("RGB").save(dossier / f"{n:02d}.png")
            # slide 05 : packshot du catalogue sur fond creme, jamais genere, plus le CTA
            packshot = NICHE / "assets" / cp.PRODUITS[h["produit"]]["dossier"] / "01-couverture.png"
            assert packshot.exists(), f"packshot absent : {packshot}"
            cadre = Image.new("RGBA", (LARGEUR, HAUTEUR), CREME)
            p = Image.open(packshot).convert("RGB")
            echelle = min((LARGEUR - 120) / p.width, 1020 / p.height)
            p = p.resize((round(p.width * echelle), round(p.height * echelle)), Image.LANCZOS)
            cadre.paste(p, ((LARGEUR - p.width) // 2, 300 + (1020 - p.height) // 2))
            carte = calq / f"hist-{cle}-cta.png"
            _poser(c, CARTE, {"nom": h["nom"], "creme": CREME, "encre": ENCRE}, carte)
            cadre = Image.alpha_composite(cadre, Image.open(carte).convert("RGBA"))
            cadre.convert("RGB").save(dossier / "05.png")
            print("histoire :", dossier.name, len(list(dossier.glob("*.png"))), "slides ->", h["page"])
    finally:
        c.close()


if __name__ == "__main__":
    etapes = {"--calques": calques, "--monter": monter, "--carrousels": carrousels,
              "--scenes": scenes, "--histoires": histoires, "--controle": controle}
    choisies = [etapes[a] for a in sys.argv[1:] if a in etapes] or list(etapes.values())
    for etape in choisies:
        etape()
