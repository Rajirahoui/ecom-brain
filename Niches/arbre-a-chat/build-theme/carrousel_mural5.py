#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carrousel de l'ensemble mural 5 pieces (PAWZ Road AMT0379BG et AMT0379BK).

  python3 carrousel_mural5.py --plan              ce qui sera produit
  python3 carrousel_mural5.py clair               les slides manquantes du bois clair
  python3 carrousel_mural5.py noir 02 05          seulement ces slides

Les deux coloris ne sont PAS le meme objet repeint, et l'ecart va plus loin que
la couleur du bois : le poteau du noir est gaine de sisal TEINTE NOIR quand celui
du clair est en sisal naturel, ses marches sont en feutre gris fonce, et son
tapis garde un sisal ecru mais borde de noir. Le releve est dans
refs_mural5.MATIERES, et c'est lui qui pilote les consignes : aucune slide ou le
produit se voit ne se mutualise entre les deux fiches.

La galerie fournisseur, elle, est commune aux deux : le verrou produit vient donc
de refs_mural5.VERROU, jamais d'un fichier choisi a la main.

Un fil ChatGPT neuf par image. Le fichier deja present n'est jamais regenere :
le script se relance sans rien repayer.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import (  # noqa: E402  meme decor, meme typo, meme pilotage
    DECOR, GRAVURE, NICHE, CHAT_REEL, ATTENTE_MAX, PAS, _chat, _ferme,
)
import refs_mural5  # noqa: E402

SCENES = NICHE / "assets" / "chat-m2-parcours5"      # l'univers mural valide du store

COLORIS = {
    "clair": {
        "dossier": "chat-m4-mural5-clair",
        "decrit": (
            "a five piece wall mounted cat climbing set in LIGHT BIRCH PLYWOOD with black "
            "metal L brackets: one long shelf 84 cm wide topped with a cream shaggy plush "
            "cushion, one short shelf 42 cm wide with the same cream plush, one natural "
            "undyed sisal post carrying a small plywood platform with a thick natural rope "
            "hanging from its edge, a two step wooden stair whose steps are topped with "
            "beige felt, and a rectangular sisal scratching mat edged with cream rope"),
        "sisal": ("The sisal on the post is NATURAL undyed beige, and the scratching mat is "
                  "natural sisal edged with cream rope."),
    },
    "noir": {
        "dossier": "chat-m4-mural5-noir",
        "decrit": (
            "a five piece wall mounted cat climbing set in DARK WALNUT STAINED WOOD with "
            "black metal L brackets and a pale plywood edge showing on every board: one long "
            "shelf 84 cm wide topped with a BLACK shaggy plush cushion, one short shelf 42 cm "
            "wide with the same black plush, one BLACK DYED SISAL post carrying a small "
            "walnut platform with a thick natural rope hanging from its edge, a two step "
            "stair whose steps are topped with dark grey felt, and a rectangular scratching "
            "mat of natural sisal edged with BLACK rope"),
        "sisal": ("The sisal on the post is DYED BLACK, never natural beige. The scratching "
                  "mat is natural sisal but its edging is black."),
    },
}

# cle, fichier, scene de reference, texte grave, chat reel joint, consigne de scene
SLIDES = [
    ("01", "01-packshot.png", "01-packshot.png", None, False,
     "Studio packshot on a plain warm off-white background #FDFBF7, the five pieces arranged "
     "as they would be mounted on a wall, seen straight on, no room, no floor line, no props."),
    ("02", "02-mur-habite.png", "02-mur-habite.png", "Le mur devient son terrain.", True,
     "Wide living room shot, the five pieces mounted on one plain wall above a sofa, the whole "
     "arrangement visible in frame, the cat of image 3 lying on the long shelf. The floor stays "
     "completely empty, that is the whole point of the shot."),
    ("03", "03-plateforme.png", "03-fixation.png", "84 cm de long, coussin amovible.", False,
     "Tight three quarter view of the long shelf alone on the wall, its shaggy plush cushion and "
     "the raised wooden edge that holds it, shallow depth of field, room blurred behind."),
    ("04", "04-fixation.png", "03-fixation.png", "Deux équerres, rien au sol.", False,
     "Low angle macro under one shelf, the two black metal L brackets screwed into the wall "
     "clearly visible, the empty floor far below out of focus."),
    ("05", "05-sisal.png", "04-matiere.png", "Le poteau et le tapis, de près.", False,
     "Tight macro on the sisal post and the sisal scratching mat side by side, the rope winding "
     "and the woven mat visible fibre by fibre."),
    ("06", "06-chat.png", "06-passerelle.png", "Il monte marche après marche.", True,
     "The cat of image 3 caught mid climb, front paws on the upper step of the two step stair, "
     "back legs still on the lower one, seen from the side. Keep the scale honest: one step is "
     "30 cm wide, the cat covers it almost entirely."),
]


