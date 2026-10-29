#!/usr/bin/env python3
"""Quatre statiques Meta Calinuage reprises du gabarit Brease (Raji, 29/10). Aucune pub n'est creee ici.

  python3 rendu.py            pose le texte sur les bases et ecrit les PNG finaux

Les bases (fonds sans texte) sont generees par Flora depuis le vrai packshot du catalogue et
vivent dans bases/. Le texte ne passe jamais par un modele : il est pose ici, aux polices du
site (Fraunces pour les titres, Nunito pour le reste).

Tout chiffre affiche est sourcee dans donnees/fiches_peluches.py ou donnees/delai_retour.py.
"""
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parent
sys.path.insert(0, str(NICHE.parents[1] / "_Scripts"))

THEME = NICHE / "build-theme" / "theme" / "assets"
BLEU, CREME, ENCRE = "#3D6A8E", "#FBF8F2", "#2F4356"

# cle -> (largeur, hauteur, couleur du texte, corps HTML)
CREAS = {
    "ca-highland": (1080, 1350, CREME, """
      <div class="pile haut-gauche ombre">
        <h1>Des Highlands.<br>À son lit.</h1>
        <p class="sur">Peluche vache highland · 25 cm</p>
        <p class="marque">Calinuage</p>
      </div>"""),

    "ca-hiver": (1080, 1920, CREME, """
      <div class="pile haut-centre ombre">
        <h1>Pour les longues<br>soirées d'hiver.</h1>
        <p class="sur">Peluche ours tout bouclé · 30 ou 38 cm</p>
        <p class="marque">Calinuage</p>
      </div>"""),

    "ca-double": (1080, 1350, ENCRE, """
      <div class="colonne">
        <p class="stat">Un doudou perdu,<br>c'est une nuit blanche.</p>
        <p class="stat">La formule 1 + 1 :<br>la seconde à <b>5 € de moins</b>.</p>
        <hr>
        <h1 class="serre">Deux fois le même.<br>Pour le jour où<br>il disparaît.</h1>
        <p class="marque gauche">Calinuage</p>
      </div>
      <div class="bandeau">Livraison offerte · Retours 14 jours</div>"""),

    "ca-panda": (1080, 1350, BLEU, """
      <div class="pile haut-centre">
        <h1>Tout le monde a un ours.<br>Lui a un panda roux.</h1>
        <p class="sur">Peluche panda roux kawaii · 16 cm</p>
        <p class="marque">Calinuage</p>
      </div>"""),
}

PAGE = """<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:F;src:url('{fraunces}') format('woff2');font-weight:400 700}}
@font-face{{font-family:N;src:url('{nunito}') format('woff2');font-weight:400 700}}
html,body{{margin:0;width:{l}px;height:{h}px;overflow:hidden}}
body{{color:{couleur};font-family:N,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
/* le fond est une balise img plein cadre : background-size:cover laissait un lisere au bas du 9:16 */
#fond{{position:fixed;inset:0;width:{l}px;height:{h}px;object-fit:cover;z-index:-1}}
h1{{margin:0;font:400 {titre}px/1.12 F,Georgia,serif;font-variation-settings:'SOFT' 100;letter-spacing:-.015em}}
.pile{{position:absolute;left:84px;right:84px}}
.haut-gauche{{top:92px;text-align:left}}
.haut-centre{{top:92px;text-align:center}}
.ombre h1,.ombre .sur,.ombre .marque{{text-shadow:0 2px 22px rgba(12,24,38,.55)}}
.sur{{margin:26px 0 0;font:600 25px/1.3 N,sans-serif;letter-spacing:.17em;text-transform:uppercase;opacity:.9}}
.marque{{margin:30px 0 0;font:700 42px/1 F,Georgia,serif;letter-spacing:-.01em}}
.colonne{{position:absolute;left:84px;top:104px;width:440px;text-align:left}}
.stat{{margin:0 0 28px;font:600 34px/1.32 N,sans-serif}}
.stat b{{font-weight:700;color:{bleu}}}
hr{{border:0;border-top:2px solid rgba(47,67,86,.22);margin:34px 0 36px;width:340px}}
.serre{{font-size:62px;line-height:1.1}}
.gauche{{text-align:left}}
.bandeau{{position:absolute;left:84px;right:84px;bottom:70px;padding:28px 0;text-align:center;
  background:{creme};border-radius:999px;color:{encre};
  font:700 26px/1 N,sans-serif;letter-spacing:.14em;text-transform:uppercase}}
</style><img id="fond" src="{fond}">{corps}"""


def rendre():
    from cdp_headless import Chrome
    from PIL import Image
    bases, sorties = ICI / "bases", ICI / "sorties"
    sorties.mkdir(exist_ok=True)
    manquantes = [c for c in CREAS if not (bases / f"{c}.png").exists()]
    assert not manquantes, f"bases absentes : {manquantes}"

    c = Chrome(port=9361, profile=tempfile.mkdtemp())
    try:
        for cle, (largeur, hauteur, couleur, corps) in CREAS.items():
            c.emulate(largeur, hauteur, dpr=1, mobile=False)
            html = ICI / f"{cle}.html"
            html.write_text(PAGE.format(
                fraunces=(THEME / "fraunces-latin.woff2").as_uri(), nunito=(THEME / "nunito-latin.woff2").as_uri(),
                fond=(bases / f"{cle}.png").as_uri(), l=largeur, h=hauteur, couleur=couleur,
                bleu=BLEU, creme=CREME, encre=ENCRE,
                titre=86 if hauteur > 1500 else 78, corps=corps))
            c.goto(html.as_uri(), wait=2)
            sortie = sorties / f"{cle}.png"
            c.shot(str(sortie))
            html.unlink()
            assert Image.open(sortie).size == (largeur, hauteur), f"{sortie} : mauvaise taille"
            print("rendu :", sortie.name, f"{largeur}x{hauteur}")
    finally:
        c.close()


if __name__ == "__main__":
    rendre()
