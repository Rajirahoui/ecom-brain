#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le schema des cinq longueurs du poteau, une image par fibre.

  python3 longueurs_image.py --photo ecru     genere la photo des 5 poteaux (moteur)
  python3 longueurs_image.py --coter ecru     grave les cotes PAR CODE sur la photo
  python3 longueurs_image.py --televerser     derive en webp sous 250 Ko et envoie dans Files
  python3 longueurs_image.py --plan           ce qui existe deja

Partage du travail, et c'est la regle de la recette : le moteur fait la PHOTO,
le code fait les CHIFFRES. Un moteur d'image derive les cotes, et une cote fausse
est un mensonge au sens du gate HALAL. On ne lui demande donc aucun texte.

Les cinq longueurs (10, 20, 30, 40, 50 cm) et le diametre (6,5 cm) sont ceux
publies par le fournisseur, releves le 2026-09-12 au tableau de sourcing.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import DECOR, NICHE, PAPIER, ENCRE, SERIF, _chat, _ferme, ATTENTE_MAX, PAS

FIBRES = {
    "ecru": ("chat-p1-poteau", "natural undyed beige sisal rope"),
    "vert": ("chat-p1-poteau-vert", "green dyed sisal rope"),
    "brun": ("chat-p1-poteau-brun", "brown dyed sisal rope"),
    "jute": ("chat-p1-poteau-jute", "tan jute rope, with a visibly thicker strand than sisal"),
}
REFS = NICHE / "refs" / "chat-p1-poteau" / "couleurs"
# La mise en scene vient du visuel fournisseur depose par Raji le 27/09 : cinq
# poteaux debout, du plus long au plus court. Elle ne sera jamais publiee, elle
# sert de reference de composition, et son texte anglais ne doit pas survivre.
REF_SCENE = NICHE / "refs" / "chat-p1-poteau" / "longueurs" / "fournisseur-cinq-longueurs.png"
LONGUEURS = [("50 cm", 1.00), ("40 cm", 0.80), ("30 cm", 0.60), ("20 cm", 0.40), ("10 cm", 0.20)]
DIAMETRE = "6,5 cm"
NOTE = ("Longueurs publiées par le fabricant, relevées le 2026-09-12. "
        "Le diamètre est commun aux cinq.")


def dossier(fibre):
    return NICHE / "assets" / FIBRES[fibre][0]


def consigne(fibre):
    _d, corde = FIBRES[fibre]
    return " ".join([
        "Use ONLY the two attached images.",
        "Image 1 = staging reference: reproduce its composition, five posts of the same diameter "
        "standing upright side by side, from the tallest on the left to the shortest on the right, "
        "seen straight on. Copy that layout, never its background and never its captions.",
        f"Image 2 = the product: a cat tree replacement post, a cylinder wrapped in {corde}, "
        "with a threaded insert at each end. Keep the rope, its colour, its winding and the "
        "end caps EXACTLY identical.",
        "The tallest post is five times the height of the shortest, the three others in between, "
        "so the tops form a regular descending staircase.",
        f"Scene: plain warm off-white background #FDFBF7, soft daylight from the left, subtle "
        f"contact shadows, no room, no props. Palette {DECOR.split('palette ')[-1]}.",
        "NO TEXT, no number, no measurement, no arrow, no label anywhere in the image.",
        "Remove any brand name, logo or watermark coming from the attached image.",
        "No people, no animal in frame.",
        "Photorealistic, 4K, square 1:1.",
    ])


def photo(fibre):
    ref = REFS / f"{fibre}.jpg"
    for r in (REF_SCENE, ref):
        if not r.exists():
            raise SystemExit(f"reference absente : {r}")
    sortie = dossier(fibre) / "07-longueurs-photo.png"
    if sortie.exists():
        print(f"  {fibre} : photo deja la, passe")
        return
    sortie.parent.mkdir(parents=True, exist_ok=True)
    c = _chat()
    c.fil_neuf()
    avant = c.compte_rendus()
    c.joindre([str(REF_SCENE), str(ref)])
    c.ecrire(consigne(fibre))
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
        raise SystemExit(f"aucun rendu neuf au bout de {ATTENTE_MAX} s pour {fibre}")
    time.sleep(4)
    c = _chat()
    try:
        print(f"  {fibre} photo :", c.dernier_rendu(sortie))
    finally:
        _ferme(c)


