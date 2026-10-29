#!/usr/bin/env python3
"""Huit videos Meta Calinuage au gabarit exact des concurrents (Raji, 29/10). Aucune pub n'est creee ici.

  python3 kawaii.py --calques    PNG transparents de legende et de carte de fin
  python3 kawaii.py --monter     composite les rushes -> sorties/kw-<animal>.mp4
  python3 kawaii.py              les deux

Reprise litterale du gabarit releve dans ~/Downloads/META-CONCU : meme legende
« Petites pattes. Gros fou rire. », meme mouvement (la peluche marche vers la camera sur fond
studio uni), meme bascule sur une carte de fin au dernier tiers. Deux cartes de fin coexistent
chez les concurrents, on garde les deux pour les comparer : gabarit A sur fond bleu, gabarit B
sur fond vert.

Couleurs echantillonnees au pixel sur leurs videos, pas approchees.
Le texte ne passe jamais par un modele : il est pose ici, a la Nunito du site.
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
LEGENDE_TEXTE = "Petites pattes. Gros fou rire."     # mot pour mot le leur, choix de Raji
PART_CARTE = 1 / 3                                   # la carte de fin occupe le dernier tiers

# gabarit A : fond bleu, la marque en gros arque, bouton rose. Gabarit B : fond vert, le nom du
# produit, bouton creme. animal -> (gabarit, nom affiche, handle de la page de destination)
VIDEOS = {
    "lapin":    ("A", "Lapin kawaii", "peluche-lapin-kawaii-16-cm"),
    "panda":    ("A", "Panda kawaii", "peluche-panda-kawaii-16-cm"),
    "chien":    ("A", "Chien kawaii", "peluche-chien-kawaii-16-cm"),
    "pingouin": ("A", "Pingouin kawaii", "peluche-pingouin-kawaii-16-cm"),
    "tigre":    ("B", "Tigre kawaii", "peluche-tigre-kawaii-16-cm"),
    "renard":   ("B", "Renard kawaii", "peluche-renard-kawaii-16-cm"),
    "chat":     ("B", "Chat kawaii", "peluche-chat-kawaii-16-cm"),
    "elephant": ("B", "Éléphant kawaii", "peluche-elephant-kawaii-16-cm"),
}

PASTILLE_A, ROSE = "#FAF0F5", "#FF56C1"
PASTILLE_B, VERT = "#FEF3E4", "#194939"

SOCLE = """<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:N;src:url('{nunito}') format('woff2');font-weight:400 1000}}
html,body{{margin:0;width:{l}px;height:{h}px;overflow:hidden;background:transparent}}
body{{color:#fff;font-family:N,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
/* la Nunito du site est a poids fixe : on epaissit au contour, pas au poids, pour retrouver
   le gras tres lourd du gabarit concurrent */
.gras{{font-weight:700;-webkit-text-stroke:{trait}px currentColor;paint-order:stroke fill}}
"""

LEGENDE = SOCLE + """
p{{position:absolute;left:28px;right:28px;bottom:{bas}px;margin:0;text-align:center;
  font-size:{taille}px;line-height:1.1;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
</style><p class="gras">{texte}</p>"""

# gabarit A : « MA PELUCHE » puis la marque arquee en SVG, et le bouton rose
CARTE_A = SOCLE + """
.sur{{position:absolute;left:0;right:0;top:{sur_y}px;margin:0;text-align:center;
  font-size:{sur_px}px;letter-spacing:.02em;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
svg{{position:absolute;left:0;top:{arc_y}px}}
svg text{{fill:#fff;font-family:N,sans-serif;font-weight:700;font-size:{arc_px}px;
  paint-order:stroke;stroke:#fff;stroke-width:{arc_trait}px;stroke-linejoin:round;
  filter:drop-shadow(0 2px 14px rgba(0,0,0,.45))}}
.eclat{{position:absolute;color:#fff;font-size:{eclat_px}px;text-shadow:0 0 18px rgba(255,255,255,.9)}}
.bouton{{position:absolute;left:50%;bottom:{bouton_y}px;transform:translateX(-50%);
  width:{bouton_l}px;height:{bouton_h}px;border-radius:{rayon}px;background:{pastille};
  color:{rose};font-size:{bouton_px}px;letter-spacing:.03em;
  display:flex;align-items:center;justify-content:center}}
</style>
<p class="sur gras">MA PELUCHE</p>
<svg viewBox="0 0 {l} {arc_h}" width="{l}" height="{arc_h}">
  <defs><path id="arc" d="M {arc_m} {arc_bas} Q {arc_mid} {arc_haut} {arc_fin} {arc_bas}"/></defs>
  <text text-anchor="middle"><textPath href="#arc" startOffset="50%">CALINUAGE</textPath></text>
</svg>
<span class="eclat" style="left:{e1x}px;top:{e1y}px">&#10022;</span>
<span class="eclat" style="left:{e2x}px;top:{e2y}px;font-size:{eclat2_px}px">&#10022;</span>
<div class="bouton gras">COMMANDEZ</div>"""

# gabarit B : le nom du produit, « qui court », et le bouton creme
CARTE_B = SOCLE + """
.nom{{position:absolute;left:24px;right:24px;top:{nom_y}px;margin:0;text-align:center;
  font-size:{nom_px}px;line-height:1.05;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
.action{{position:absolute;left:24px;right:24px;top:{act_y}px;margin:0;text-align:center;
  font-size:{act_px}px;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
.bouton{{position:absolute;left:50%;bottom:{bouton_y}px;transform:translateX(-50%);
  width:{bouton_l}px;height:{bouton_h}px;border-radius:{rayon}px;background:{pastille};
  color:{vert};font-size:{bouton_px}px;font-weight:700;
  -webkit-text-stroke:{trait}px currentColor;paint-order:stroke fill;
  display:flex;align-items:center;justify-content:center}}
</style>
<p class="nom gras">{nom}</p><p class="action gras">qui court</p>
<div class="bouton">Adoptez-le</div>"""


def taille_du_rush(chemin):
    sortie = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
         "stream=width,height", "-show_entries", "format=duration", "-of", "json", str(chemin)],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(sortie)
    f = d["streams"][0]
    return f["width"], f["height"], float(d["format"]["duration"])


AJUSTE_ARC = """(() => {
  const t = document.querySelector('svg text');
  const p = document.getElementById('arc');
  const large = t.getComputedTextLength(), chemin = p.getTotalLength();
  const px = parseFloat(getComputedStyle(t).fontSize);
  // le mot doit tenir dans 96 % de l'arc : « CALINUAGE » fait une lettre de plus que leur mot
  const k = Math.min(1, (chemin * 0.96) / large);
  t.style.fontSize = (px * k) + 'px';
  return {large, chemin, px, k, apres: t.getComputedTextLength()};
})()"""


def ajuster_arc(c):
    """Reduit la marque arquee jusqu'a ce qu'elle tienne dans l'arc, sans la rogner."""
    r = c.cmd("Runtime.evaluate", expression=AJUSTE_ARC, returnByValue=True)
    v = r["result"]["value"]
    assert v["apres"] <= v["chemin"], f"la marque deborde encore : {v}"
    print(f"  arc ajuste x{v['k']:.2f} ({v['large']:.0f} -> {v['apres']:.0f} px "
          f"pour un arc de {v['chemin']:.0f} px)")


def calques():
    """Un PNG de legende et un PNG de carte de fin par animal, sur fond transparent."""
    from cdp_headless import Chrome
    from PIL import Image
    calq = ICI / "calques"
    calq.mkdir(exist_ok=True)
    nunito = (THEME / "nunito-latin.woff2").as_uri()

    rushes = {a: ICI / "rushes" / f"kw-{a}.mp4" for a in VIDEOS}
    absents = [a for a, p in rushes.items() if not p.exists()]
    if absents:                      # on habille ce qui est pret, on repassera pour le reste
        print("rushes absents, ignores pour l'instant :", ", ".join(absents))
    tailles = {a: taille_du_rush(p) for a, p in rushes.items() if p.exists()}

    c = Chrome(port=9381, profile=tempfile.mkdtemp())
    try:
        for animal, (gabarit, nom, _handle) in VIDEOS.items():
            if animal not in tailles:
                continue
            l, h, _ = tailles[animal]
            c.emulate(l, h, dpr=1, mobile=False)
            c.cmd("Emulation.setDefaultBackgroundColorOverride", color={"r": 0, "g": 0, "b": 0, "a": 0})
            u = h / 960          # tout est cote sur le 720x960 du concurrent, puis mis a l'echelle

            trait = round(1.6 * u, 2)
            pages = {"legende": LEGENDE.format(
                nunito=nunito, l=l, h=h, texte=LEGENDE_TEXTE, trait=trait,
                bas=round(78 * u), taille=round(42 * u))}

            if gabarit == "A":
                pages["fin"] = CARTE_A.format(
                    nunito=nunito, l=l, h=h, pastille=PASTILLE_A, rose=ROSE, trait=trait,
                    sur_y=round(40 * u), sur_px=round(46 * u),
                    arc_y=round(88 * u), arc_h=round(170 * u), arc_px=round(124 * u),
                    arc_trait=round(7 * u, 1),
                    arc_m=round(6 * u), arc_fin=l - round(6 * u), arc_mid=l // 2,
                    arc_bas=round(142 * u), arc_haut=round(84 * u),
                    eclat_px=round(34 * u), eclat2_px=round(20 * u),
                    e1x=round(112 * u), e1y=round(300 * u), e2x=round(148 * u), e2y=round(338 * u),
                    bouton_y=round(55 * u), bouton_l=round(420 * u), bouton_h=round(80 * u),
                    rayon=round(18 * u), bouton_px=round(44 * u))
            else:
                pages["fin"] = CARTE_B.format(
                    nunito=nunito, l=l, h=h, pastille=PASTILLE_B, vert=VERT, nom=nom, trait=trait,
                    nom_y=round(42 * u), nom_px=round(54 * u),
                    act_y=round(112 * u), act_px=round(35 * u),
                    bouton_y=round(72 * u), bouton_l=round(320 * u), bouton_h=round(66 * u),
                    rayon=round(6 * u), bouton_px=round(35 * u))

            for nom_calque, html_source in pages.items():
                html = ICI / f"_kw-{animal}-{nom_calque}.html"
                html.write_text(html_source)
                c.goto(html.as_uri(), wait=2)
                if gabarit == "A" and nom_calque == "fin":
                    ajuster_arc(c)
                sortie = calq / f"kw-{animal}-{nom_calque}.png"
                c.shot(str(sortie))
                html.unlink()
                image = Image.open(sortie)
                assert image.size == (l, h), f"{sortie} : {image.size} au lieu de {(l, h)}"
                assert image.mode == "RGBA" and image.getpixel((4, h // 2))[3] == 0, \
                    f"{sortie} : calque opaque, il masquerait la video"
                print("calque :", sortie.name)
    finally:
        c.close()


def monter():
    sorties, calq = ICI / "sorties", ICI / "calques"
    sorties.mkdir(exist_ok=True)
    for animal in VIDEOS:
        rush = ICI / "rushes" / f"kw-{animal}.mp4"
        if not rush.exists() or not (calq / f"kw-{animal}-fin.png").exists():
            print("saute :", animal, "(rush ou calque absent)")
            continue
        _l, _h, duree = taille_du_rush(rush)
        bascule = round(duree * (1 - PART_CARTE), 2)
        finale = sorties / f"kw-{animal}.mp4"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(rush),
             "-i", str(calq / f"kw-{animal}-legende.png"), "-i", str(calq / f"kw-{animal}-fin.png"),
             "-filter_complex",
             f"[0:v][1:v]overlay=0:0:enable='lt(t,{bascule})'[a];"
             f"[a][2:v]overlay=0:0:enable='gte(t,{bascule})'[v]",
             "-map", "[v]", "-an",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
             "-movflags", "+faststart", str(finale)], check=True)
        assert finale.stat().st_size > 50_000, f"{finale} : sortie suspecte"
        print(f"monte : {finale.name}  (carte de fin a {bascule} s sur {duree:.2f} s)")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg in ("", "--calques"):
        calques()
    if arg in ("", "--monter"):
        monter()
    if arg not in ("", "--calques", "--monter"):
        sys.exit(__doc__)
