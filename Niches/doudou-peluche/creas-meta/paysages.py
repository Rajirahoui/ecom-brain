#!/usr/bin/env python3
"""Trois bases paysage 9:16 pour le lot TikTok (Raji, 30/10), au rendu de ca-hiver et ca-highland.

  python3 paysages.py        genere ce qui manque dans assets/tiktok-paysages/

Pas de Flora : le pilote img2img ChatGPT de carrousel_peluches, meme chemin que statiques.py.
Reference de rendu = les deux bases Flora deja validees par Raji (plaine enneigee a l'heure bleue,
collines des Highlands a l'aube) : vrai paysage, peluche petite dans le cadre, lumiere rasante.
Un paysage par peluche, suivant l'animal. Aucune citrouille : Halloween est abandonne (30/10).
"""
import shutil
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parent
sys.path.insert(0, str(NICHE / "build-theme"))

CALME = (" Leave the upper fifth of the image calm and empty (open sky only) for a title added later, "
         "and keep the plush inside the central 80% of the width.")
CADRE = ("Wide landscape photograph, the plush small in the frame, standing upright on its two feet, "
         "seen at its own eye level, sharp against a deep landscape that recedes to a visible horizon. "
         "Cinematic natural light, no studio lighting, no bokeh wall right behind the plush.")

# cle -> (produit, ambiance de rendu, paysage)
PAYSAGES = {
    "panda-roux": ("kawaii-16-panda-roux", "cal-paysage-colline.png",
                   "a misty mountain forest at dawn: wooded slopes receding into layers of blue mist, "
                   "a valley far below, the first golden light raking across the treetops, dew on the "
                   "moss. The plush stands upright on a flat mossy rock in the foreground."),
    "renard":     ("kawaii-16-renard", "cal-paysage-colline.png",
                   "a heath of purple heather and golden birch trees at sunset: long low light, long "
                   "shadows across the grass, rolling hills fading into haze behind. The plush stands "
                   "upright on a lichen covered stone in the foreground."),
    "pingouin":   ("kawaii-16-pingouin", "cal-paysage-hiver.png",
                   "a wide snowfield at blue hour: untouched snow stretching to a distant line of frosted "
                   "trees, the last orange of the sunset on the horizon under a deep blue sky. The plush "
                   "stands upright in the fresh snow in the foreground."),
}


def generer():
    import carrousel_peluches as cp
    for cle, (produit, ambiance, paysage) in PAYSAGES.items():
        sortie = ICI / "tiktok" / "bases" / f"tk-{cle}-01.png"
        if sortie.exists():
            print(f"{cle} deja la, passe", flush=True)
            continue
        conf = dict(cp.PRODUITS[produit])
        conf["dossier"] = "tiktok-paysages"
        conf["ratio"] = "vertical 9:16"
        conf["decor"] = paysage
        conf["slides"] = [("01", f"tk-{cle}-01.png", ambiance, None, CADRE + CALME)]
        cp.PRODUITS[cle] = conf
        cp.generer(cle)
        shutil.copy(cp.dossier_de(cle) / f"tk-{cle}-01.png", sortie)
        print("base :", sortie.name, flush=True)


if __name__ == "__main__":
    generer()