def coter(fibre):
    """Grave les cinq cotes par code, a droite de la photo, plus le diametre."""
    from PIL import Image, ImageDraw, ImageFont
    src = dossier(fibre) / "07-longueurs-photo.png"
    if not src.exists():
        raise SystemExit(f"photo absente : {src}. Lancer --photo d'abord.")
    cote = 1254
    photo_im = Image.open(src).convert("RGB").resize((cote, cote), Image.LANCZOS)
    pl = Image.new("RGB", (cote, cote), PAPIER)
    # La photo occupe la gauche, les cotes la colonne de droite.
    largeur_photo = int(cote * 0.66)
    pl.paste(photo_im.resize((largeur_photo, cote), Image.LANCZOS), (0, 0))
    d = ImageDraw.Draw(pl)
    d.rectangle([largeur_photo, 0, cote, cote], fill=PAPIER)

    titre = ImageFont.truetype(SERIF, int(cote * 0.040))
    valeur = ImageFont.truetype(SERIF, int(cote * 0.034))
    libelle = ImageFont.truetype(SERIF, int(cote * 0.0175))
    note = ImageFont.truetype(SERIF, int(cote * 0.0125))

    x = largeur_photo + int(cote * 0.035)
    d.text((x, int(cote * 0.075)), "Cinq longueurs.", font=titre, fill=ENCRE)
    y = int(cote * 0.19)
    for nom, _ratio in LONGUEURS:
        d.line([(x, y), (cote - int(cote * 0.035), y)], fill=(226, 215, 195), width=2)
        d.text((x, y + int(cote * 0.018)), nom, font=valeur, fill=ENCRE)
        y += int(cote * 0.105)
    d.line([(x, y), (cote - int(cote * 0.035), y)], fill=(226, 215, 195), width=2)
    d.text((x, y + int(cote * 0.018)), DIAMETRE, font=valeur, fill=ENCRE)
    d.text((x, y + int(cote * 0.062)), "de diamètre, sur les cinq", font=libelle, fill=(122, 104, 85))

    mots, ligne, lignes = NOTE.split(), "", []
    for m in mots:
        essai = (ligne + " " + m).strip()
        if d.textlength(essai, font=note) > cote - x - int(cote * 0.035):
            lignes.append(ligne); ligne = m
        else:
            ligne = essai
    lignes.append(ligne)
    yy = int(cote * 0.90)
    for l in lignes:
        d.text((x, yy), l, font=note, fill=(139, 124, 106))
        yy += int(cote * 0.020)

    out = dossier(fibre) / "07-longueurs.png"
    pl.save(out)
    print(f"  {fibre} cotes -> {out.name}  " + " · ".join(n for n, _ in LONGUEURS))


def televerser():
    """Derive chaque schema en WebP sous 250 Ko et l'envoie dans Files.

    Une image de bande n'est pas servie depuis la galerie : elle vit dans Files,
    et `televerser_images.televerser` refuse au-dela de 250 Ko.
    """
    import json
    from PIL import Image
    from televerser_images import televerser
    sections = NICHE / "assets" / "sections"
    sections.mkdir(parents=True, exist_ok=True)
    urls = {}
    for fibre in FIBRES:
        src = dossier(fibre) / "07-longueurs.png"
        if not src.exists():
            raise SystemExit(f"schema absent : {src}. Lancer --photo puis --coter.")
        out = sections / f"ch-p1-{fibre}-longueurs.webp"
        im = Image.open(src).convert("RGB").resize((1200, 1200), Image.LANCZOS)
        for q in (82, 78, 72, 66, 60):
            im.save(out, "WEBP", quality=q, method=6)
            if out.stat().st_size <= 250 * 1024:
                break
        alt = f"Les cinq longueurs du poteau de rechange en {fibre}, de 10 a 50 cm"
        url, _fid = televerser(out, alt)
        urls[fibre] = url
        print(f"  {fibre} -> {url}  ({out.stat().st_size // 1024} Ko)")
    (Path(__file__).parent / "urls_longueurs.json").write_text(
        json.dumps(urls, ensure_ascii=False, indent=1), encoding="utf-8")
    print("urls_longueurs.json ecrit")


if __name__ == "__main__":
    a = sys.argv[1:]
    cibles = [x for x in a if x in FIBRES] or list(FIBRES)
    if "--plan" in a:
        for f in FIBRES:
            for n in ("07-longueurs-photo.png", "07-longueurs.png"):
                print(f"  {'OK ' if (dossier(f) / n).exists() else '-> '}{f:5s} {n}")
    elif "--photo" in a:
        for f in cibles:
            photo(f)
    elif "--televerser" in a:
        televerser()
    elif "--coter" in a:
        for f in cibles:
            coter(f)
    else:
        raise SystemExit(__doc__)