# Les BANDES de la fiche portent deja leur texte dans la colonne d'a cote : une
# phrase gravee y redit le titre, et l'infographie des cotes y rejouait le
# tableau entier. Decision de Raji du 27/09 : a droite d'une bande, une image et
# rien d'autre. Les slides de la GALERIE gardent leur gravure, la rien ne les
# accompagne. Les trois slides reprises en bande ont donc une version nue.
SLIDES_NUES = [(cle, fichier.replace(".png", "-nu.png"), scene, None, vivant, sc)
               for cle, fichier, scene, _texte, vivant, sc in SLIDES
               if cle in ("02", "04", "05")]


def fichiers_graves():
    """Les fichiers qui portent une gravure. Une bande ne peut pas en deriver."""
    return {fichier for _c, fichier, _s, texte, _v, _sc in SLIDES if texte}


def consigne(coloris, slide, texte):
    """La consigne double verrou de la recette, avec les matieres du coloris.

    La phrase sur le sisal est posee sur TOUTES les slides, pas seulement la
    macro : le 25/09 sur le palmier, le moteur a teint la corde a la couleur de
    l'arbre sur une slide de salon ou personne ne l'attendait.
    """
    _cle, _fichier, _scene, _t, vivant, scene = slide
    conf = COLORIS[coloris]
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = staging reference: reproduce its room, composition, camera angle, lighting "
        "and mood. It shows a DIFFERENT wall set: copy the room and the light, never its "
        "shapes, never its shelves, never its house.",
        "Image 2 = the product, the only object that may appear: " + conf["decrit"] +
        ". Keep it EXACTLY identical, shape, colour, proportions, material, finish and "
        "accessories. Do not redesign it, do not add or remove a single shelf, step, post or "
        "rope, and never borrow a part from image 1.",
        conf["sisal"],
    ]
    if vivant:
        lignes.append("Image 3 = a real photograph of a cat: copy its irregular fur, its "
                      "undercoat, its asymmetric whiskers and the photographic grain. One "
                      "single cat in the frame.")
    lignes += [f"Scene: {DECOR}.", scene]
    lignes.append(GRAVURE.format(texte=texte) if texte else "No text at all in the image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from the attached "
        "images: image 2 carries a PAWZ ROAD watermark and English captions, none of them "
        "may survive.",
        "No people in frame, neither men nor women, no hand, no silhouette.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


def dossier_de(coloris):
    return NICHE / "assets" / COLORIS[coloris]["dossier"]


def plan(coloris, slides=None):
    d = dossier_de(coloris)
    for cle, fichier, scene, texte, _vivant, _s in (slides or SLIDES):
        etat = "deja la  " if (d / fichier).exists() else "a generer"
        print(f"  {coloris:6s} {cle}  {fichier:20s} scene={scene:20s} {etat}"
              + (f"  « {texte} »" if texte else "  (sans texte)"))


def produire(coloris, cles=None, slides=None):
    verrou = refs_mural5.VERROU[coloris]
    if not verrou.exists():
        raise SystemExit(f"verrou produit absent : {verrou}. Lancer refs_mural5.py --ranger.")
    d = dossier_de(coloris)
    d.mkdir(parents=True, exist_ok=True)

    for slide in (slides or SLIDES):
        cle, fichier, scene, texte, vivant, _s = slide
        if cles and cle not in cles:
            continue
        sortie = d / fichier
        if sortie.exists():
            print(f"  {coloris} {cle} deja la, passe", flush=True)
            continue
        refs = [SCENES / scene, verrou] + ([CHAT_REEL] if vivant else [])
        for r in refs:
            if not r.exists():
                raise SystemExit(f"reference absente : {r}")
        print(f"  {coloris} {cle} -> {sortie.name}"
              + (f"  « {texte} »" if texte else "  (sans texte)"), flush=True)

        c = _chat()
        c.fil_neuf()
        avant = c.compte_rendus()
        c.joindre([str(r) for r in refs])
        c.ecrire(consigne(coloris, slide, texte))
        c.envoyer()
        fil = (c.js("location.href") or "").rsplit("/", 1)[-1]
        _ferme(c)

        debut, pret = time.time(), False
        while time.time() - debut < ATTENTE_MAX:
            time.sleep(PAS)
            c = _chat()
            try:
                pret = c.compte_rendus() > avant
            finally:
                _ferme(c)
            if pret:
                break
        if not pret:
            raise SystemExit(
                f"aucun rendu neuf au bout de {ATTENTE_MAX} s sur le fil {fil}. Generation "
                "refusee, ou quota journalier atteint : il arrive comme un message texte "
                "ordinaire, pas comme une erreur.")

        time.sleep(4)
        c = _chat()
        try:
            w, h, alt = c.dernier_rendu(sortie)
        finally:
            _ferme(c)
        print(f"     {w}x{h}  alt={alt!r}  fil={fil}", flush=True)
        time.sleep(5)


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    jeu = SLIDES_NUES if "--nues" in sys.argv else SLIDES
    if "--plan" in sys.argv:
        for coloris in COLORIS:
            plan(coloris, jeu)
    elif args:
        produire(args[0], args[1:] or None, jeu)
    else:
        print(__doc__)
