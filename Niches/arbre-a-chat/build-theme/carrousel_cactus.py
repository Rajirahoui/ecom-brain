#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carrousel du griffoir cactus XL (PAWZ Road AMT0066GN-XL et AMT0066BN-XL).

  python3 carrousel_cactus.py --plan          ce qui sera produit
  python3 carrousel_cactus.py --generer       les slides manquantes du moteur
  python3 carrousel_cactus.py --cotes         l'infographie des cotes, rendue par code

Grammaire « griffoirs » du plan des 15 produits, adaptee : sept slides, dont six
photos et une infographie. Un seul produit ici, mais DEUX coloris de base vendus
en variantes (base verte GN, base jute BN) : chacun a son packshot, et la fiche
les montre tous les deux.

Les cotes viennent du visuel de dimensions du fournisseur : troncs de 83, 58 et
33 cm, base de 40 cm de diametre, 3,5 kg. Rien d'autre ne se grave.

Les photos fournisseur portent le filigrane PAWZ ROAD : aucun rendu ne doit le
laisser passer, et aucune ne reste dans la galerie (verrou 1 de la recette).
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import (  # noqa: E402  meme decor, meme typo, meme pilotage
    DECOR, GRAVURE, NICHE, SCENES, CHAT_REEL, ENCRE, PAPIER, SERIF, _chat, _ferme,
    ATTENTE_MAX, PAS,
)

PRODUIT = NICHE / "refs" / "chat-g6-cactus" / "produit"

# Deux coloris de base, vendus en DEUX FICHES distinctes depuis le 26/09 : chacune
# montre SA base, sinon elle decrit un article que l'acheteur ne recevra pas.
COLORIS = {
    "vert": {"dossier": "chat-g6-cactus", "lock": "pawz-vert.webp",
             "base": "the round base is covered in green plush"},
    "jute": {"dossier": "chat-g6-cactus-jute", "lock": "pawz-jute.webp",
             "base": "the round base is covered in tan jute coloured plush"},
}
DOSSIER = NICHE / "assets" / COLORIS["vert"]["dossier"]   # compatibilite medias_cactus.py


def dossier_de(coloris):
    return NICHE / "assets" / COLORIS[coloris]["dossier"]

# La corde EST teinte en vert sur ce produit : le dire au moteur, et ne jamais
# graver « sisal naturel » sur une fiche qui livre du vert.
DECRIT = ("a cactus shaped cat scratching post, only 83 cm tall, knee height for an adult: "
          "three upright trunks of different heights wrapped in GREEN dyed sisal rope, small "
          "cactus arms with rounded spiky green plush tips, a dangling ball on a cord, "
          "standing on one round flat base 40 cm across")
BASES = {"vert": "the round base is covered in green plush",
         "jute": "the round base is covered in tan jute coloured plush"}

# cle, fichier, scene de reference, lock produit, texte grave, chat reel, consigne de scene
SLIDES = [
    ("01", "01-packshot-vert.png", "01-packshot.png", "pawz-vert.webp", None, False,
     "Studio packshot on a plain warm off-white background #FDFBF7, the whole scratching "
     "post seen from a low three quarter angle, no room, no props. "
     + BASES["vert"]),
    ("01b", "02-packshot-jute.png", "01-packshot.png", "pawz-jute.webp", None, False,
     "Studio packshot on a plain warm off-white background #FDFBF7, same framing and same "
     "light as a catalogue series, no room, no props. " + BASES["jute"]),
    ("02", "03-salon.png", "02-salon.png", "pawz-vert.webp", "Trois troncs, trois hauteurs.", False,
     "The scratching post standing on the herringbone oak floor beside a boucle sofa, wide "
     "living room shot, the whole object visible from base to top, no cat. Keep the scale "
     "honest: its top reaches the seat cushion of the sofa, it is a small floor object, not "
     "a tall cat tree."),
    ("03", "04-base.png", "04-stabilite.png", "pawz-vert.webp", "Base de 40 cm de diamètre.", False,
     "Low macro on the round flat base where it meets the oak floor, the plush cover and "
     "the foot of the trunks visible, shallow depth of field."),
    ("04", "05-sisal.png", "03-matiere.png", "pawz-vert.webp", "Trois troncs gainés de sisal.",
     False,
     "Tight macro on one trunk, the green sisal rope winding visible fibre by fibre, one "
     "rounded plush cactus arm blurred behind."),
    ("06", "07-chat.png", "07-sisal.png", "pawz-vert.webp", "Il griffe debout, en s'étirant.", True,
     "The cat of image 3 standing on its hind legs, both front paws high on the tallest "
     "trunk, back fully stretched, seen from the side. The cat standing up is as tall as the "
     "post: it is a small object, keep that scale."),
]

# Cotes publiees par le fournisseur, et rien d'autre.
COTES = [("83 cm", "le tronc le plus haut"),
         ("58 cm", "le tronc du milieu"),
         ("33 cm", "le petit tronc"),
         ("40 cm", "le diamètre de la base"),
         ("3,5 kg", "le poids annoncé")]
NOTE = ("Cotes publiées par le fabricant sur son visuel de dimensions, relevé le 2026-09-25. "
        "Le poids est celui annoncé, pas une pesée.")


