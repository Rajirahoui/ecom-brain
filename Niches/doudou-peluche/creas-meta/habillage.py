#!/usr/bin/env python3
"""Pose la legende et la carte de fin sur les deux videos Meta Calinuage (Raji, 29/10).

  python3 habillage.py        ecrit sorties/ca-video-<cle>-habillee.mp4

Les rushes bruts (peluche qui avance vers la camera) sortent de Flora, image-to-video depuis le
packshot du catalogue. Le texte ne passe jamais par un modele : il est pose ici, aux polices du
site, en calques PNG transparents composites par ffmpeg.

Carte de fin a partir de BASCULE secondes : la peluche reste visible, voile en haut pour le nom,
pastille en bas pour l'appel a l'action. Aucun chiffre non source, aucune urgence.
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
CREME, ENCRE = "#FBF8F2", "#2F4356"
BASCULE = 4.4          # secondes : la legende cede la place a la carte de fin
LARGEUR, HAUTEUR = 768, 960

VIDEOS = {
    "highland": ("Il arrive.<br>Et il ne repartira plus.", "Peluche vache highland · 25 cm"),
    "panda": ("Tout le monde a un ours.<br>Lui, un panda roux.", "Peluche panda roux kawaii · 16 cm"),
}

COMMUN = """<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:F;src:url('{fraunces}') format('woff2');font-weight:400 700}}
@font-face{{font-family:N;src:url('{nunito}') format('woff2');font-weight:400 700}}
html,body{{margin:0;width:%dpx;height:%dpx;overflow:hidden;background:transparent}}
body{{color:%s;font-family:N,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
""" % (LARGEUR, HAUTEUR, CREME)

LEGENDE = COMMUN + """
.voile{{position:absolute;left:0;right:0;bottom:0;height:300px;
  background:linear-gradient(to top,rgba(12,24,38,.72),rgba(12,24,38,0))}}
p{{position:absolute;left:46px;right:46px;bottom:74px;margin:0;text-align:center;
  font:700 40px/1.22 F,Georgia,serif;text-shadow:0 2px 16px rgba(12,24,38,.6)}}
</style><div class="voile"></div><p>{titre}</p>"""

FIN = COMMUN + """
.haut{{position:absolute;left:0;right:0;top:0;height:330px;
  background:linear-gradient(to bottom,rgba(12,24,38,.70),rgba(12,24,38,0))}}
.bas{{position:absolute;left:0;right:0;bottom:0;height:300px;
  background:linear-gradient(to top,rgba(12,24,38,.66),rgba(12,24,38,0))}}
.marque{{position:absolute;left:0;right:0;top:66px;margin:0;text-align:center;
  font:700 62px/1 F,Georgia,serif;letter-spacing:-.01em;text-shadow:0 2px 16px rgba(12,24,38,.6)}}
.sur{{position:absolute;left:46px;right:46px;top:152px;margin:0;text-align:center;
  font:600 21px/1.3 N,sans-serif;letter-spacing:.16em;text-transform:uppercase;
  text-shadow:0 2px 12px rgba(12,24,38,.6)}}
.cta{{position:absolute;left:50%;bottom:86px;transform:translateX(-50%);
  padding:25px 66px;border-radius:999px;background:{creme};color:{encre};
  font:700 29px/1 N,sans-serif;letter-spacing:.06em}}
</style><div class="haut"></div><div class="bas"></div>
<p class="marque">Calinuage</p><p class="sur">{sur}</p><div class="cta">Je l'adopte</div>"""


def calques():
    """Ecrit les PNG transparents de legende et de carte de fin, un jeu par video."""
    from cdp_headless import Chrome
    from PIL import Image
    calq = ICI / "calques"
    calq.mkdir(exist_ok=True)
    polices = dict(fraunces=(THEME / "fraunces-latin.woff2").as_uri(),
                   nunito=(THEME / "nunito-latin.woff2").as_uri())
    c = Chrome(port=9371, profile=tempfile.mkdtemp())
    try:
        c.emulate(LARGEUR, HAUTEUR, dpr=1, mobile=False)
        # sans cet appel la capture sort sur fond blanc et le calque masque la video
        c.cmd("Emulation.setDefaultBackgroundColorOverride", color={"r": 0, "g": 0, "b": 0, "a": 0})
        for cle, (titre, sur) in VIDEOS.items():
            for nom, gabarit, champs in (("legende", LEGENDE, {"titre": titre}),
                                         ("fin", FIN, {"sur": sur, "creme": CREME, "encre": ENCRE})):
                html = ICI / f"_{cle}-{nom}.html"
                html.write_text(gabarit.format(**polices, **champs))
                c.goto(html.as_uri(), wait=2)
                sortie = calq / f"{cle}-{nom}.png"
                c.shot(str(sortie))
                html.unlink()
                image = Image.open(sortie)
                assert image.size == (LARGEUR, HAUTEUR), f"{sortie} : {image.size}"
                assert image.mode == "RGBA" and image.getpixel((5, 480))[3] == 0, \
                    f"{sortie} : calque opaque, il masquerait la video"
                print("calque :", sortie.name)
    finally:
        c.close()


def a_du_son(chemin):
    sortie = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a",
                             "-show_entries", "stream=index", "-of", "json", str(chemin)],
                            capture_output=True, text=True).stdout
    return bool(json.loads(sortie or "{}").get("streams"))


def monter():
    sorties, calq = ICI / "sorties", ICI / "calques"
    for cle in VIDEOS:
        rush = sorties / f"ca-video-{cle}.mp4"
        assert rush.exists(), f"rush absent : {rush}"
        finale = sorties / f"ca-video-{cle}-habillee.mp4"
        commande = ["ffmpeg", "-v", "error", "-y", "-i", str(rush),
                    "-i", str(calq / f"{cle}-legende.png"), "-i", str(calq / f"{cle}-fin.png"),
                    "-filter_complex",
                    f"[0:v][1:v]overlay=0:0:enable='lt(t,{BASCULE})'[a];"
                    f"[a][2:v]overlay=0:0:enable='gte(t,{BASCULE})'[v]",
                    "-map", "[v]"]
        commande += (["-map", "0:a", "-c:a", "aac"] if a_du_son(rush) else ["-an"])
        commande += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                     "-movflags", "+faststart", str(finale)]
        subprocess.run(commande, check=True)
        assert finale.stat().st_size > 50_000, f"{finale} : sortie suspecte"
        print("monte :", finale.name)


if __name__ == "__main__":
    calques()
    monter()
