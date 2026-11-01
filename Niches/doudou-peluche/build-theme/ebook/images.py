"""Les neuf images du guide « Les 7 premiers jours », img2img ChatGPT.

Même pilote que les carrousels (`carrousel_peluches.py`) : un fil neuf par image,
références vérifiées avant l'envoi, rendu tiré par son alt, refus d'un rendu
identique à une image déjà payée.

Image 1 = `cal-chambre.jpg`, référence de RENDU (sa lumière et sa palette, jamais ses
formes : elle montre un autre ours). Images 2 et 3 = les verrous produit de `ours-boucle`,
le seul jouet qui a le droit d'apparaître. C'est une référence du catalogue, donc un
lecteur qui veut l'acheter trouve bien ce qu'il a vu.

Aucune personne à l'image : ni homme, ni femme, ni enfant, ni main, ni silhouette.

Usage : python3 ebook/images.py            toutes les images manquantes
        python3 ebook/images.py jour4      une seule
Relançable : une image déjà sur le disque est sautée.
"""
import sys
import time
from pathlib import Path

ICI = Path(__file__).resolve().parent
BUILD = ICI.parent
NICHE = BUILD.parent
sys.path.insert(0, str(BUILD))

import carrousel_peluches as cp  # noqa: E402
from carrousel_peluches import (ATTENTE_MAX, PAS, _chat, _ferme, compte,  # noqa: E402
                                doublon, envoyer_avec_references, tirer_rendu)

# Le DECOR des carrousels decrit une chambre d'enfant, mais la reference de rendu est une
# chambre de bebe : la premiere serie a rendu cinq lits a barreaux et deux mobiles. Le guide
# s'adresse au parent d'un enfant de 3 a 12 ans, le berceau le contredit page apres page.
DECOR = ("a sunlit bedroom belonging to a child of about six, in the same style as image 1: soft "
         "sky blue walls #CFE3F2, cream and white furniture #FBF8F2, white cotton bedding, a pale "
         "blue knitted blanket #EAF3FA, light oak floor, a fluffy cream rug, soft daylight from a "
         "window, gentle shadows, shallow depth of field, real photographic grain. A grown child's "
         "room, never a nursery: no crib, no cot, no bed with bars or rails, no baby mobile, no "
         "changing table, no nursery furniture of any kind, anywhere in the frame")

SORTIE = NICHE / "assets" / "ebook"
AMBIANCE = NICHE / "visuels" / "ambiance" / "cal-chambre.jpg"
LOCKS = [NICHE / "refs" / "ours-boucle" / "produit" / "beige.jpg",
         NICHE / "refs" / "ours-boucle" / "produit" / "paire.jpg"]
REFERENCES = [AMBIANCE] + LOCKS
DECRIT = cp.PRODUITS["ours-boucle"]["decrit"]

SCENES = [
    dict(cle="couverture", fichier="couverture.png", ratio="portrait 3:4",
         scene="The teddy bear sitting at the edge of a child's bed, late afternoon light, seen "
               "slightly from the side. Leave the upper third of the frame almost empty, only the "
               "wall and the light, so a title can sit there."),
    dict(cle="ouverture", fichier="ouverture.png",
         scene="The teddy bear leaning out of an open kraft cardboard box on a light oak floor, "
               "cream tissue paper around it, the flaps still up."),
    dict(cle="jour1", fichier="jour1.png",
         scene="The teddy bear sitting alone in the middle of the fluffy cream rug, front view at "
               "its eye level, the room open and quiet around it."),
    dict(cle="jour2", fichier="jour2.png",
         scene="The teddy bear sitting on a child's wooden desk next to a small blank paper label "
               "and a pencil lying beside it."),
    dict(cle="jour3", fichier="jour3.png",
         scene="The teddy bear sitting on a low wooden shelf at child height, between two upright "
               "picture books, the rest of the shelf tidy."),
    dict(cle="jour4", fichier="jour4.png",
         scene="The teddy bear sitting on a made child's bed in a bedroom at night, a small warm "
               "night light glowing on the bedside table, curtains drawn, everything else dark and soft."),
    dict(cle="jour5", fichier="jour5.png",
         scene="The teddy bear's head and arms coming out of the top of a small pale blue canvas "
               "backpack standing on the floor of a bright hallway, the zip half open."),
    dict(cle="jour6", fichier="jour6.png",
         scene="The teddy bear hanging on a wooden clothes airer by two wooden pegs, a folded white "
               "towel on the rail below, daylight from a window."),
    dict(cle="jour7", fichier="jour7.png",
         scene="The teddy bear sitting on a wooden table next to a small sewing kit: a wooden spool "
               "of cream thread, a needle stuck in a pin cushion and one spare button."),
]


