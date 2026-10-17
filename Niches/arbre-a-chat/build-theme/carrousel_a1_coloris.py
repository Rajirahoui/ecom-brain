#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carrousels des six coloris de l'arbre 184 cm (PAWZ Road AMT0204), depuis la serie
beige validee (`assets/chat-a1-184/`).

  python3 carrousel_a1_coloris.py --plan
  python3 carrousel_a1_coloris.py --generer [coloris] [cles]

Image 1 = la slide beige : sa scene, son cadrage, sa lumiere, son chat et la place
du texte. Image 2 = le packshot fournisseur du coloris : la FORME et les COULEURS
de l'arbre viennent de lui seul. Ce n'est pas une simple teinte : les deux roses
ont des perchoirs en fleur, le noir des accents rouges et un hamac imprime toile
d'araignee, le vert des poteaux en sisal teint vert et des plateaux camel.

Deux corrections par rapport au beige, voulues :
- aucun poids grave : le fabricant se contredit (10 kg sur Amazon, 17,2 kg sur
  AliExpress, docstring de fiches_a1_coloris.py) ;
- « sisal naturel » seulement la ou le sisal n'est pas teint (vert et noir : non).

La slide 10 (le carton ferme) ne montre pas l'arbre : elle est recopiee telle quelle.
"""
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import NICHE, CHAT_REEL, GRAVURE, _chat, _ferme, ATTENTE_MAX, PAS  # noqa: E402
from carrousel_nouveaux import compte, tirer_rendu, envoyer_avec_references  # noqa: E402  delai socket, attente tolerante, canvas

BEIGE = NICHE / "assets" / "chat-a1-184"
BANDES_SRC = NICHE / "refs" / "chat-a1-184-bandes"
REFS = NICHE / "refs"

COLORIS = {
    "gris": ("gris", True,
             "light grey plush on every platform, condo and perch, posts wrapped in natural "
             "beige sisal, light grey hammock, grey pompoms"),
    "anthracite": ("anthracite", True,
                   "dark charcoal grey plush on every platform, condo and perch, posts wrapped "
                   "in natural beige sisal with charcoal plush sections, charcoal hammock"),
    "vert": ("vert", False,
             "sage green plush on the condos, posts wrapped in GREEN dyed sisal, camel tan "
             "plush platforms and top perches, green hammock"),
    "rose-vert": ("rose-vert", True,
                  "pink plush condos and posts with natural sisal sections, the two top perches "
                  "are pink FLOWER shaped cushions, lime green platforms and lime green hammock"),
    "rose-bleu": ("rose-bleu", True,
                  "pink plush condos and posts with natural sisal sections, the two top perches "
                  "are light blue FLOWER shaped cushions, light blue platforms and light blue "
                  "hammock"),
    "noir": ("noir", False,
             "black plush everywhere, posts wrapped in black sisal, red trim on the edge of "
             "each platform, black hammock with a red spiderweb print, a small black spider "
             "toy hanging from the top"),
}

# cle, fichier beige, texte (None = sans texte), chat present
SLIDES = [
    ("01", "01-packshot.png", None, False),
    ("02", "02-salon.png", "Il monte, le salon reste à vous.", True),
    ("03", "03-matiere.png", "Panneau de particules, peluche.", False),
    ("04", "04-stabilite.png", "53 × 43 cm au sol.", False),
    ("05", "05-hauteur.png", "184 cm, huit niveaux.", False),
    ("06", "06-niche.png", "Deux niches fermées.", True),
    ("07", "07-sisal.png", None, True),            # texte selon le sisal, voir texte()
    ("08", "08-pieces.png", "Tout arrive à plat, à monter.", False),
    ("09", "09-synthese.png", None, False),        # quatre coins, voir consigne()
]


# Le 14/10, le gris a rendu l'arbre entier sur 03 et 04 au lieu du gros plan beige :
# quatre vues d'ensemble d'affilee. Le cadrage se rappelle donc en clair.
GROS_PLANS = {
    "03": "only the corner of one plush platform and the top of one sisal post, filling the frame",
    "04": "only the bottom of two posts and the base plate on the floor, filling the frame",
    "07": "only the cat standing and one sisal post filling the right half of the frame",
}


# Images des bandes de fiche, sans texte (decision de Raji du 27/09 : a droite d'une
# bande, une image, pas du texte). Source : les trois images dediees du beige,
# recopiees en PNG dans refs/chat-a1-184-bandes/. Chargees ensuite comme fichiers et
# posees en `src` de la bande, hors galerie.
# cle, source, sortie, deux chats, format, cadrage
BANDES = [
    ("B1", "ch-a1-deux-chats.png", "bande-deux-chats.png", True, "landscape 3:2",
     "Two cats on two different levels of the tree, exactly as in image 1. Keep all the "
     "important content inside the central horizontal band of the frame: the top and bottom "
     "fifths will be cropped."),
    ("B2", "ch-a1-matieres.png", "bande-matieres.png", False, "square 1:1",
     "CLOSE-UP exactly as in image 1: one sisal post against the edge of a plush platform, "
     "never the whole tree."),
    ("B3", "ch-a1-emprise.png", "bande-emprise.png", False, "square 1:1",
     "Same framing as image 1: the base of the tree on the floor between the sofa and the wall."),
]


def consigne_bande(coloris, bande):
    _cle, _src, _sortie, vivant, fmt, cadrage = bande
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = my own validated photo of the SAME cat tree model in beige: keep EXACTLY its "
        "room, camera angle, framing, light and mood" + (", and the same cats in the same poses"
        if vivant else "") + ".",
        "Image 2 = the supplier photo of the coloris to show: the cat tree in the final image "
        "must be EXACTLY the tree of image 2, its shapes, perch shapes, colours, hammock and "
        "accessories: " + COLORIS[coloris][2] + ". Where image 1 and image 2 differ on the tree, "
        "image 2 wins. Ignore the cats, insets and graphics of image 2.",
    ]
    if vivant:
        lignes.append("Image 3 = a real photograph of a cat, for fur texture and photographic grain.")
    lignes += [cadrage, "No text at all in the image.",
               "Remove any brand name, logo, watermark or printed text coming from image 2.",
               "No people in frame, neither men nor women, no hand.",
               f"Photorealistic, 4K, {fmt}."]
    return " ".join(lignes)


def texte(coloris, cle, defaut):
    if cle == "07":
        return "Sept poteaux en sisal naturel." if COLORIS[coloris][1] else "Sept poteaux gainés de sisal."
    return defaut


def consigne(coloris, slide):
    cle, _f, defaut, vivant = slide
    decrit = COLORIS[coloris][2]
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = my own validated photo of the SAME cat tree model in beige: keep EXACTLY its "
        "room, camera angle, framing, light, mood, and the position and size of the tree in "
        "the frame" + (", and keep the same cat in the same pose" if vivant else "") + ".",
        "Image 2 = the supplier photo of the coloris to show: the cat tree in the final image "
        "must be EXACTLY the tree of image 2, its shapes, perch shapes, colours, hammock, toys "
        "and accessories: " + decrit + ". Where image 1 and image 2 differ on the tree, image "
        "2 wins. Ignore the cats, insets and graphics of image 2.",
    ]
    if cle in GROS_PLANS:
        lignes.append("CRITICAL FRAMING: image 1 is a CLOSE-UP. Keep exactly the same tight framing "
                      "and the same part of the tree: " + GROS_PLANS[cle] + ". Never zoom out, never "
                      "show the whole cat tree.")
    if vivant:
        lignes.append("Image 3 = a real photograph of a cat, for fur texture and photographic grain.")
    if cle == "09":
        coin = "Sisal naturel" if COLORIS[coloris][1] else "Sept poteaux sisal"
        lignes.append(
            "Replace the four corner texts of image 1 by these four, same typeface, same size, "
            f"same corners: top left « {coin} », top right « 184 cm », bottom left « 2 niches », "
            "bottom right « 8 niveaux ». No other text, and never a weight in kg.")
    else:
        t = texte(coloris, cle, defaut)
        lignes.append(("Replace the text of image 1 by this line, same place: " + GRAVURE.format(texte=t))
                      if t else "No text at all in the image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from image 2.",
        "No people in frame, neither men nor women, no hand.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


def dossier(coloris):
    return NICHE / "assets" / f"chat-a1-184-{coloris}"


def generer(coloris, cles=None):
    d = dossier(coloris)
    d.mkdir(parents=True, exist_ok=True)
    carton = d / "10-carton.png"
    if not carton.exists():
        shutil.copy2(BEIGE / "10-carton.png", carton)
    lock = REFS / f"chat-a1-184-{COLORIS[coloris][0]}" / "produit" / "01-packshot.jpg"
    travaux = []  # (cle, sortie, references, consigne)
    for slide in SLIDES:
        cle, fichier, _t, vivant = slide
        travaux.append((cle, d / fichier, [BEIGE / fichier, lock] + ([CHAT_REEL] if vivant else []),
                        consigne(coloris, slide)))
    for bande in BANDES:
        cle, src, fichier, vivant, _fmt, _cad = bande
        travaux.append((cle, d / fichier, [BANDES_SRC / src, lock] + ([CHAT_REEL] if vivant else []),
                        consigne_bande(coloris, bande)))
    for cle, sortie, refs, texte_consigne in travaux:
        if cles and cle not in cles:
            continue
        if sortie.exists():
            print(f"  {coloris} {cle} deja la, passe", flush=True)
            continue
        for r in refs:
            if not r.exists():
                raise SystemExit(f"reference absente : {r}")
        print(f"  {coloris} {cle} -> {sortie.name}", flush=True)
        for essai in range(3):  # reprise seulement AVANT envoi, comme carrousel_nouveaux.py
            c = _chat()
            try:
                c.fil_neuf()
                avant = c.compte_rendus()
                c.joindre([str(r) for r in refs])
                c.ecrire(texte_consigne)
            except (ConnectionResetError, BrokenPipeError, OSError, SystemExit) as e:  # SystemExit : pieces jointes jamais affichees, rien n'est parti
                _ferme(c)
                print(f"    coupure avant envoi ({e}), essai {essai + 1}/3", flush=True)
                time.sleep(15)
                continue
            envoyer_avec_references(c, len(refs))
            break
        else:
            raise SystemExit(f"{coloris} {cle} : trois coupures avant envoi")
        debut, pret = time.time(), False
        while time.time() - debut < ATTENTE_MAX:
            time.sleep(PAS)
            n = compte()
            if n is not None and n > avant:
                pret = True
                break
        if not pret:
            raise SystemExit(f"aucun rendu neuf au bout de {ATTENTE_MAX} s sur {coloris} {cle}")
        time.sleep(4)
        print("    ", tirer_rendu(sortie, texte_consigne[-120:]), flush=True)
        if cle == "B1":
            recadrer_bandeau(sortie)
        time.sleep(5)


def recadrer_bandeau(chemin):
    """La bande « deux chats » du beige est un bandeau 1600 x 587 : on recadre au centre."""
    from PIL import Image
    im = Image.open(chemin)
    w, h = im.size
    hh = round(w * 587 / 1600)
    haut = (h - hh) // 2
    im.crop((0, haut, w, haut + hh)).save(chemin)


def main(argv):
    if "--plan" in argv:
        for k in COLORIS:
            print(k, "->", dossier(k))
            for s in SLIDES:
                t = texte(k, s[0], s[2]) if s[0] != "09" else "quatre coins"
                print(f"   {s[0]} {s[1]:18} {t or '(sans texte)'}{'  + chat' if s[3] else ''}")
            print("   10 10-carton.png       recopie du beige")
            for b in BANDES:
                print(f"   {b[0]} {b[2]:22} bande, sans texte{'  + chats' if b[3] else ''}")
        return
    reste = [a for a in argv if not a.startswith("--")]
    coloris = [a for a in reste if a in COLORIS] or list(COLORIS)
    cles = [a for a in reste if a not in COLORIS] or None
    if "--generer" in argv:
        for k in coloris:
            generer(k, cles)


if __name__ == "__main__":
    main(sys.argv[1:])
