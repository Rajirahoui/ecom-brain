#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carrousels des trois sol-plafond 256 cm (PAWZ Road AMT0249GN / AMT0296BG / AMT0249BN).

  python3 carrousel_solplafond.py --plan               ce qui sera genere, sans rien generer
  python3 carrousel_solplafond.py beige                les slides manquantes du beige
  python3 carrousel_solplafond.py beige 02 05          seulement ces slides
  python3 carrousel_solplafond.py --toutes             les trois coloris, dans l'ordre

Grammaire : recette carrousel du cerveau TECHNIQUE, sections 6 et 7, grammaire
« arbres » du plan des 15 produits. Dix slides, la 09 rendue par code et la 10
reprise de la galerie A1 : huit passent par le moteur.

Les trois coloris ne sont PAS le meme objet repeint. Le vert porte une rampe, le
brun des accessoires champignon rouges et des plateaux verts, le beige une niche
coffre en bois clair. Aucune slide ou le produit se voit ne se mutualise : la
montrer sur une autre fiche serait une description fausse.

Un fil ChatGPT neuf par image (`Chat.fil_neuf`), jamais deux produits dans le
meme fil. Le fichier deja present n'est jamais regenere : le script se relance.
"""
import subprocess
import sys
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parents[3]          # le vault
NICHE = RACINE / "Niches" / "arbre-a-chat"
SCENES = NICHE / "assets" / "chat-a1-184"             # l'univers valide du 30/08
VIVANTS = NICHE / "refs" / "vivants"
CHAT_REEL = VIVANTS / "chat-tabby-reel.jpg"

sys.path.insert(0, str(RACINE / "_Scripts"))

# Palette CHATELIER, rappelee a chaque prompt : le moteur respecte les codes hexa.
PALETTE = "#2B1F14 #B4532A #FDFBF7 #F5EFE6 #EDE4D3 #E2D7C3"
DECOR = ("Parisian apartment, herringbone oak floor, white mouldings, boucle sofa, "
         f"soft daylight from a tall window, palette {PALETTE}")

COLORIS = {
    "vert": {
        "sku": "CHAT-A7-PALMIER",
        "dossier": "chat-a7-palmier",
        "produit": "refs/chat-a7-palmier/produit/pawz-packshot.jpg",
        # Corrige le 2026-09-29 : la corde du vert est TEINTEE verte et ses
        # plateaux sont en peluche couleur sable (packshot et visuel fabricant).
        "decrit": ("a floor-to-ceiling cat tree with sage green boucle plush columns, "
                   "green-dyed sisal rope segments on the left post, sand beige boucle "
                   "plush shelves and bowl hammocks, a green plush closed condo, a ramp "
                   "with a natural sisal mat and a green palm leaf on top"),
    },
    "beige": {
        "sku": "CHAT-A8-BEIGE256",
        "dossier": "chat-a8-beige256",
        "produit": "refs/chat-a8-beige256/produit/pawz-packshot.jpg",
        "decrit": ("a floor-to-ceiling cat tree in cream plush and light wood, two natural "
                   "sisal posts, tall cream plush posts, a green palm leaf on top, wide "
                   "fabric hammocks and a light wood closed condo box"),
    },
    "brun": {
        "sku": "CHAT-A9-CHAMPIGNON",
        "dossier": "chat-a9-champignon",
        "produit": "refs/chat-a9-champignon/produit/pawz-packshot.jpg",
        "decrit": ("a floor-to-ceiling cat tree with walnut brown plush columns, natural "
                   "sisal rope segments on the left post, sage green plush platforms, a "
                   "brown closed condo, a red rope mushroom step and a red bowl hammock"),
    },
}

# Les cotes ne sont publiees que sur le visuel de dimensions du beige : la niche
# et le hamac cotes ne se gravent que la. Hauteur et charge sont annoncees sur
# les trois. Une cote absente ne s'affiche pas (gate du plan des 15 produits).
# Le 2026-09-29 : vert et brun sont le chassis AMT0249, publie a 230 a 252 cm.
# Le beige seul fait 237 a 256. Et le brun ne porte que des TRONCONS de sisal,
# « Poteaux gainés de sisal » le decrivait mieux qu'il n'est.
TEXTE_COTE = {
    "beige": {"06": "Sa niche fermée, 40 × 28 cm.", "08": "Le hamac fait 33 cm de large."},
    "vert": {"03": "Du sisal teinté vert.", "05": "230 à 252 cm, du sol au plafond.",
             "06": "Il a sa pièce à lui.", "08": "Le hamac, tout en haut."},
    "brun": {"03": "Des tronçons de sisal naturel.", "05": "230 à 252 cm, du sol au plafond.",
             "06": "Il a sa pièce à lui.", "08": "Le hamac, tout en haut."},
}

# La scene 03 imposait une corde ecrue et une planche nue aux trois coloris.
# Juste sur le beige, fausse sur le vert : sa corde est verte, ses plateaux en
# peluche. Le rendu du 25/09 avait obei a la consigne, pas au produit.
SCENE_PAR_COLORIS = {
    ("vert", "03"): (
        "Tight macro on the left post where a green-dyed sisal rope segment meets the "
        "sage green boucle plush, and the round shelf above it, shallow depth of field, "
        "room blurred behind. The sisal rope is GREEN-dyed sage green, exactly like "
        "image 2, never natural beige. The shelf is sand beige boucle plush, exactly "
        "like image 2, never bare wood and never a wooden board."),
}

# cle, fichier, scene de reference, texte grave, chat reel joint, consigne de scene
SLIDES = [
    ("01", "01-packshot.png", "01-packshot.png", None, False,
     "Studio packshot on a plain warm off-white background #FDFBF7, the whole column "
     "standing free, seen slightly from below, no room, no floor line, no props."),
    ("02", "02-salon.png", "02-salon.png", "Le plafond devient son terrain.", True,
     "Wide living room shot, the column wedged between the oak floor and the white "
     "ceiling, BOTH floor and ceiling visible in frame, the cat of image 3 resting on "
     "an upper platform."),
    # La corde est NATURELLE sur les trois coloris : le 25/09, le moteur l'a
    # teinte en vert sur le palmier et a rendu le plateau en peluche. Montrer une
    # matiere que l'acheteur ne recevra pas est une description fausse, donc la
    # consigne nomme les deux matieres au lieu de les laisser deduire.
    ("03", "03-sisal.png", "03-matiere.png", "Poteaux gainés de sisal.", False,
     "Tight macro on one lower post and the shelf above it, the sisal rope winding "
     "visible fibre by fibre, shallow depth of field, room blurred behind. The sisal "
     "rope is NATURAL undyed beige, never dyed to the colour of the tree, and the "
     "shelf is the light wooden board of image 2, never plush and never fabric."),
    ("04", "04-calage.png", "04-stabilite.png", "Elle se cale, rien à percer.", False,
     "Low angle macro on the TOP of the column where the adjustable pads press against "
     "the white ceiling, the moulding visible, no drilling, no bracket, no screw in the "
     "wall."),
    ("05", "05-hauteur.png", "05-hauteur.png", "237 à 256 cm, du sol au plafond.", False,
     "Full height shot from the side, the column running from the oak floor to the "
     "ceiling, a boucle armchair at its foot for scale."),
    ("06", "06-niche.png", "06-niche.png", None, True,
     "Eye level shot on the closed condo, the cat of image 3 lying inside and looking "
     "out through the round opening."),
    ("07", "07-griffes.png", "07-sisal.png", "Le sisal est là pour ses griffes.", True,
     "The cat of image 3 standing on its hind legs, both front paws on a sisal post, "
     "claws in the rope, seen from the side."),
    ("08", "08-hamac.png", "02-salon.png", None, True,
     "Upward shot on the upper hammock, the cat of image 3 asleep in it, the ceiling "
     "and the top of the column visible, a completely different framing from any wide "
     "living room shot."),
]

GRAVURE = (
    'Engrave the line "{texte}" directly into the photograph, in a Young Serif style '
    "serif, regular weight, each line about 9% of the image height, two lines maximum, "
    "left aligned, at least 6% margin, no frame, no banner, no shadow, ink brown #2B1F14 "
    "on a light zone or off-white #FDFBF7 on a dark zone, with every French accent and a "
    "typographic apostrophe, placed by you in the calmest zone of this photograph."
)


def consigne(coloris, slide, texte):
    cle, _fichier, _scene, _t, vivant, scene = slide
    scene = SCENE_PAR_COLORIS.get((coloris, cle), scene)
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = staging reference: reproduce its room, composition, camera angle, "
        "lighting and mood. It shows a DIFFERENT cat tree: copy the room and the light, "
        "never its shapes, never its shelves, never its bowls.",
        "Image 2 = the product, the only object that may appear: " + COLORIS[coloris]["decrit"] +
        ". Keep it EXACTLY identical, shape, colour, proportions, material, finish and "
        "accessories. Do not redesign it, do not add or remove a single shelf, bowl, post "
        "or toy, and never borrow a part from image 1.",
    ]
    if vivant:
        lignes.append("Image 3 = a real photograph of a cat: copy its irregular fur, its "
                      "undercoat, its asymmetric whiskers and the photographic grain. One "
                      "single cat in the frame.")
    lignes += [f"Scene: {DECOR}.", scene]
    if texte:
        lignes.append(GRAVURE.format(texte=texte))
    else:
        lignes.append("No text at all in the image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from the attached images.",
        "No people in frame, neither men nor women, no hand, no silhouette.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


def texte_de(coloris, cle, defaut):
    return TEXTE_COTE.get(coloris, {}).get(cle, defaut)


def plan(coloris):
    dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
    for slide in SLIDES:
        cle, fichier, scene, texte, vivant, _s = slide
        yield cle, dossier / fichier, SCENES / scene, texte_de(coloris, cle, texte), vivant


def _chat():
    """Une connexion CDP fraiche, verifiee."""
    from chatgpt_img2img import Chat
    c = Chat()
    if not c.connecte():
        raise SystemExit("session ChatGPT fermee sur le profil de debug : se connecter a la main")
    # Fenetre masquee = image jamais decodee, donc canvas vide. bringToFront ne
    # demande pas Page.enable, dont les evenements encombreraient la connexion.
    c.cmd("Page.bringToFront")
    return c


def _ferme(c):
    try:
        c.ws.s.close()
    except Exception:
        pass


# Le websocket CDP ne survit pas aux dix minutes d'une generation : il tombe en
# ConnectionResetError au moment de lire le rendu, et le travail est paye sans
# etre recupere (constate deux fois le 2026-09-25). On n'attend donc JAMAIS sur
# une connexion ouverte : on envoie, on ferme, on repasse par des connexions
# courtes toutes les 20 s, et on en ouvre une derniere pour telecharger.
# 2400 s : le 25/09, un rendu est arrive apres 25 minutes, le tour agentique de
# ChatGPT etant bien plus lent que la generation directe. Couper trop tot jette
# une image deja payee.
ATTENTE_MAX = 2400
PAS = 20


def produire(coloris, cles=None):
    conf = COLORIS[coloris]
    produit = NICHE / conf["produit"]
    if not produit.exists():
        raise SystemExit(f"verrou produit absent : {produit}")
    dossier = NICHE / "assets" / conf["dossier"]
    dossier.mkdir(parents=True, exist_ok=True)

    for slide in SLIDES:
        cle, fichier, scene, texte, vivant, _s = slide
        if cles and cle not in cles:
            continue
        sortie = dossier / fichier
        if sortie.exists():
            print(f"  {coloris} {cle} deja la, passe", flush=True)
            continue
        refs = [SCENES / scene, produit] + ([CHAT_REEL] if vivant else [])
        for r in refs:
            if not r.exists():
                raise SystemExit(f"reference absente : {r}")
        t = texte_de(coloris, cle, texte)
        print(f"  {coloris} {cle} -> {sortie.name}" + (f"  « {t} »" if t else "  (sans texte)"),
              flush=True)
        _rendre(refs, consigne(coloris, slide, t), sortie)


def _rendre(refs, texte_consigne, sortie):
    """Un fil neuf, les references jointes, la consigne envoyee, le rendu rapatrie."""
    c = _chat()
    c.fil_neuf()
    avant = c.compte_rendus()
    c.joindre([str(r) for r in refs])
    c.ecrire(texte_consigne)
    c.envoyer()
    fil = (c.js("location.href") or "").rsplit("/", 1)[-1]
    _ferme(c)

    debut = time.time()
    pret = False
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


# ----------------------------------------------------------------- retouches
# Une retouche repart d'une slide DEJA validee et n'en change que le texte :
# le retirer pour une bande (decision du 27/09, une bande ne porte aucune
# gravure), ou le remplacer quand la phrase gravee est fausse. Repartir de la
# slide plutot que de la scene garde la meme prise de vue, le meme chat, la
# meme lumiere, et le moteur n'a qu'une chose a changer.
def consigne_retouche(coloris, texte):
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = the photograph to reproduce. Reproduce it EXACTLY: same framing, same "
        "camera angle, same room, same light, same cat, same cat tree, same colours, same "
        "materials. Do not move, add or remove a single object.",
        "Image 2 = the product reference: " + COLORIS[coloris]["decrit"] + ". Use it only to "
        "keep every colour and material of the cat tree faithful, never to change the scene.",
    ]
    if texte:
        lignes.append("The ONLY change: the line of text engraved in image 1 is replaced by "
                      "this one. " + GRAVURE.format(texte=texte))
    else:
        lignes.append("The ONLY change: remove the engraved text of image 1 entirely, and fill "
                      "its area with what would naturally be behind it. No text at all in the "
                      "image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from the attached images.",
        "No people in frame, neither men nor women, no hand, no silhouette.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


# coloris, slide de depart, sortie, texte (None = sans texte, pour une bande).
# Les sorties portent un nom neuf : aucune slide en ligne n'est ecrasee, et
# une relance ne refait que ce qui manque. La 03 du vert est regeneree en
# entier (`--vert03`) avant que sa version nue en derive.
RETOUCHES = [
    ("beige", "02-salon.png", "02-salon-nu.png", None),
    ("beige", "03-sisal.png", "03-sisal-nu.png", None),
    ("vert", "02-salon.png", "02-salon-nu.png", None),
    ("vert", "05-hauteur.png", "05-hauteur-v2.png", TEXTE_COTE["vert"]["05"]),
    ("vert", "03-sisal-v2.png", "03-sisal-nu.png", None),
    ("brun", "02-salon.png", "02-salon-nu.png", None),
    ("brun", "03-sisal.png", "03-sisal-v2.png", TEXTE_COTE["brun"]["03"]),
    ("brun", "03-sisal.png", "03-sisal-nu.png", None),
    ("brun", "05-hauteur.png", "05-hauteur-v2.png", TEXTE_COTE["brun"]["05"]),
]


def retoucher(seulement=None):
    for coloris, src, sortie, texte in RETOUCHES:
        if seulement and coloris not in seulement:
            continue
        dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
        if (dossier / sortie).exists():
            print(f"  {coloris} {sortie} deja la, passe", flush=True)
            continue
        if not (dossier / src).exists():
            print(f"  {coloris} {sortie} attend sa source {src}", flush=True)
            continue
        print(f"  {coloris} {src} -> {sortie}" + (f"  « {texte} »" if texte else "  (nue)"),
              flush=True)
        _rendre([dossier / src, NICHE / COLORIS[coloris]["produit"]],
                consigne_retouche(coloris, texte), dossier / sortie)


def vert03():
    """La 03 du vert, regeneree en entier depuis la scene : corde verte, plateau en peluche."""
    dossier = NICHE / "assets" / COLORIS["vert"]["dossier"]
    sortie = dossier / "03-sisal-v2.png"
    if sortie.exists():
        print(f"  vert {sortie.name} deja la, passe")
        return
    slide = next(sl for sl in SLIDES if sl[0] == "03")
    t = texte_de("vert", "03", slide[3])
    print(f"  vert 03 -> {sortie.name}  « {t} »", flush=True)
    _rendre([SCENES / slide[2], NICHE / COLORIS["vert"]["produit"]],
            consigne("vert", slide, t), sortie)


# --------------------------------------------------------------------- 09 et 10
# La synthese est rendue PAR CODE, pas par le moteur : ses quatre donnees sont
# des cotes, et une cote inventee est un mensonge au sens du gate HALAL (verrou 5
# du plan des 15 produits). Le carton est repris tel quel de la galerie A1 : il
# ne montre aucun produit, il est identique sur les cinq arbres de la boutique.
SERIF = "/System/Library/Fonts/Supplemental/Georgia.ttf"
ENCRE = (43, 31, 20)        # #2B1F14
PAPIER = (253, 251, 247)    # #FDFBF7

# Hauteur et charge viennent du visuel de cotes du fabricant de CHAQUE modele :
# refs/chat-a8-beige256/produit/pawz-cotes.jpg pour le beige,
# refs/chat-a7-palmier/produit/fabricant-cotes-AMT0249GN.jpg pour le vert,
# refs/chat-a9-champignon/produit/fabricant-cotes-AMT0249BN.jpg pour le brun.
COINS = {
    "beige": ["Sisal naturel", "237 à 256 cm", "20,5 kg annoncés", "Sans percer"],
    "vert": ["Sisal teinté vert", "230 à 252 cm", "20,5 kg annoncés", "Sans percer"],
    "brun": ["Sisal naturel", "230 à 252 cm", "20,5 kg annoncés", "Sans percer"],
}


def synthese(coloris, nom="09-synthese.png"):
    from PIL import Image, ImageDraw, ImageFont
    dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
    src = dossier / "01-packshot.png"
    if not src.exists():
        raise SystemExit(f"la synthese part du packshot, absent : {src}")
    cote = 1254
    im = Image.open(src).convert("RGB").resize((cote, cote), Image.LANCZOS)
    produit = im.resize((int(cote * 0.80), int(cote * 0.80)), Image.LANCZOS)
    planche = Image.new("RGB", (cote, cote), PAPIER)
    planche.paste(produit, ((cote - produit.width) // 2, int(cote * 0.13)))
    d = ImageDraw.Draw(planche)
    f = ImageFont.truetype(SERIF, int(cote * 0.036))
    marge = int(cote * 0.07)
    hg, hd, bg, bd = COINS[coloris]
    d.text((marge, marge), hg, font=f, fill=ENCRE)
    d.text((cote - marge, marge), hd, font=f, fill=ENCRE, anchor="ra")
    d.text((marge, cote - marge), bg, font=f, fill=ENCRE, anchor="ls")
    d.text((cote - marge, cote - marge), bd, font=f, fill=ENCRE, anchor="rs")
    out = dossier / nom
    planche.save(out)
    print(f"  {coloris} 09 -> {out.name}  {' · '.join(COINS[coloris])}")


def carton(coloris):
    import shutil
    dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
    src = SCENES / "10-carton.png"
    out = dossier / "10-carton.png"
    shutil.copy2(src, out)
    print(f"  {coloris} 10 -> {out.name}  (repris de chat-a1-184)")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:]]
    if "--plan" in args:
        for c in COLORIS:
            print(f"# {c} ({COLORIS[c]['sku']})")
            for cle, sortie, scene, texte, vivant in plan(c):
                etat = "OK " if sortie.exists() else "-> "
                print(f"  {etat}{cle} {sortie.name:18s} scene={scene.name:16s}"
                      f" chat={'oui' if vivant else 'non'}  {texte or '(sans texte)'}")
        sys.exit(0)
    if "--vert03" in args:
        vert03()
        sys.exit(0)
    if "--retouches" in args:
        retoucher([a for a in args if a in COLORIS] or None)
        sys.exit(0)
    if "--syntheses-v2" in args:
        for c in ("vert", "brun"):
            synthese(c, "09-synthese-v2.png")
        sys.exit(0)
    if "--finir" in args:
        for c in ("beige", "vert", "brun"):
            synthese(c); carton(c)
        sys.exit(0)
    if "--toutes" in args:
        for c in ("beige", "vert", "brun"):
            print(f"== {c}")
            produire(c)
        sys.exit(0)
    if not args:
        raise SystemExit(__doc__)
    coloris, cles = args[0], args[1:] or None
    if coloris not in COLORIS:
        raise SystemExit(f"coloris inconnu : {coloris} (vert, beige, brun)")
    produire(coloris, cles)