def reference_rendu():
    """La couverture une fois validée, sinon la chambre d'ambiance.

    Chaîner sur une image déjà bonne garde la lumière ET évite de réimporter le
    berceau de `cal-chambre.jpg`, qui n'est là que comme référence de rendu.
    """
    couverture = SORTIE / "couverture.png"
    return couverture if couverture.exists() else AMBIANCE


def consigne(scene):
    """Le prompt envoyé pour une scène. Les règles qui ne bougent jamais sont en tête."""
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = rendering reference from my own website: reproduce its light, palette, "
        "photographic style and mood. It shows a DIFFERENT toy: copy the room and the light, "
        "never its shapes.",
        "Image 2 = the product, the only toy that may appear: " + DECRIT + ". Keep it EXACTLY "
        "identical, shape, colour, proportions, material and finish. Do not redesign it and never "
        "borrow a part from image 1.",
        "Image 3 = a second view of the same bear, for its face only; ignore everything around it.",
        f"Scene: {DECOR}.",
        scene["scene"],
        "No text at all in the image.",
        "Remove any brand name, logo, watermark or printed text coming from the attached images.",
        "No people in frame: no man, no woman, no child, no hand, no arm, no silhouette.",
        f"Photorealistic, 4K, {scene.get('ratio', 'square 1:1')}.",
    ]
    return " ".join(lignes)


def generer(cles=None):
    """Tire les images manquantes. S'arrête à la première anomalie, garde ce qui est fait."""
    SORTIE.mkdir(parents=True, exist_ok=True)
    manquantes = [r for r in REFERENCES if not r.exists()]
    if manquantes:
        raise SystemExit(f"référence absente : {manquantes}")
    for scene in SCENES:
        if cles and scene["cle"] not in cles:
            continue
        sortie = SORTIE / scene["fichier"]
        if sortie.exists():
            print(f"  {scene['cle']} déjà là, passe", flush=True)
            continue
        texte = consigne(scene)
        refs = [reference_rendu()] + LOCKS
        print(f"  {scene['cle']} -> {sortie.name} (rendu : {refs[0].name})", flush=True)
        for essai in range(3):  # coupure AVANT envoi : rien n'est parti, on peut reprendre
            c = _chat()
            try:
                c.fil_neuf()
                avant = c.compte_rendus()
                c.joindre([str(r) for r in refs])
                c.ecrire(texte)
            except (ConnectionResetError, BrokenPipeError, OSError, SystemExit) as e:
                _ferme(c)
                print(f"    coupure avant envoi ({e}), essai {essai + 2}/3", flush=True)
                time.sleep(15)
                continue
            envoyer_avec_references(c, len(refs))
            break
        else:
            raise SystemExit(f"{scene['cle']} : trois coupures avant envoi")
        debut = time.time()
        while time.time() - debut < ATTENTE_MAX:
            time.sleep(PAS)
            n = compte()
            if n is not None and n > avant:
                break
        else:
            raise SystemExit(
                f"aucun rendu neuf au bout de {ATTENTE_MAX} s sur {scene['cle']} : quota ChatGPT "
                "probablement atteint, il arrive comme un message texte dans le fil. "
                "Les images déjà tirées restent bonnes, relancer demain.")
        time.sleep(4)
        try:
            print("    ", tirer_rendu(sortie, texte[-120:]), flush=True)
        except SystemExit:  # rendu A/B : le compteur bouge avant que l'image soit chargée
            time.sleep(30)
            print("    ", tirer_rendu(sortie, texte[-120:]), flush=True)
        copie = doublon(sortie)
        if copie:
            sortie.unlink()
            raise SystemExit(f"{scene['cle']} : rendu identique à {copie}, le fil a resservi une "
                             "image déjà payée ; série arrêtée")
        time.sleep(5)
    print("SERIE_FINIE", flush=True)


if __name__ == "__main__":
    generer(sys.argv[1:] or None)