def consigne(slide, texte, coloris="vert"):
    _cle, _f, _s, _lock, _t, vivant, scene = slide
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = staging reference: reproduce its room, composition, camera angle, lighting "
        "and mood. It shows a DIFFERENT product: copy the room and the light, never its shapes.",
        "Image 2 = the product, the only object that may appear: " + DECRIT + ". Keep it EXACTLY "
        "identical, shape, colour, proportions, material, finish and accessories. Do not "
        "redesign it, do not add a trunk, an arm or a toy, and never borrow a part from image 1.",
    ]
    if vivant:
        lignes.append("Image 3 = a real photograph of a cat: copy its irregular fur, its undercoat, "
                      "its asymmetric whiskers and the photographic grain. One single cat.")
    lignes += [f"Scene: {DECOR}.", scene + " " + COLORIS[coloris]["base"] + "."]
    lignes.append(GRAVURE.format(texte=texte) if texte else "No text at all in the image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from the attached images: "
        "image 2 carries a PAWZ ROAD watermark and English captions, none of them may survive.",
        "No people in frame, neither men nor women, no hand, no silhouette.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


def generer(coloris="vert", cles=None):
    dossier = dossier_de(coloris)
    dossier.mkdir(parents=True, exist_ok=True)
    lock_couleur = COLORIS[coloris]["lock"]
    for slide in SLIDES:
        cle, fichier, scene, lock, texte, vivant, _s = slide
        if cles and cle not in cles:
            continue
        lock = lock_couleur
        sortie = dossier / fichier
        if sortie.exists():
            print(f"  {cle} deja la, passe", flush=True)
            continue
        refs = [SCENES / scene, PRODUIT / lock] + ([CHAT_REEL] if vivant else [])
        for r in refs:
            if not r.exists():
                raise SystemExit(f"reference absente : {r}")
        print(f"  {cle} -> {sortie.name}" + (f"  « {texte} »" if texte else "  (sans texte)"),
              flush=True)
        c = _chat()
        c.fil_neuf()
        avant = c.compte_rendus()
        c.joindre([str(r) for r in refs])
        c.ecrire(consigne(slide, texte, coloris))
        c.envoyer()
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
            raise SystemExit(f"aucun rendu neuf au bout de {ATTENTE_MAX} s sur la slide {cle}")
        time.sleep(4)
        c = _chat()
        try:
            print("    ", c.dernier_rendu(sortie), flush=True)
        finally:
            _ferme(c)
        time.sleep(5)


def cotes(coloris="vert"):
    """L'infographie des cotes, composee et non generee.

    Meme raison qu'au poteau de rechange : un chiffre grave par le moteur peut
    deriver, et une cote fausse est un mensonge au sens du gate HALAL.
    """
    from PIL import Image, ImageDraw, ImageFont
    dossier = dossier_de(coloris)
    packshot = dossier / ("01-packshot-vert.png" if coloris == "vert" else "01-packshot-jute.png")
    if not packshot.exists():
        raise SystemExit(f"l'infographie part du packshot, absent : {packshot}")
    cote = 1254
    pl = Image.new("RGB", (cote, cote), PAPIER)
    d = ImageDraw.Draw(pl)
    titre = ImageFont.truetype(SERIF, int(cote * 0.052))
    valeur = ImageFont.truetype(SERIF, int(cote * 0.042))
    libelle = ImageFont.truetype(SERIF, int(cote * 0.021))
    note = ImageFont.truetype(SERIF, int(cote * 0.0145))
    marge = int(cote * 0.075)

    d.text((marge, marge), "Les cotes.", font=titre, fill=ENCRE)

    encart = int(cote * 0.42)
    im = Image.open(packshot).convert("RGB").resize((encart, encart), Image.LANCZOS)
    pl.paste(im, (marge, int(cote * 0.30)))

    x = int(cote * 0.55)
    y = int(cote * 0.245)
    for v, l in COTES:
        d.line([(x, y), (cote - marge, y)], fill=(226, 215, 195), width=2)
        d.text((x, y + int(cote * 0.022)), v, font=valeur, fill=ENCRE)
        d.text((x, y + int(cote * 0.078)), l, font=libelle, fill=(122, 104, 85))
        y += int(cote * 0.118)

    mots, ligne, lignes = NOTE.split(), "", []
    for m in mots:
        essai = (ligne + " " + m).strip()
        if d.textlength(essai, font=note) > cote - x - marge:
            lignes.append(ligne)
            ligne = m
        else:
            ligne = essai
    lignes.append(ligne)
    yy = y + int(cote * 0.01)
    for l in lignes:
        d.text((x, yy), l, font=note, fill=(139, 124, 106))
        yy += int(cote * 0.023)

    out = dossier / "06-cotes.png"
    pl.save(out)
    print(f"  {coloris} cotes -> {out.name}  " + " · ".join(v for v, _ in COTES))


if __name__ == "__main__":
    a = sys.argv[1:]
    coloris = next((x for x in a if x in COLORIS), "vert")
    if "--plan" in a:
        for cle, fichier, scene, lock, texte, vivant, _s in SLIDES:
            etat = "OK " if (dossier_de(coloris) / fichier).exists() else "-> "
            print(f"  {etat}{cle} {fichier:22s} scene={scene:16s} lock={lock:14s}"
                  f" chat={'oui' if vivant else 'non'}  {texte or '(sans texte)'}")
        print(f"  {'OK ' if (dossier_de(coloris) / '06-cotes.png').exists() else '-> '}05 06-cotes.png"
              "        rendue par code   " + " · ".join(v for v, _ in COTES))
    elif "--cotes" in a:
        cotes(coloris)
    elif "--generer" in a:
        generer(coloris, [x for x in a if x not in ("--generer",) and x not in COLORIS] or None)
    else:
        raise SystemExit(__doc__)
