#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carrousels des peluches Calinuage, img2img ChatGPT (recette du vault, § 6 et § 7).

  python3 carrousel_peluches.py --plan <produit>              ce qui sera produit
  python3 carrousel_peluches.py --generer <produit> [cles]    les slides manquantes
  python3 carrousel_peluches.py --publier <produit>           la galerie validee sur la fiche

Meme pilote que Chateliers (fil neuf par slide, references verifiees a l'envoi, rendu
tire par son alt). Image 1 = une image d'ambiance deja validee du site (reference de
rendu, memoire « toujours avec une reference »), images 2 et 3 = verrous produit
(photos fournisseur, jamais publiees). Aucune personne a l'image : ni femme, ni enfant.
Seules les valeurs de la fiche fournisseur se gravent (taille), rien d'autre.
"""
import sys
import time
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parent
sys.path.insert(0, str(NICHE.parents[1] / "_Scripts"))
sys.path.insert(0, str(NICHE.parent / "arbre-a-chat" / "build-theme"))
from carrousel_solplafond import _chat, _ferme, ATTENTE_MAX, PAS  # noqa: E402  pilote eprouve
from carrousel_nouveaux import envoyer_avec_references, tirer_rendu, compte  # noqa: E402

sys.path.insert(0, str(ICI / "donnees"))  # fiches_couleurs, fiches_peluches
AMBIANCE = NICHE / "visuels" / "ambiance"
REFS = NICHE / "refs"

DECOR = ("a sunlit child's bedroom in the same style as image 1: soft sky blue walls #CFE3F2, "
         "cream and white furniture #FBF8F2, white cotton bedding, a pale blue knitted blanket "
         "#EAF3FA, light oak floor, a fluffy cream rug, soft morning light from a window, gentle "
         "shadows, shallow depth of field, real photographic grain")

GRAVURE = ('Engrave the line "{texte}" directly into the photograph, in a soft rounded serif in '
           "the style of Fraunces, regular weight, each line about 9% of the image height, two "
           "lines maximum, left aligned, at least 6% margin, no frame, no banner, no shadow, deep "
           "blue #3D6A8E on a light zone or cream #FBF8F2 on a dark zone, with every French accent "
           "and a typographic apostrophe, placed by you in the calmest zone of this photograph.")

PRODUITS = {
    "westie-42": {
        "dossier": "westie-42",
        "locks": ["westie/produit/westie-allonge-profil.jpg", "westie/produit/westie-tete-face.jpg"],
        "decrit": ("a plush toy of a West Highland white terrier lying flat on its belly, about "
                   "42 cm long: curly off-white fur, small upright pink felt ears lined with white "
                   "fur, round shiny black bead eyes, a big round black nose, short legs stretched "
                   "forward, a small upright tail. It is a soft toy, not a real dog: keep the plush "
                   "look, the felt ears and the bead eyes"),
        # (cle, fichier, ambiance, texte grave ou None, scene[, photo reelle d'un enfant])
        "slides": [
            ("01", "01-couverture.png", "cal-age-3-6.jpg", None,
             "Cover photo for an online shop: the plush lying on the fluffy cream rug, three "
             "quarter front view at its eye level, the whole plush in frame and large (about 70% "
             "of the image width), the bedroom softly blurred behind. No other toy."),
            ("02", "02-lit.png", "cal-age-1-3.jpg", "Le chiot dont il rêvait.",
             "The plush lying on a child's bed, on the pale blue duvet against a soft pillow, "
             "morning light, as if it was waiting for the child to come back. Product on the "
             "lower two thirds of the image."),
            ("03", "03-detail.png", "cal-age-0-12.jpg", None,
             "Close-up macro of the plush's face and front paws filling the frame, showing the "
             "curly fur texture, one pink ear and the shiny black nose. Add exactly two small "
             "annotations in the same soft serif, deep blue #3D6A8E, each one a small dot on the "
             "plush joined by a thin straight line to its label: \"Poil tout bouclé\" pointing at "
             "the curly fur of the head, and \"Oreilles toutes douces\" pointing at the pink ear. "
             "Labels about 5% of the image height, every French accent, nothing else written."),
            ("04", "04-tente.png", "cal-age-3-6.jpg", None,
             "The plush lying on the rug at the entrance of a white play tent, two closed picture "
             "books with plain covers nearby, seen from a low angle, calm and tender."),
            ("05", "05-taille.png", "cal-chambre.jpg", None,
             "Side view of the plush lying on a white bed next to a plain white pillow for scale. "
             "Draw one thin deep blue #3D6A8E horizontal dimension line with small end ticks, "
             "running from the tip of its nose to the end of its body, and engrave the label "
             "\"42 cm\" centred just above the line, in the same soft serif, about 7% of the "
             "image height. Nothing else written."),
            ("06", "06-nuit.png", "cal-hero.jpg", "Il veille sur ses nuits.",
             "Evening in the same bedroom: the plush lying on the pillow of a child's bed, a pale "
             "blue blanket, warm light from a small cloud-shaped night light, the window deep "
             "blue outside, cosy and calm."),
            ("07", "07-synthese.png", "cal-chambre.jpg", None,
             "The plush lying on the cream rug, front three quarter view, on the upper two thirds "
             "of the image. Along the bottom edge, on the plain rug, engrave four short entries "
             "side by side, evenly spaced, each with a tiny thin line icon above it, deep blue "
             "#3D6A8E, same soft serif, about 4% of the image height: \"Livraison offerte\", "
             "\"Retours 14 jours\", \"Poil tout bouclé\", \"42 cm\". No banner, no frame, nothing "
             "else written."),
            # Demande de Raji (20/10) : un enfant qui s'en sert, pour que le parent se projette.
            ("08", "08-enfant.png", "cal-age-1-3.jpg", "Son nouveau meilleur ami.",
             "A little boy about five years old sits on his bed in this bedroom and hugs the plush "
             "tightly against his cheek with both arms, eyes closed, a happy peaceful smile, in "
             "simple light blue pyjamas. The plush is clearly visible, its face and pink ears "
             "turned towards the camera. Natural soft morning light, candid family photo feeling.",
             "vivants/garcon-calin-pexels-27176097.jpg"),
        ],
    },
}


# Galerie publiee : ordre valide par Raji le 20/10 (l'enfant juste apres la couverture), alt par slide.
GALERIES = {
    "westie-42": {
        "fiche": "gid://shopify/Product/16100436017483",
        "ordre": [
            ("01-couverture.png", "Peluche chien westie blanc allongée sur un tapis crème, dans une chambre d'enfant"),
            ("08-enfant.png", "Un petit garçon serre contre sa joue la peluche westie, les yeux fermés"),
            ("02-lit.png", "Peluche westie allongée sur un lit d'enfant, couette bleu ciel"),
            ("03-detail.png", "Gros plan sur le poil tout bouclé et les oreilles roses de la peluche westie"),
            ("04-tente.png", "Peluche westie allongée devant une tente de jeu, à côté de livres"),
            ("05-taille.png", "Peluche westie de profil sur un lit, longueur de 42 cm"),
            ("06-nuit.png", "Peluche westie sur l'oreiller, le soir, éclairée par une veilleuse nuage"),
            ("07-synthese.png", "Peluche westie sur un tapis : livraison offerte, retours 14 jours, poil bouclé, 42 cm"),
        ],
    },
}


def publier(produit):
    """Remplace la galerie de la fiche par les slides validees : televerse, rattache, detache
    l'ancienne (sans la supprimer des Fichiers), PUIS reordonne et relit (memoire « ordonner apres »)."""
    sys.path.insert(0, str(ICI / "donnees"))
    from boutique import charger_env, graphql, verifier_boutique
    from images import _multipart
    import urllib.request
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, "016bth-kb.myshopify.com")
    g = dict(GALERIES[produit])
    if not g["fiche"]:  # fiche declinee : retrouvee par son handle
        g["fiche"] = graphql(env, "query($h: String!) { productByIdentifier(identifier: {handle: $h}) { id } }",
                             {"h": g["handle"]})["data"]["productByIdentifier"]["id"]
    titre = graphql(env, "query($id: ID!) { product(id: $id) { title } }", {"id": g["fiche"]})["data"]["product"]["title"]
    g["ordre"] = [(f, alt_resolu(a, titre)) for f, a in g["ordre"]]
    lire = lambda: graphql(env, "query($id: ID!) { product(id: $id) { media(first: 50) { nodes { id alt status } } } }",
                           {"id": g["fiche"]})["data"]["product"]["media"]["nodes"]
    avant = lire()
    attendus = [alt for _, alt in g["ordre"]]
    # Un alt de carrousel identique a celui d'une photo fournisseur ferait prendre la photo pour la slide.
    import fiches_peluches
    fournisseur = {a for f in fiches_peluches.FICHES.values() for _, a in f["photos"]}
    collisions = set(attendus) & fournisseur
    if collisions:
        raise SystemExit(f"alt deja porte par une photo fournisseur : {collisions}")
    nouveaux = {}
    for fichier, alt in g["ordre"]:
        deja = next((m for m in avant if m["alt"] == alt), None)
        if deja:
            nouveaux[alt] = deja["id"]
            continue
        cible = graphql(env, """mutation($i: [StagedUploadInput!]!) { stagedUploadsCreate(input: $i) {
          stagedTargets { url resourceUrl parameters { name value } } userErrors { message } } }""",
                        {"i": [{"filename": f"{produit}-{fichier}", "mimeType": "image/png", "resource": "IMAGE",
                                "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]["stagedTargets"][0]
        corps, ctype = _multipart([(p["name"], p["value"]) for p in cible["parameters"]], fichier,
                                  (dossier_de(produit) / fichier).read_bytes(), "image/png")
        urllib.request.urlopen(urllib.request.Request(cible["url"], data=corps, headers={"Content-Type": ctype}), timeout=120).read()
        rep = graphql(env, """mutation($f: [FileCreateInput!]!) { fileCreate(files: $f) { files { id } userErrors { message } } }""",
                      {"f": [{"originalSource": cible["resourceUrl"], "alt": alt, "contentType": "IMAGE"}]})["data"]["fileCreate"]
        if rep["userErrors"]:
            raise SystemExit(f"{fichier} : {rep['userErrors']}")
        fid = rep["files"][0]["id"]
        for _ in range(30):  # le fichier doit etre pret avant d'etre rattache
            st = graphql(env, "query($id: ID!) { node(id: $id) { ... on MediaImage { fileStatus } } }", {"id": fid})["data"]["node"]
            if st and st["fileStatus"] == "READY":
                break
            time.sleep(2)
        rep = graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { files { id } userErrors { message } } }""",
                      {"f": [{"id": fid, "referencesToAdd": [g["fiche"]]}]})["data"]["fileUpdate"]
        if rep["userErrors"]:
            raise SystemExit(f"{fichier} rattachement : {rep['userErrors']}")
        nouveaux[alt] = fid
        print("  rattachee :", fichier, flush=True)
    anciennes = [m["id"] for m in lire() if m["alt"] not in attendus]
    if g.get("garder") == "tout":  # fiche declinee : la photo de variante reste derriere
        anciennes = []
    elif g.get("garder"):  # on ne garde que les photos liees a une variante (clic sur « Panda » = le panda)
        de_variante = {m["id"] for v in graphql(env, """query($id: ID!) { product(id: $id) { variants(first: 100) {
          nodes { media(first: 1) { nodes { id } } } } } }""", {"id": g["fiche"]})["data"]["product"]["variants"]["nodes"]
                       for m in v["media"]["nodes"]}
        print("  gardees apres le carrousel (photos de variantes) :", len([a for a in anciennes if a in de_variante]), flush=True)
        anciennes = [a for a in anciennes if a not in de_variante]
    anciennes += [m["id"] for m in lire() if m["alt"] in FAMILLE and m["id"] not in anciennes]  # une fiche = un produit
    if anciennes:
        rep = graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { files { id } userErrors { message } } }""",
                      {"f": [{"id": i, "referencesToRemove": [g["fiche"]]} for i in anciennes]})["data"]["fileUpdate"]
        if rep["userErrors"]:
            raise SystemExit(f"detachement : {rep['userErrors']}")
        print("  detachees (gardees dans Fichiers) :", len(anciennes), flush=True)
    for _ in range(5):
        graphql(env, """mutation($id: ID!, $m: [MoveInput!]!) { productReorderMedia(id: $id, moves: $m) { mediaUserErrors { message } } }""",
                {"id": g["fiche"], "m": [{"id": nouveaux[a], "newPosition": str(i)} for i, a in enumerate(attendus)]})
        time.sleep(4)
        lu = [m["alt"] for m in lire()]
        if lu[:len(attendus)] == attendus and (g.get("garder") or len(lu) == len(attendus)):
            print("  galerie conforme :", len(lu), "photos", flush=True)
            return
    raise SystemExit(f"ordre lu different de l'ordre attendu : {lu}")


# --- Series des autres peluches (Raji, 20/10 : « continue tous les produits ») --------------------
# Grammaire validee sur le westie : couverture nue, enfant, vie + titre, detail annote, scene nue,
# taille, synthese. Seules les tailles de la fiche se gravent ; vache : taille contradictoire
# (30 cm fiche, 25 cm photo fournisseur), remplacee par une scene du soir.

ENFANT = "vivants/garcon-calin-pexels-27176097.jpg"
PAPA = "cal-emotion-papa.png"  # photo papa et bebe du site : reference de rendu ET des personnes


def _annot(a, b):
    return ("Add exactly two small annotations in the same soft serif, deep blue #3D6A8E, each one a "
            "small dot on the plush joined by a thin straight line to its label, labels about 6% of "
            f"the image height and at least 6% from the edges: \"{a[0]}\" pointing at {a[1]}, and "
            f"\"{b[0]}\" pointing at {b[1]}. Every French accent, nothing else written.")


def _bandeau(x, y):
    return ("Along the bottom edge, on a plain calm zone, engrave four short entries side by side, evenly "
            "spaced, each with a tiny thin line icon above it, deep blue #3D6A8E, same soft serif, about "
            f"5% of the image height: \"Livraison offerte\", \"Retours 14 jours\", \"{x}\", \"{y}\". No "
            "banner, no frame, nothing else written.")


def serie(d):
    """d : locks, decrit, image3, court (nom anglais court), couverture, titres (enfant, vie), vie,
    annotations (2 x (libelle, cible)), nu, taille (scene complete), bandeau (2 entrees), alts."""
    t_enfant, t_vie = d["titres"]
    return {
        "dossier": d["dossier"], "locks": d["locks"], "decrit": d["decrit"], "image3": d["image3"],
        "slides": [
            ("01", "01-couverture.png", "cal-age-3-6.jpg", None,
             d["couverture"] + " Cover photo for an online shop, the product large and sharp, the "
             "bedroom softly blurred behind. No other toy."),
            ("02", "02-enfant.png", "cal-age-1-3.jpg", t_enfant,
             f"A little boy about five years old sits on his bed in this bedroom and {d['calin']}, eyes "
             "closed, a happy peaceful smile, in simple light blue pyjamas. The plush is clearly "
             "visible, its face turned towards the camera. Natural soft morning light, candid family "
             "photo feeling. No other toy.", ENFANT),
            ("03", "03-vie.png", d.get("amb_vie", "cal-chambre.jpg"), t_vie,
             d["vie"] + " Product on the lower two thirds of the image. No other toy."),
            ("04", "04-detail.png", "cal-age-0-12.jpg", None,
             d["detail"] + " Seen from a different angle than a front view, a true close-up. " + _annot(*d["annotations"])),
            ("05", "05-scene.png", "cal-age-3-6.jpg", None, d["nu"] + " No other toy."),
            ("06", "06-taille.png", d.get("amb_taille", "cal-chambre.jpg"), d.get("t_taille"),
             d["taille"] + " No other toy, no decorative figurine."),
            ("07", "07-synthese.png", "cal-chambre.jpg", None,
             d["synthese"] + " On the upper two thirds of the image. " + _bandeau(*d["bandeau"])),
        ],
    }


SERIES = {
    "kawaii-16": dict(
        dossier="kawaii-16", fiche="16100435984715", nom="petite peluche kawaii",
        locks=["kawaii/produit/ours.jpg", "kawaii/produit/famille.jpg", "kawaii/produit/lapin.jpg"],
        decrit=("a small round kawaii plush bear, 16 cm tall: light caramel brown fur with a cream "
                "belly patch, small round ears with cream inside, tiny shiny black bead eyes, a small "
                "brown nose, soft long pile, stubby arms and feet, sitting upright"),
        image3=("Image 3 = the same series of 16 cm plushies in other animals (bear, sheep, penguin, "
                "otter, pig, fox, elephant, rabbit): use it ONLY when the scene asks for several of "
                "them, and keep each one exactly as shown. Image 4 = the cream rabbit of the series."),
        couverture="Six plushies of image 3 sitting together in a tidy row on the fluffy cream rug, "
                   "front view at their eye level, all of them sharp.",
        calin=("holds the small bear plush in both hands against his cheek; it is only 16 cm tall, about "
               "the size of his two hands together and clearly much smaller than his head"),
        titres=("Il ne la quitte plus.", "Toute ronde, toute douce."),
        vie="The bear plush sitting on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the bear plush's face and belly filling the frame, showing its long soft pile.",
        annotations=(("Poil long et doux", "the fur of the head"), ("Petites oreilles rondes", "an ear")),
        nu="The cream rabbit plush of image 4 and the bear plush sitting side by side on a white shelf "
           "next to two picture books with plain covers, soft light.",
        taille="The bear plush sitting on a white bedside table next to a plain white mug for scale. "
               "Draw one thin deep blue #3D6A8E vertical dimension line with small end ticks from the "
               "table to the top of its ears, and engrave the label \"16 cm\" beside it in the same soft "
               "serif, about 7% of the image height. Nothing else written.",
        synthese="Four plushies of image 3 sitting on the cream rug, front view.",
        bandeau=("14 animaux", "16 cm"),
        alts=["Petites peluches kawaii ours, lapin, pingouin, mouton assises sur un tapis",
              "Un petit garçon tient contre sa joue la petite peluche ours kawaii de 16 cm",
              "Petite peluche ours kawaii sur un lit d'enfant",
              "Gros plan sur le poil long et les petites oreilles rondes de la peluche kawaii",
              "Petites peluches lapin et ours kawaii sur une étagère",
              "Petite peluche ours kawaii de 16 cm de haut",
              "Peluches kawaii : livraison offerte, retours 14 jours, 14 animaux, 16 cm"]),

    "chat-couche-25": dict(
        dossier="chat-couche-25", fiche="16100435722571", nom="peluche chat couché",
        locks=["chat-couche/produit/siamois-livre.jpg", "chat-couche/produit/trio.jpg"],
        decrit=("a plush siamese kitten lying flat on its belly, about 25 cm long: cream body, dark "
                "chocolate brown face mask, ears, paws and tail, very big round glossy blue eyes, short "
                "velvety fur, tail curled up"),
        image3=("Image 3 = the same kitten plush in its three versions (calico, siamese, dark grey): "
                "use it ONLY when the scene asks for the three, and keep each one exactly as shown."),
        couverture="The siamese kitten plush lying on the fluffy cream rug, three quarter front view at its eye level.",
        calin="hugs the siamese kitten plush against his cheek with both arms",
        titres=("Le chaton qu'il attendait.", "La sieste a son gardien."),
        vie="The siamese kitten plush lying on a pale blue pillow of a child's bed, afternoon light.",
        detail="Close-up of the kitten plush's face and front paws.",
        annotations=(("Grands yeux brillants", "an eye"), ("Poil tout velouté", "the fur of the back")),
        nu="The three kitten plushies of image 3 lying side by side on a white window seat, soft light.",
        taille="Side view of the siamese kitten plush lying on a white bed. Draw one thin deep blue "
               "#3D6A8E horizontal dimension line with small end ticks from its nose to the end of its "
               "body, and engrave the label \"25 cm\" centred just below the line, same soft serif, about "
               "7% of the image height. Nothing else written.",
        synthese="The three kitten plushies of image 3 lying on the cream rug.",
        bandeau=("3 chatons", "25 cm"),
        alts=["Peluche chat siamois couché sur un tapis crème", "Un petit garçon serre la peluche chat siamois contre sa joue",
              "Peluche chat siamois couché sur un oreiller bleu", "Gros plan sur les grands yeux bleus de la peluche chat",
              "Trois peluches chat couché côte à côte sur une banquette de fenêtre", "Peluche chat couché de 25 cm de long",
              "Peluches chat couché : livraison offerte, retours 14 jours, 3 chatons, 25 cm"]),

    "lapin-grognon": dict(
        dossier="lapin-grognon", fiche="16100435820875", nom="peluche lapin grognon",
        locks=["lapin-grognon/produit/face-lunettes.jpg", "lapin-grognon/produit/corps-entier.jpg"],
        decrit=("a plush rabbit with a grumpy face: frowning embroidered brows, half closed sulky eyes, "
                "a small brown nose and a downturned mouth, very long floppy ears, curly beige fur with a "
                "white curly muzzle and belly, sitting. It wears NO glasses, NO sunglasses and NO "
                "accessory: the glasses in the attached photos are not part of the product"),
        image3="Image 3 = the same rabbit seen in full, for its body and ear shape only; ignore the motorbike, the glasses and any logo.",
        couverture="The grumpy rabbit plush sitting on the fluffy cream rug, front view, its long ears falling on the rug.",
        calin="hugs the grumpy rabbit plush tightly against his cheek, laughing",
        titres=("Il boude, mais il adore ça.", "Grognon, mais si câlin."),
        vie="The grumpy rabbit plush sitting on a child's bed among pale blue pillows, morning light.",
        detail="Close-up of the grumpy rabbit plush's face.",
        annotations=(("Sourcils froncés", "a frowning brow"), ("Poil tout bouclé", "the curly fur of the head")),
        nu="The grumpy rabbit plush sitting in a small white armchair next to a window, soft light.",
        taille="The grumpy rabbit plush sitting on a white bed, front view, plenty of calm space around.",
        t_taille="En 30 cm ou 38 cm.",
        synthese="The grumpy rabbit plush sitting on the cream rug, front view.",
        bandeau=("Poil bouclé", "30 ou 38 cm"),
        alts=["Peluche lapin grognon beige assise sur un tapis", "Un petit garçon rit en serrant la peluche lapin grognon",
              "Peluche lapin grognon sur un lit d'enfant", "Gros plan sur les sourcils froncés du lapin grognon",
              "Peluche lapin grognon dans un petit fauteuil", "Peluche lapin grognon, en 30 cm ou 38 cm",
              "Peluche lapin grognon : livraison offerte, retours 14 jours, poil bouclé, 30 ou 38 cm"]),

    "chat-noir-rond": dict(
        dossier="chat-noir-rond", fiche="16100435853643", nom="peluche chat noir tout rond",
        locks=["chat-noir/produit/noir-grand.jpg", "chat-noir/produit/paire.jpg", "chat-noir/produit/petit-sur-grand.jpg"],
        decrit=("a round black cat plush shaped like a soft ball: short velvety jet black fabric, two big "
                "round eyes embroidered as golden yellow rings, tiny embroidered whiskers, small pointed "
                "black ears, a small upright tail"),
        image3=("Image 3 = the same cat with violet ears next to the black one: use the violet ear "
                "version ONLY when the scene asks for it. Image 4 = the small 9 cm size sitting on a big one."),
        couverture="The round black cat plush sitting on the fluffy cream rug, front view at its eye level.",
        calin="hugs the round black cat plush against his cheek with both arms",
        titres=("Une boule de douceur.", "Ses yeux dorés font fondre."),
        vie="The round black cat plush sitting on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the round black cat plush's face.",
        annotations=(("Grands yeux dorés", "an eye"), ("Tout rond, tout doux", "its round body")),
        nu="The black cat plush and the violet eared one of image 3 sitting side by side on a white shelf, soft light.",
        taille="Three round black cat plushies in three sizes standing in a row on a white bed, small, "
               "medium and large like image 4, with the label \"9 cm\" under the small one, \"15 cm\" under "
               "the medium one and \"25 cm\" under the large one, same soft serif, deep blue #3D6A8E, "
               "about 6% of the image height. Nothing else written.",
        synthese="The black cat plush and the violet eared one of image 3 sitting on the cream rug.",
        bandeau=("Oreilles au choix", "9 à 25 cm"),
        alts=["Peluche chat noir tout rond assise sur un tapis", "Un petit garçon serre la peluche chat noir tout rond",
              "Peluche chat noir tout rond sur un lit d'enfant", "Gros plan sur les grands yeux dorés de la peluche chat noir",
              "Peluches chat noir, oreilles noires et oreilles violettes", "Peluche chat noir tout rond en 9, 15 et 25 cm",
              "Peluche chat noir : livraison offerte, retours 14 jours, oreilles au choix, 9 à 25 cm"]),

    "phoque-40": dict(
        dossier="phoque-40", fiche="16100435886411", nom="peluche phoque",
        locks=["phoque/produit/bleu-tenu.jpg", "phoque/produit/trio.jpg"],
        decrit=("a very round plush seal, 40 cm, shaped like a soft cushion: light sky blue long fluffy "
                "fur with small dark blue spots on the back, white fluffy belly, closed sleepy eyes drawn "
                "as two small curved lines, a soft grey blue muzzle, tiny flippers"),
        image3=("Image 3 = the same seal in its three colours (white, blue spotted, chocolate brown) "
                "sleeping together: use it ONLY when the scene asks for the three. Ignore the hands in image 2."),
        couverture="The three seal plushies of image 3 sleeping piled together on the fluffy cream rug.",
        calin="hugs the blue seal plush like a big pillow, his cheek resting on it",
        titres=("Son oreiller préféré.", "Il dort déjà."),
        vie="The blue seal plush lying on a child's bed against a pillow, eyes closed, soft afternoon light.",
        detail="Close-up of the blue seal plush's sleeping face and fur.",
        annotations=(("Petits yeux endormis", "a closed eye"), ("Poil long et duveteux", "the fluffy fur")),
        nu="The blue seal plush lying on a pale blue knitted blanket in a reading nook, soft light.",
        taille="Side view of the blue seal plush lying on a white bed. Draw one thin deep blue #3D6A8E "
               "horizontal dimension line with small end ticks from the tip of its muzzle to the end of "
               "its body, and engrave the label \"40 cm\" centred just below the line, same soft serif, "
               "about 7% of the image height. Nothing else written.",
        synthese="The three seal plushies of image 3 lying side by side on the cream rug.",
        bandeau=("3 coloris", "40 cm"),
        alts=["Trois peluches phoque endormies sur un tapis crème", "Un petit garçon pose sa joue sur la peluche phoque bleue",
              "Peluche phoque bleue endormie sur un lit d'enfant", "Gros plan sur les yeux endormis de la peluche phoque",
              "Peluche phoque bleue sur un plaid tricoté", "Peluche phoque de 40 cm",
              "Peluches phoque : livraison offerte, retours 14 jours, 3 coloris, 40 cm"]),

    "highland-25": dict(
        dossier="highland-25", fiche="16100436050251", nom="peluche vache highland",
        locks=["highland/produit/roux-face.jpg", "highland/produit/roux-dos.jpg"],
        decrit=("a plush highland cow sitting, 25 cm tall: long shaggy ginger fur, a long fringe falling "
                "over the eyes, short curved horns cream with dark tips, a soft light brown muzzle, "
                "light brown hooves"),
        image3="Image 3 = the same cow seen from the back, for its shape only.",
        couverture="The highland cow plush sitting on the fluffy cream rug, front view at its eye level.",
        calin="hugs the highland cow plush against his cheek with both arms",
        titres=("Sa petite vache adorée.", "Un petit bout d'Écosse."),
        vie="The highland cow plush sitting on a white shelf above a child's bed, morning light.",
        detail="Close-up of the highland cow plush's head.",
        annotations=(("Longue frange", "the fringe"), ("Petites cornes douces", "a horn")),
        nu="The highland cow plush sitting on a pale blue knitted blanket on a window seat, soft light.",
        taille="The highland cow plush sitting on a white bedside table, front view. Draw one thin deep "
               "blue #3D6A8E vertical dimension line with small end ticks from the table to the top of its "
               "horns, and engrave the label \"25 cm\" beside it, same soft serif, about 7% of the image "
               "height. Nothing else written.",
        synthese="The highland cow plush sitting on the cream rug, front view.",
        bandeau=("3 coloris", "25 cm"),
        alts=["Peluche vache highland rousse assise sur un tapis", "Un petit garçon serre la peluche vache highland",
              "Peluche vache highland sur une étagère de chambre d'enfant", "Gros plan sur la frange et les cornes de la vache highland",
              "Peluche vache highland sur un plaid bleu", "Peluche vache highland de 25 cm de haut",
              "Peluche vache highland : livraison offerte, retours 14 jours, 3 coloris, 25 cm"]),

    "vache-30": dict(
        dossier="vache-30", fiche="16100436083019", nom="peluche vache",
        locks=["vache/produit/noire-face.jpg", "vache/produit/noire-herbe.jpg"],
        decrit=("a plush cow sitting: white shaggy fur with black patches, black ears, black shaggy hooves, "
                "a big light brown muzzle with a wide embroidered smile and two nostrils, small cream horns, "
                "tiny black bead eyes"),
        image3="Image 3 = the same cow in another setting, for its shape only; ignore the garden.",
        couverture="The cow plush sitting on the fluffy cream rug, front view at its eye level.",
        calin="hugs the cow plush against his cheek with both arms, laughing",
        titres=("Son sourire est contagieux.", "La bonne humeur en peluche."),
        vie="The cow plush sitting on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the cow plush's smiling face.",
        annotations=(("Grand sourire brodé", "the smile"), ("Sabots tout moelleux", "a hoof")),
        nu="The cow plush sitting on a white window seat with a pale blue cushion, soft light.",
        amb_taille="cal-hero.jpg",
        taille="Evening in the bedroom: the cow plush sitting on the pillow of a child's bed, warm light "
               "from a small cloud-shaped night light, the window deep blue outside.",
        t_taille="Douce nuit, petite vache.",
        synthese="The cow plush sitting on the cream rug, front view.",
        bandeau=("4 coloris", "Sourire brodé"),
        alts=["Peluche vache noire et blanche assise sur un tapis", "Un petit garçon rit en serrant la peluche vache",
              "Peluche vache sur un lit d'enfant", "Gros plan sur le grand sourire brodé de la peluche vache",
              "Peluche vache assise près d'une fenêtre", "Peluche vache sur l'oreiller, le soir",
              "Peluche vache : livraison offerte, retours 14 jours, 4 coloris, sourire brodé"]),

    "requin": dict(
        dossier="requin", fiche="16100436115787", nom="grande peluche requin",
        locks=["requin/produit/requin-profil.jpg", "requin/produit/detail-dents.jpg"],
        decrit=("a long plush shark: slate blue back, white belly, a pink mouth with a row of small white "
                "fabric teeth, small black eyes, big dorsal fin, side fins and tail fin, soft and floppy"),
        image3="Image 3 = details of the same shark (teeth, fabric): for its details only; ignore every word and circle in it.",
        couverture="The shark plush lying on the fluffy cream rug, three quarter side view at its eye level, the whole shark in frame.",
        calin="hugs the shark plush along his body like a bolster, his cheek on its head",
        titres=("Le plus gentil des requins.", "Prêt pour l'aventure."),
        vie="The shark plush lying across a child's bed, its head on the pillow, morning light.",
        detail="Close-up of the shark plush's open mouth and eye.",
        annotations=(("Dents en tissu", "the teeth"), ("Ventre blanc moelleux", "the white belly")),
        nu="The shark plush peeking out of a white play tent onto the cream rug, soft light.",
        taille="Side view of the shark plush lying full length on a white bed, plenty of calm space above it.",
        t_taille="En 40 cm ou 58 cm.",
        synthese="The shark plush lying on the cream rug, side view.",
        bandeau=("Seul ou par 2", "40 ou 58 cm"),
        alts=["Grande peluche requin bleu allongée sur un tapis", "Un petit garçon serre la peluche requin comme un traversin",
              "Peluche requin sur un lit d'enfant, la tête sur l'oreiller", "Gros plan sur les dents en tissu de la peluche requin",
              "Peluche requin qui sort d'une tente de jeu", "Peluche requin, en 40 cm ou 58 cm",
              "Peluche requin : livraison offerte, retours 14 jours, seul ou par 2, 40 ou 58 cm"]),

    "loup-17": dict(
        dossier="loup-17", fiche="16100436181323", nom="peluche loup gris",
        locks=["loup/produit/loup-face.jpg", "loup/produit/loup-assis.jpg"],
        decrit=("a small plush wolf sitting, 17 cm: curly grey and white fur, white muzzle and chest, a "
                "big brown nose, small brown bead eyes with a gentle look, pointed grey ears, big white "
                "paws with stitched pads"),
        image3="Image 3 = the same wolf indoors, for its shape only.",
        couverture="The wolf plush sitting on the fluffy cream rug, front view at its eye level.",
        calin=("holds the small wolf plush in both hands against his cheek; it is only 17 cm tall, about "
               "the size of his two hands together and clearly smaller than his head"),
        titres=("Le gentil loup du soir.", "Il veille sur l'oreiller."),
        vie="The wolf plush sitting on the pillow of a child's bed, soft evening light from a cloud night light.",
        amb_vie="cal-hero.jpg",
        detail="Close-up of the wolf plush's face and paws.",
        annotations=(("Poil frisé", "the curly fur of the head"), ("Grosses pattes douces", "a paw")),
        nu="The wolf plush sitting on an open picture book with plain pages on the cream rug, soft light.",
        taille="The wolf plush sitting on a white bedside table next to a plain white mug for scale. Draw "
               "one thin deep blue #3D6A8E vertical dimension line with small end ticks from the table to "
               "the tip of its ears, and engrave the label \"17 cm\" beside it, same soft serif, about 7% "
               "of the image height. Nothing else written.",
        synthese="The wolf plush sitting on the cream rug, front view.",
        bandeau=("Poil frisé", "17 cm"),
        alts=["Peluche loup gris assise sur un tapis", "Un petit garçon tient la peluche loup contre sa joue",
              "Peluche loup gris sur l'oreiller, le soir", "Gros plan sur le poil frisé de la peluche loup",
              "Peluche loup gris assise sur un livre ouvert", "Peluche loup gris de 17 cm de haut",
              "Peluche loup : livraison offerte, retours 14 jours, poil frisé, 17 cm"]),

    "dinosaure": dict(
        dossier="dinosaure", fiche="16100436312395", nom="peluche dinosaure T-rex",
        locks=["dinosaure/produit/vert-profil.jpg", "dinosaure/produit/paire.jpg"],
        decrit=("a plush T-rex dinosaur standing on its two legs: bright green fabric with darker green "
                "stripes on the back, big head with a wide smile full of small white fabric teeth, round "
                "eyes with red brown irises, small arms, long tail"),
        image3="Image 3 = the same T-rex in green and in dark grey: use the grey one ONLY when the scene asks for it.",
        couverture="The green T-rex plush standing on the fluffy cream rug, three quarter side view, the whole dinosaur in frame.",
        calin=("hugs the green T-rex plush around its neck, laughing. In the engraved line, the word "
               "\"rêve\" carries ONE single circumflex accent on the e, nothing else on that letter"),
        titres=("Le rêve des fans de dinos.", "Un T-rex tout tendre."),
        vie="The green T-rex plush standing at the foot of a child's bed as if guarding the room, morning light.",
        detail="Close-up of the T-rex plush's smiling head.",
        annotations=(("Dents en tissu", "the teeth"), ("Ventre tout moelleux", "the belly")),
        nu="The green and the grey T-rex plushies of image 3 standing face to face on the cream rug, soft light.",
        taille="A big green T-rex plush standing next to a child's bed, almost as tall as the mattress, plenty of calm space above.",
        t_taille="De 40 cm à 100 cm.",
        synthese="The green and the grey T-rex plushies of image 3 standing on the cream rug.",
        bandeau=("Vert ou gris", "40 à 100 cm"),
        alts=["Peluche dinosaure T-rex vert sur un tapis", "Un petit garçon rit en serrant la peluche T-rex",
              "Peluche T-rex au pied d'un lit d'enfant", "Gros plan sur les dents en tissu du T-rex",
              "Peluches T-rex vert et gris face à face", "Grande peluche T-rex, de 40 cm à 100 cm",
              "Peluche T-rex : livraison offerte, retours 14 jours, vert ou gris, 40 à 100 cm"]),

    "allongee-35": dict(
        dossier="allongee-35", fiche="16100436377931", nom="peluche allongée",
        locks=["allongee/produit/lion.jpg", "allongee/produit/famille.jpg"],
        decrit=("a floppy plush lion lying flat on its belly, 35 cm long: golden brown silky fur, a big "
                "darker brown mane, a cream white muzzle with a dark brown nose, small brown bead eyes, "
                "front paws stretched forward, a tail with a tuft"),
        image3=("Image 3 = the same floppy lying series (lion, elephant, rabbit, pig, cow) piled together: "
                "use it ONLY when the scene asks for several of them; ignore the word \"hello\" and the heart."),
        couverture="The five floppy plushies of image 3 lying piled together on the fluffy cream rug.",
        calin="lies on his bed hugging the floppy lion plush against his cheek",
        titres=("Le câlin qui s'étire.", "Prête pour la sieste."),
        vie="The floppy lion plush lying stretched out on a child's bed, its chin on the duvet, afternoon light.",
        detail="Close-up of the floppy lion plush's face and mane.",
        annotations=(("Belle crinière douce", "the mane"), ("Corps tout mou", "the floppy body")),
        nu="The floppy lion plush lying on a pale blue knitted blanket on a window seat, soft light.",
        taille="Side view of the floppy lion plush lying on a white bed. Draw one thin deep blue #3D6A8E "
               "horizontal dimension line with small end ticks from its nose to the end of its body, and "
               "engrave the label \"35 cm\" centred just below the line, same soft serif, about 7% of the "
               "image height. Nothing else written.",
        synthese="The five floppy plushies of image 3 lying side by side on the cream rug.",
        bandeau=("5 animaux", "35 cm"),
        alts=["Cinq peluches allongées réunies sur un tapis", "Un petit garçon serre la peluche lion allongée",
              "Peluche lion allongée sur un lit d'enfant", "Gros plan sur la crinière de la peluche lion",
              "Peluche lion allongée sur un plaid bleu", "Peluche allongée de 35 cm de long",
              "Peluches allongées : livraison offerte, retours 14 jours, 5 animaux, 35 cm"]),
}

# --- Une fiche = un seul produit a l'image (22/10) ------------------------------------------------
# Les slides de groupe (plusieurs animaux ou coloris) laissaient croire a un lot sur une fiche qui vend
# une seule peluche. La fiche vedette les remplace par une version solo (alt neuf, sinon publier()
# reprendrait l'ancienne image) ; les fiches declinees les detachent. Fichiers d'origine : assets/_famille/.
SOLO = {
    "kawaii-16": dict(
        couverture="The bear plush sitting alone on the fluffy cream rug, front view at its eye level.",
        nu="The bear plush sitting on a white shelf next to two picture books with plain covers, soft light.",
        synthese="The bear plush sitting on the cream rug, front view.", bandeau=("Poil long et doux", "16 cm"),
        alts={0: "Petite peluche ours kawaii assise sur un tapis crème",
              4: "Petite peluche ours kawaii sur une étagère, à côté de livres",
              6: "Peluche ours kawaii : livraison offerte, retours 14 jours, poil long et doux, 16 cm"}),
    "chat-couche-25": dict(
        nu="The siamese kitten plush lying on a white window seat with a pale blue cushion, soft light.",
        synthese="The siamese kitten plush lying on the cream rug, three quarter front view.",
        bandeau=("Grands yeux bleus", "25 cm"),
        alts={4: "Peluche chat siamois couché sur une banquette de fenêtre",
              6: "Peluche chat siamois couché : livraison offerte, retours 14 jours, grands yeux bleus, 25 cm"}),
    "chat-noir-rond": dict(
        nu="The round black cat plush sitting on a white shelf next to two picture books with plain covers, soft light.",
        synthese="The round black cat plush sitting on the cream rug, front view.", bandeau=("Yeux dorés brodés", "9 à 25 cm"),
        alts={4: "Peluche chat noir tout rond sur une étagère",
              6: "Peluche chat noir : livraison offerte, retours 14 jours, yeux dorés brodés, 9 à 25 cm"}),
    "phoque-40": dict(
        couverture="The blue seal plush lying alone on the fluffy cream rug, front view at its eye level, eyes closed.",
        synthese="The blue seal plush lying on the cream rug, front view.", bandeau=("Poil duveteux", "40 cm"),
        alts={0: "Peluche phoque bleue endormie sur un tapis crème",
              6: "Peluche phoque bleue : livraison offerte, retours 14 jours, poil duveteux, 40 cm"}),
    "dinosaure": dict(
        nu="The green T-rex plush standing on the cream rug next to a white play tent, soft light.",
        synthese="The green T-rex plush standing on the cream rug, three quarter side view.",
        bandeau=("Dents en tissu", "40 à 100 cm"),
        alts={4: "Peluche T-rex vert devant une tente de jeu",
              6: "Peluche T-rex vert : livraison offerte, retours 14 jours, dents en tissu, 40 à 100 cm"}),
    "allongee-35": dict(
        couverture="The floppy lion plush lying alone on the fluffy cream rug, front view at its eye level.",
        synthese="The floppy lion plush lying on the cream rug, front view.", bandeau=("Toute molle", "35 cm"),
        alts={0: "Peluche lion allongée sur un tapis crème",
              6: "Peluche lion allongée : livraison offerte, retours 14 jours, toute molle, 35 cm"}),
    "highland-25": dict(bandeau=("Longue frange", "25 cm"),
                        alts={6: "Peluche vache highland rousse : livraison offerte, retours 14 jours, longue frange, 25 cm"}),
    "vache-30": dict(bandeau=("Sourire brodé", "Sabots moelleux"),
                     alts={6: "Peluche vache noire et blanche : livraison offerte, retours 14 jours, sourire brodé, sabots moelleux"}),
}
# alts des slides de groupe d'origine + photo fournisseur ou le siamois pose avec le chat gris
FAMILLE = {SERIES[f]["alts"][i] for f, s in SOLO.items() for i in s["alts"]} | {"Peluches chat siamois et chat gris côte à côte"}
for _f, _s in SOLO.items():
    _base = SERIES[_f]
    _alts = list(_base["alts"])
    for _i, _a in _s["alts"].items():
        _alts[_i] = _a
    SERIES[_f] = dict(_base, **{k: v for k, v in _s.items() if k != "alts"}, alts=_alts)

for _cle, _d in SERIES.items():
    PRODUITS[_cle] = serie(_d)
    _sl = PRODUITS[_cle]["slides"]
    GALERIES[_cle] = {"fiche": "gid://shopify/Product/" + _d["fiche"], "garder": _cle not in ("lapin-grognon", "loup-17"),
                      "ordre": [(s[1], a) for s, a in zip(_sl, _d["alts"])]}


# --- Declinaisons (21/10) : une couleur = une fiche, chacune son carrousel a sa couleur ----------------
# 5 slides par fiche (couverture, enfant, vie, detail, taille) ; les slides « famille » deja publiees
# restent derriere. Chaque valeur : nom anglais, description fidele (photo de variante = verrou), et
# l'annotation 2 propre a l'animal quand celle de la famille ne colle pas.
KAWAII = "a small round kawaii plush {}, 16 cm tall, soft long pile, tiny shiny black bead eyes, stubby arms and feet, sitting upright"
ALLONGEE = "a floppy plush {} lying flat on its belly, 35 cm long, silky fur, front paws stretched forward"
DECLI = {
    "kawaii-16": dict(heros="bear", refs="kawaii", valeurs={
        "Éléphant": ("elephant", KAWAII.format("elephant: soft blue grey fur, big round ears with cream inside, a short trunk, pink cheeks"), ("Petite trompe toute douce", "the trunk")),
        "Lapin": ("rabbit", KAWAII.format("rabbit: cream white fur, very long floppy ears, a tiny pink nose, pink cheeks"), ("Longues oreilles douces", "an ear")),
        "Pingouin": ("penguin", KAWAII.format("penguin: grey fur with a cream white face and belly, a small yellow beak, yellow feet, pink cheeks"), ("Petit bec tout doux", "the beak")),
        "Panda": ("panda", KAWAII.format("panda: white fur, black round ears, black eye patches, black arms and legs, pink cheeks"), ("Petites oreilles rondes", "an ear")),
        "Loutre": ("otter", KAWAII.format("otter: chocolate brown fur, cream face and belly, small dark brown round ears and feet, a brown nose, pink cheeks"), ("Petites oreilles rondes", "an ear")),
        "Tigre": ("tiger cub", KAWAII.format("tiger cub: rust orange fur with darker stripes on the forehead, cream face and belly, small pointed ears, pink cheeks"), ("Petites rayures douces", "the stripes of the forehead")),
        "Mouton": ("sheep", KAWAII.format("sheep: white fleece hood with small brown curled horns, a cream face, pink cheeks"), ("Petites cornes douces", "a horn")),
        "Cochon": ("pig", KAWAII.format("pig: soft pink fur, a round pink snout, small folded ears, pink cheeks"), ("Petit groin tout rose", "the snout")),
        "Chien": ("puppy", KAWAII.format("white puppy: white fur, pointed ears pink inside, a big black nose, pink cheeks"), ("Grosse truffe noire", "the nose")),
        "Renard": ("fox", KAWAII.format("fox: orange fur, big pointed ears white inside, a white face and belly, a small brown nose, pink cheeks"), ("Grandes oreilles pointues", "an ear")),
        "Panda roux": ("red panda", KAWAII.format("red panda: rust red head with white face markings and white ear edges, dark brown body, arms and legs, pink cheeks"), ("Petites oreilles blanches", "an ear")),
        "Poussin": ("chick", KAWAII.format("chick: soft yellow fur, a small orange beak, orange feet, pink cheeks"), ("Petit bec tout doux", "the beak")),
        "Chat": ("cat", KAWAII.format("cat: cream fur with a dark brown face mask, dark brown ears and paws, round turquoise eyes"), ("Petites oreilles pointues", "an ear")),
    }),
    "chat-couche-25": dict(heros="siamese kitten", refs="chat-couche", valeurs={
        "Tricolore": ("calico kitten", "a plush calico kitten lying flat on its belly, about 25 cm long: white body with orange and black patches on the head and back, very big round glossy amber eyes, short velvety fur, tail curled up", None),
        "Gris": ("dark grey kitten", "a plush dark grey kitten lying flat on its belly, about 25 cm long: charcoal grey velvety fur all over, very big round glossy amber eyes, tail curled up", None),
    }),
    "chat-noir-rond": dict(heros="round black cat plush", refs="chat-noir", valeurs={
        "Violettes": ("round black cat plush with violet ears", "a round black cat plush shaped like a soft ball: short velvety jet black fabric, two big round eyes embroidered as golden yellow rings, tiny embroidered whiskers, small pointed ears lined in bright VIOLET fabric, a small upright tail", None),
    }),
    "phoque-40": dict(heros="blue seal", refs="phoque", valeurs={
        "Brun": ("chocolate brown seal", "a very round plush seal, 40 cm, shaped like a soft cushion: chocolate brown long fluffy fur on the back and head, cream white muzzle and belly, closed sleepy eyes drawn as two small curved lines, a small dark nose, tiny flippers (the brown one of image 2)", None),
        "Blanc": ("white seal", "a very round plush seal, 40 cm, shaped like a soft cushion: snow white long fluffy fur all over, closed sleepy eyes drawn as two small curved lines, a big black nose, tiny flippers (the white one of image 2)", None),
    }),
    "highland-25": dict(heros="highland cow", refs="highland", valeurs={
        "Noir": ("black highland cow", "a plush highland cow sitting, 25 cm tall: long shaggy jet black fur, a long fringe falling over the eyes, short curved horns cream with dark tips, a black muzzle", None),
        "Blanc": ("white highland cow", "a plush highland cow sitting, 25 cm tall: long shaggy snow white fur, a long fringe falling over the eyes, short curved cream horns, a light grey muzzle", None),
    }),
    "vache-30": dict(heros="cow", refs="vache", valeurs={
        "Rose": ("pink cow", "a plush cow sitting: white shaggy fur with soft pink patches, pink ears, pink shaggy hooves, a big cream muzzle with a wide embroidered smile, small cream horns, tiny black bead eyes", None),
        "Bleu": ("blue cow", "a plush cow sitting: white shaggy fur with sky blue patches, blue ears, blue shaggy hooves, a big cream muzzle with a wide embroidered smile, small cream horns, tiny black bead eyes", None),
        "Violet": ("purple cow", "a plush cow sitting: white shaggy fur with lilac purple patches, purple ears, purple shaggy hooves, a big light brown muzzle with a wide embroidered smile, small cream horns, tiny black bead eyes", None),
    }),
    "dinosaure": dict(heros="green T-rex", refs="dinosaure", valeurs={
        "Gris": ("dark grey T-rex", "a plush T-rex dinosaur standing on its two legs: dark charcoal grey fabric with slightly darker stripes on the back, big head with a wide smile full of small white fabric teeth, round eyes with red brown irises, small arms, long tail", None),
    }),
    "allongee-35": dict(heros="lion", refs="allongee", valeurs={
        "Lapin": ("rabbit", ALLONGEE.format("rabbit: cream silky fur, long floppy ears, a small pink nose, a white tail tuft"), ("Longues oreilles tombantes", "an ear")),
        "Cochon": ("pig", ALLONGEE.format("pig: soft pink silky fur, a round pink snout, small floppy ears"), ("Petit groin tout rose", "the snout")),
        "Éléphant": ("elephant", ALLONGEE.format("elephant: soft taupe grey silky fur, big floppy ears, a long soft trunk"), ("Trompe toute douce", "the trunk")),
        "Vache": ("cow", ALLONGEE.format("cow: white silky fur with black patches, black ears, a pink snout, small cream horns"), ("Petites cornes douces", "a horn")),
    }),
}
GARDEES = ("01", "02", "03", "04", "06")


def _declinaison(fam, valeur, en, decrit, annot2):
    import fiches_couleurs as fc
    base = dict(SERIES[fam])
    heros = DECLI[fam]["heros"]
    remplace = lambda t: t.replace(heros, en).replace("face and mane", "face")
    photo = REFS / DECLI[fam]["refs"] / "produit" / f"{fc.slug(valeur)}.jpg"
    famille = base["locks"][1] if fam != "kawaii-16" else "kawaii/produit/famille.jpg"
    base.update(
        dossier=f"{fam}-{fc.slug(valeur)}",
        locks=([str(photo.relative_to(REFS))] if photo.exists() else []) + [famille],
        decrit=decrit,
        image3=("Image 3 = the whole family of this product in its other versions, for reference only: never "
                "show another version than the one of image 2 unless the scene asks for several."),
        couverture=remplace(base["couverture"]) if fam not in ("kawaii-16", "phoque-40", "allongee-35")
        else f"The {en} plush alone on the fluffy cream rug, front view at its eye level.",
        calin=remplace(base["calin"]), vie=remplace(base["vie"]), detail=remplace(base["detail"]),
        taille=remplace(base["taille"]),
        # la 1re annotation de la famille allongee est la criniere du lion : fausse sur les autres animaux
        annotations=((base["annotations"][1] if fam == "allongee-35" else base["annotations"][0]), annot2)
        if annot2 else base["annotations"],
    )
    if not photo.exists():  # pas de photo de variante (retiree au tri) : la famille est le seul verrou
        base["image3"] = ""
    return base


def _alts(titre, vache_soir=False):
    b = titre.split(",")[0]
    return [f"{b} dans une chambre d'enfant", f"Un petit garçon serre contre lui la {b[0].lower() + b[1:]}",
            f"{b} sur un lit d'enfant", f"Gros plan sur la {b[0].lower() + b[1:]}",
            f"{b} sur l'oreiller, le soir" if vache_soir else f"{b}, à sa taille réelle"]


def _poser_declinaisons():
    import fiches_couleurs as fc
    for fam, conf in DECLI.items():
        for valeur, (en, decrit, annot2) in conf["valeurs"].items():
            d = _declinaison(fam, valeur, en, decrit, annot2)
            cle = d["dossier"]
            serie_ = serie(d)
            serie_["slides"] = [s for s in serie_["slides"] if s[0] in GARDEES]
            if not d["image3"]:
                serie_["image3"] = None
            PRODUITS[cle] = serie_
            f = fc.fiche(fam, valeur)
            GALERIES[cle] = {"fiche": None, "handle": f["handle"], "garder": "tout",
                             "ordre": list(zip([s[1] for s in serie_["slides"]], _alts(f["titre"], fam == "vache-30")))}


_poser_declinaisons()


# --- Series bebe (23/10) : doudous plats et textiles. Jamais dans un lit, un berceau ou la nuit
# (recommandation couchage) ; la scene a personnes est un pere et son bebe, sur le tapis, d'apres
# la photo papa du site.

def serie_bebe(d):
    """d : dossier, locks, decrit, image3, couverture, papa, titres (papa, vie), vie, detail,
    annotations, nu, taille, synthese, bandeau."""
    t_papa, t_vie = d["titres"]
    return {
        "dossier": d["dossier"], "locks": d["locks"], "decrit": d["decrit"], "image3": d["image3"],
        "slides": [
            ("01", "01-couverture.png", "cal-age-0-12.jpg", None,
             d["couverture"] + " Cover photo for an online shop, the product large and sharp, the room "
             "softly blurred behind. No toy other than the product."),
            ("02", "02-papa.png", PAPA, t_papa,
             "The father sits cross-legged on the fluffy cream rug, his baby boy on his lap, both smiling, "
             "awake, in daylight. " + d["papa"] + " The product is clearly visible. Candid family photo feeling."),
            ("03", "03-vie.png", "cal-chambre.jpg", t_vie, d["vie"] + " Product on the lower two thirds of the image."),
            ("04", "04-detail.png", "cal-age-0-12.jpg", None,
             d["detail"] + " The product lies flat on the fluffy cream rug, on the floor of the room. A true "
             "close-up, seen from an angle. " + _annot(*d["annotations"])),
            ("05", "05-scene.png", "cal-age-1-3.jpg", None, d["nu"] + " No toy other than the product."),
            ("06", "06-taille.png", "cal-chambre.jpg", None, d["taille"] + " Nothing else in front of it."),
            ("07", "07-synthese.png", "cal-chambre.jpg", None,
             d["synthese"] + " On the upper two thirds of the image. " + _bandeau(*d["bandeau"])),
        ],
    }


def _cote(sens, de, a, label):
    return (f"Draw one thin deep blue #3D6A8E {sens} dimension line with small end ticks from {de} to {a}, "
            f"and engrave the label \"{label}\" beside it in the same soft serif, about 7% of the image height. "
            "Nothing else written.")


SERIES_BEBE = {
    "doudou-plat-lapin": dict(
        dossier="doudou-plat-lapin", fiche="16108589449547",
        locks=["doudou-plat-lapin/produit/tete.jpg", "doudou-plat-lapin/produit/famille.jpg"],
        decrit=("a flat baby comforter: a 30 x 30 cm square of soft crinkled cream double cotton gauze printed "
                "with small brown teddy bear heads, each of the four corners tied in a small knot, and at one "
                "corner a small stuffed rabbit head in the same gauze, with two long upright ears, tiny "
                "embroidered black eyes and whiskers and a brown printed nose patch"),
        image3=("Image 3 = the same comforter in its other prints (flowers, rainbows, leopard, bears): use it "
                "ONLY when the scene asks for several prints, and keep each print exactly as shown."),
        couverture="The comforter lying flat on the fluffy cream rug, its rabbit head at the top, seen from slightly above.",
        papa="The baby holds the comforter by one of its knotted corners against his cheek, the rabbit head visible.",
        titres=("Le premier doudou de bébé.", "Il le suit partout."),
        vie="The comforter peeking out of an open cream canvas changing bag placed on a light oak bench, daylight.",
        detail="Close-up of the rabbit head and one knotted corner of the comforter, showing the crinkled gauze.",
        annotations=(("Gaze de coton", "the gauze"), ("Coins noués", "a knotted corner")),
        nu="Five comforters of image 3 in different prints, neatly fanned out on a white wooden shelf, soft light. No people in frame.",
        taille="The comforter lying flat on a white table, seen from above. " + _cote("horizontal", "its left edge", "its right edge", "30 cm"),
        synthese="Four comforters of image 3 in different prints lying side by side on the cream rug, seen from above.",
        bandeau=("11 imprimés", "30 x 30 cm"),
        alts=["Doudou plat lapin en gaze de coton imprimé têtes d'ours, posé sur un tapis crème",
              "Un papa assis sur le tapis tient son bébé, qui serre le doudou plat lapin contre sa joue",
              "Doudou plat lapin qui dépasse d'un sac à langer",
              "Gros plan sur la tête de lapin et un coin noué du doudou plat en gaze",
              "Doudous plats lapin en cinq imprimés sur une étagère",
              "Doudou plat lapin à plat, 30 cm de côté",
              "Doudous plats lapin : livraison offerte, retours 14 jours, 11 imprimés, 30 x 30 cm"]),

    "doudou-oie-prenom": dict(
        dossier="doudou-oie-prenom", fiche="16108597018955",
        locks=["doudou-oie-prenom/produit/creme.jpg", "doudou-oie-prenom/produit/brode.jpg"],
        decrit=("a flat baby comforter shaped like a goose: a large triangle of soft crinkled cream double gauze "
                "with knotted side corners, a stuffed goose head and long neck in plain cream gauze with an "
                "orange yellow beak, two little stuffed orange yellow feet and two small fabric tabs, one "
                "mustard and one blue, at the bottom"),
        image3=("Image 3 = the same goose comforter with a first name embroidered on the gauze in blue thread: "
                "use it ONLY for the embroidery style."),
        couverture="The goose comforter lying flat on the fluffy cream rug, its neck and head at the top, seen from slightly above.",
        papa="The baby holds the goose comforter by its long neck against his chest.",
        titres=("Son prénom, son doudou.", "Le cadeau qu'on garde."),
        vie="The goose comforter lying on a light oak bench next to a small gift box with a cream ribbon, daylight.",
        detail=("Close-up of the gauze with the first name \"Léo\" embroidered in deep blue thread, in the "
                "embroidery style of image 3, the goose head at the edge of the frame."),
        annotations=(("Prénom brodé", "the embroidered name"), ("Gaze toute douce", "the gauze")),
        nu="The goose comforter draped over the edge of a small white wicker basket, soft light. No people in frame.",
        taille="The goose comforter lying flat on a white table, seen from above, plenty of calm space around.",
        synthese="The goose comforter lying flat on the cream rug, seen from above.",
        bandeau=("Prénom brodé", "16 coloris"),
        alts=["Doudou plat oie crème en gaze, posé sur un tapis",
              "Un papa assis sur le tapis tient son bébé, qui serre le doudou oie contre lui",
              "Doudou oie posé sur un banc à côté d'un paquet cadeau",
              "Exemple de prénom brodé sur la gaze du doudou oie",
              "Doudou oie posé sur le bord d'un panier en osier",
              "Doudou oie à plat vu de dessus",
              "Doudou oie personnalisé : livraison offerte, retours 14 jours, prénom brodé, 16 coloris"]),

    "couverture-doudou": dict(
        dossier="couverture-doudou", fiche="16108589482315",
        locks=["couverture-doudou/produit/lapin-roulee.jpg", "couverture-doudou/produit/depliee.jpg"],
        decrit=("a baby security blanket: a 76 cm square of very soft taupe grey minky plush fabric with a stuffed "
                "rabbit head attached at the middle of one edge: long floppy ears grey outside and pale pink "
                "inside, small shiny black eyes, a pink nose. It can be rolled up and tied with a white satin "
                "ribbon so the rabbit head sits on top"),
        image3="Image 3 = the same blanket unfolded flat, for its size and shape only.",
        couverture="The blanket rolled up and tied with its white satin ribbon, standing on the fluffy cream rug, rabbit head on top, front view.",
        papa="The blanket is unfolded over the father's knees and the baby's legs; the baby touches the rabbit's ear.",
        titres=("Un doudou qui se déplie.", "Pour les balades."),
        vie="The blanket unfolded over the seat of a cream baby stroller standing in a bright hallway, rabbit head visible at the top.",
        detail="Close-up of the rabbit head and the soft minky fabric of the blanket.",
        annotations=(("Toucher velours", "the fabric"), ("Longues oreilles", "an ear")),
        nu="The blanket rolled up with its ribbon, standing on a light oak bench next to a woven basket. No people in frame.",
        taille="The blanket unfolded flat on the cream rug, seen from above. " + _cote("horizontal", "its left edge", "its right edge", "76 cm"),
        synthese="The blanket rolled up with its ribbon, standing on the cream rug, front view.",
        bandeau=("2 en 1", "76 x 76 cm"),
        alts=["Couverture doudou lapin gris roulée et nouée d'un ruban, sur un tapis crème",
              "Un papa assis sur le tapis avec son bébé, la couverture doudou lapin dépliée sur leurs genoux",
              "Couverture doudou lapin dépliée sur une poussette",
              "Gros plan sur la tête de lapin et le tissu velours de la couverture doudou",
              "Couverture doudou lapin roulée sur un banc",
              "Couverture doudou dépliée, 76 cm de côté",
              "Couverture doudou lapin : livraison offerte, retours 14 jours, 2 en 1, 76 x 76 cm"]),

    "plaid-bebe": dict(
        dossier="plaid-bebe", fiche="16108589515083",
        locks=["plaid-bebe/produit/rose.jpg", "plaid-bebe/produit/maille.jpg"],
        decrit=("a baby blanket knitted in soft dusty pink cotton, 90 x 70 cm: fine smooth knit with small openwork eyelet "
                "motifs (three tiny holes in a little triangle) scattered in a regular grid, and a small "
                "scalloped picot edge all around"),
        image3="Image 3 = a close-up of the same knit, for the eyelets and the picot edge only.",
        couverture="The blanket neatly folded in four on the fluffy cream rug, one corner turned to show the picot edge, three quarter view.",
        papa="The blanket is laid over the father's lap; the baby sits on it, holding its picot edge.",
        titres=("Une maille toute douce.", "Pour la poussette."),
        vie="The blanket draped over the seat of a cream baby stroller standing in a bright hallway.",
        detail="Close-up of the knit showing the openwork eyelets and the picot edge.",
        annotations=(("Petits jours ajourés", "an eyelet motif"), ("Bord picot", "the edge")),
        nu="The blanket folded and hanging over the arm of a light oak rocking chair, soft light. No people in frame.",
        taille="The blanket unfolded flat on the cream rug, seen from above. " + _cote("horizontal", "its left edge", "its right edge", "90 cm"),
        synthese="The blanket neatly folded on the cream rug, three quarter view.",
        bandeau=("100 % coton", "90 x 70 cm"),
        alts=["Plaid bébé tricoté rose plié sur un tapis",
              "Un papa assis sur le tapis avec son bébé, le plaid tricoté sur ses genoux",
              "Plaid bébé tricoté posé sur une poussette",
              "Gros plan sur les petits jours ajourés et le bord picot du plaid",
              "Plaid bébé tricoté sur le bras d'un fauteuil à bascule",
              "Plaid bébé déplié, 90 cm de large",
              "Plaid bébé tricoté : livraison offerte, retours 14 jours, 100 % coton, 90 x 70 cm"]),

    "lange-oursons": dict(
        dossier="lange-oursons", fiche="16108589547851",
        locks=["lange-oursons/produit/plie.jpg", "lange-oursons/produit/oursons.jpg"],
        decrit=("a baby muslin swaddle, 80 x 65 cm, in soft crinkled cream gauze printed with brown teddy bears "
                "(sitting bears and pairs of hugging bears), with cream cotton fringes along two edges"),
        image3="Image 3 = a close-up of the same print, for the bears and the fringes only.",
        couverture="The swaddle neatly folded on the fluffy cream rug, its fringes visible, three quarter view.",
        papa="The swaddle is draped over the father's shoulder; the baby, held upright against him, touches its fringes.",
        titres=("Léger comme un voile.", "Il sert à tout."),
        vie="The swaddle folded on top of an open cream canvas changing bag on a light oak bench, daylight.",
        detail="Close-up of the gauze showing a pair of hugging bears and the fringes.",
        annotations=(("Mousseline légère", "the gauze"), ("Franges douces", "the fringes")),
        nu="The swaddle hanging over the edge of a small white wicker basket, soft light. No people in frame.",
        taille="The swaddle unfolded flat on the cream rug, seen from above. " + _cote("horizontal", "its left edge", "its right edge", "80 cm"),
        synthese="The swaddle neatly folded on the cream rug, three quarter view.",
        bandeau=("Mousseline", "80 x 65 cm"),
        alts=["Lange bébé en mousseline imprimé oursons, plié sur un tapis",
              "Un papa tient son bébé contre lui, le lange oursons sur l'épaule",
              "Lange oursons plié sur un sac à langer",
              "Gros plan sur les oursons et les franges du lange en mousseline",
              "Lange oursons sur le bord d'un panier en osier",
              "Lange oursons déplié, 80 cm de large",
              "Lange bébé oursons : livraison offerte, retours 14 jours, mousseline, 80 x 65 cm"]),
}

for _cle, _d in SERIES_BEBE.items():
    PRODUITS[_cle] = serie_bebe(_d)
    GALERIES[_cle] = {"fiche": "gid://shopify/Product/" + _d["fiche"], "garder": True,
                      "ordre": list(zip([s[1] for s in PRODUITS[_cle]["slides"]], _d["alts"]))}


def dossier_de(produit):
    return NICHE / "assets" / PRODUITS[produit]["dossier"]


def consigne(conf, slide):
    _cle, _f, _amb, texte, scene = slide[:5]
    vivant = len(slide) > 5
    papa = slide[2] == PAPA
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = rendering reference from my own website: reproduce its light, palette, "
        "photographic style and mood. It shows a DIFFERENT toy: copy the room and the light, "
        "never its shapes.",
        "Image 2 = the product, the only toy that may appear: " + conf["decrit"] + ". Keep it "
        "EXACTLY identical, shape, colour, proportions, material and finish. Do not redesign it "
        "and never borrow a part from image 1.",
    ]
    if len(conf["locks"]) > 1:
        lignes.append(conf.get("image3", "Image 3 = a second view of the same product, for its face "
                                         "only; ignore everything around it."))
    if vivant:
        lignes.append(f"Image {len(conf['locks']) + 2} = a real photograph of a boy hugging a toy: copy "
                      "his natural pose, his real emotion, his skin texture, his hair and the "
                      "photographic grain. The boy in the final image is a different boy who does not "
                      "exist, and the toy he hugs is ONLY the product of image 2.")
    regle = PERSONNES.get(_f)
    if papa:
        lignes.append(regle[0] if regle else
                      "Image 1 also shows the only people allowed: a father and his baby boy. The father and "
                      "the baby of the final image are a different man and a different baby who do not exist, "
                      "with the same natural emotion, real skin texture and photographic grain.")
    lignes += [f"Scene: {conf.get('decor', DECOR)}.", scene]
    if texte:
        lignes.append(GRAVURE.format(texte=texte))
    elif "engrave" not in scene.lower() and "annotation" not in scene.lower():
        lignes.append("No text at all in the image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from the attached images.",
        regle[1] if regle else
        ("One single boy and nobody else: no adult, no woman, no girl, no other hand or silhouette."
         if vivant else "Only one father and one baby boy: no woman, no girl, no other adult, no other hand or silhouette."
         if papa else "No people in frame: no man, no woman, no child, no hand, no arm, no silhouette."),
        f"Photorealistic, 4K, {conf.get('ratio', 'square 1:1')}.",
    ]
    return " ".join(lignes)


def refs_de(conf, slide):
    return [AMBIANCE / slide[2]] + [REFS / l for l in conf["locks"]] + ([REFS / slide[5]] if len(slide) > 5 else [])


def plan(produit):
    conf = PRODUITS[produit]
    for slide in conf["slides"]:
        print(slide[0], slide[1], "|", slide[2], "|", slide[3] or "(sans titre)")


def doublon(sortie):
    """Nom d'une autre slide du dossier identique octet pour octet, ou None (23/10 : 03 = copie de 02)."""
    octets = Path(sortie).read_bytes()
    return next((f.name for f in sorted(Path(sortie).parent.glob("*.png"))
                 if f.name != Path(sortie).name and f.read_bytes() == octets), None)


def generer(produit, cles=None):
    conf = PRODUITS[produit]
    dossier = dossier_de(produit)
    dossier.mkdir(parents=True, exist_ok=True)
    for slide in conf["slides"]:
        cle, fichier = slide[0], slide[1]
        if cles and cle not in cles:
            continue
        sortie = dossier / fichier
        if sortie.exists():
            print(f"  {produit} {cle} deja la, passe", flush=True)
            continue
        refs = refs_de(conf, slide)
        manquantes = [r for r in refs if not r.exists()]
        if manquantes:
            raise SystemExit(f"reference absente : {manquantes}")
        texte = consigne(conf, slide)
        print(f"  {produit} {cle} -> {sortie.name}", flush=True)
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
            raise SystemExit(f"{produit} {cle} : trois coupures avant envoi")
        debut = time.time()
        while time.time() - debut < ATTENTE_MAX:
            time.sleep(PAS)
            n = compte()
            if n is not None and n > avant:
                break
        else:
            raise SystemExit(f"aucun rendu neuf au bout de {ATTENTE_MAX} s sur {produit} {cle} : "
                             "lire la fin du fil, le quota arrive comme un message texte")
        time.sleep(4)
        try:
            print("    ", tirer_rendu(sortie, texte[-120:]), flush=True)
        except SystemExit:  # rendu A/B : le compteur bouge avant que l'image soit chargee
            time.sleep(30)
            print("    ", tirer_rendu(sortie, texte[-120:]), flush=True)
        copie = doublon(sortie)
        if copie:
            sortie.unlink()
            raise SystemExit(f"{produit} {cle} : rendu identique a {copie}, fil ou image d'un autre envoi ; serie arretee")
        time.sleep(5)




# --- Peluches du 23/10 (E2 a E6) : grammaire peluche (enfant, lit, comme les fiches en ligne) ---------
SERIES_NOUV = {
    "girafe": dict(
        dossier="girafe", fiche="16108589351243",
        locks=["girafe/produit/face.jpg", "girafe/produit/profil.jpg"],
        decrit=("a standing giraffe plush, 30 cm tall: cream fabric covered with irregular orange brown patches, "
                "a cream muzzle with a small embroidered smile and two pink nostrils, big round eyes with white "
                "and black embroidery, two small brown horns, cream ears, a short dark brown mane, four dark "
                "brown hooves, a small tail with a brown tuft"),
        image3="Image 3 = the same giraffe seen from the side, for its body and tail only.",
        couverture="The giraffe plush standing on the fluffy cream rug, three quarter front view at its eye level.",
        calin="hugs the giraffe plush against his cheek with both arms, its long neck resting on his shoulder",
        titres=("Sa girafe à lui.", "Toute tachetée, toute douce."),
        vie="The giraffe plush standing on a child's bed among pale blue pillows, morning light.",
        detail="Close-up of the giraffe plush's head: the big embroidered eyes, the horns and the mane.",
        annotations=(("Grands yeux brodés", "an eye"), ("Petite crinière", "the mane")),
        nu="The giraffe plush standing on a white shelf next to two picture books with plain covers, soft light.",
        taille="Side view of the giraffe plush standing on a white bedside table. Draw one thin deep blue #3D6A8E "
               "vertical dimension line with small end ticks from the table to the top of its horns, and engrave "
               "the label \"30 cm\" beside it in the same soft serif, about 7% of the image height. Nothing else written.",
        synthese="The giraffe plush standing on the cream rug, front view.",
        bandeau=("Toute tachetée", "20 ou 30 cm"),
        alts=["Peluche girafe tachetée debout sur un tapis crème", "Un petit garçon serre la peluche girafe contre sa joue",
              "Peluche girafe debout sur un lit d'enfant", "Gros plan sur les grands yeux brodés et la crinière de la girafe",
              "Peluche girafe sur une étagère, à côté de livres", "Peluche girafe de 30 cm de haut",
              "Peluche girafe : livraison offerte, retours 14 jours, toute tachetée, 20 ou 30 cm"]),

    "dino-pastel": dict(
        dossier="dino-pastel", fiche="16108589384011",
        locks=["dino-pastel/produit/triceratops.jpg"],
        decrit=("a round triceratops plush, 30 cm long: soft pastel turquoise fabric, a pale cream belly, a big "
                "frill behind the head, three short cream horns, small round black eyes, grey round spots on the "
                "back, short stubby legs"),
        image3="",
        couverture="The turquoise triceratops plush standing on the fluffy cream rug, three quarter front view at its eye level.",
        calin="hugs the turquoise triceratops plush against his chest with both arms, laughing",
        titres=("Son dinosaure préféré.", "Tout rond, tout doux."),
        vie="The turquoise triceratops plush on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the triceratops plush's head: the frill, the three cream horns and the small eyes.",
        annotations=(("Trois petites cornes", "a horn"), ("Ventre tout rond", "the belly")),
        nu="The turquoise triceratops plush standing on the cream rug next to a white play tent, soft light.",
        taille="Side view of the triceratops plush on a white bed. Draw one thin deep blue #3D6A8E horizontal "
               "dimension line with small end ticks from its nose to the end of its tail, and engrave the label "
               "\"30 cm\" centred just below the line, same soft serif, about 7% of the image height. Nothing else written.",
        synthese="The turquoise triceratops plush standing on the cream rug, three quarter view.",
        bandeau=("Couleurs pastel", "30 ou 50 cm"),
        alts=["Peluche tricératops turquoise toute ronde sur un tapis crème", "Un petit garçon serre la peluche tricératops turquoise en riant",
              "Peluche tricératops turquoise sur un lit d'enfant", "Gros plan sur les cornes et la collerette du tricératops turquoise",
              "Peluche tricératops turquoise devant une tente de jeu", "Peluche tricératops turquoise de 30 cm de long",
              "Peluche tricératops turquoise : livraison offerte, retours 14 jours, couleurs pastel, 30 ou 50 cm"]),

    "dino-doux": dict(
        dossier="dino-doux", fiche="16108589416779",
        locks=["dino-doux/produit/triceratops.jpg", "dino-doux/produit/famille.jpg"],
        decrit=("a fluffy triceratops plush, 30 cm long: long soft fur in bright grass green, a pale lime belly, a "
                "large frill behind the head, three small horns, small black bead eyes, and a short word embroidered "
                "in darker green thread on its side (keep this embroidery exactly as it is, do not change its letters)"),
        image3=("Image 3 = the same series of fluffy dinosaurs (stegosaurus, brachiosaurus, T-rex): use it ONLY when "
                "the scene asks for several of them, and keep each one exactly as shown; ignore any printed text."),
        couverture="The green triceratops plush standing on the fluffy cream rug, three quarter front view at its eye level.",
        calin="hugs the fluffy green triceratops plush against his cheek with both arms",
        titres=("Doux comme un nuage.", "Le copain des histoires."),
        vie="The green triceratops plush on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the triceratops plush's long soft fur and its frill.",
        annotations=(("Poil long et doux", "the fur of the back"), ("Petites cornes", "a horn")),
        nu="The four fluffy dinosaurs of image 3 standing side by side on a white shelf, soft light.",
        taille="Side view of the green triceratops plush on a white bed. Draw one thin deep blue #3D6A8E horizontal "
               "dimension line with small end ticks from its nose to the end of its tail, and engrave the label "
               "\"30 cm\" centred just below the line, same soft serif, about 7% of the image height. Nothing else written.",
        synthese="The four fluffy dinosaurs of image 3 standing on the cream rug, front view.",
        bandeau=("Poil long et doux", "30 cm"),
        alts=["Peluche tricératops vert tout doux sur un tapis crème", "Un petit garçon serre contre sa joue la peluche tricératops vert",
              "Peluche tricératops vert sur un lit d'enfant", "Gros plan sur le poil long et la collerette du tricératops vert",
              "Quatre peluches dinosaures toutes douces sur une étagère", "Peluche tricératops vert de 30 cm de long",
              "Peluches dinosaures tout doux : livraison offerte, retours 14 jours, poil long et doux, 30 cm"]),

    "tortue": dict(
        dossier="tortue", fiche="16108589285707",
        locks=["tortue/produit/fond-blanc.jpg", "tortue/produit/tapis.jpg"],
        decrit=("a sea turtle plush: bright green soft fabric, a round head with big shiny black eyes, a domed shell "
                "patterned with dark green and light green scutes, four long flat flippers"),
        image3="Image 3 = the same turtle lying on a rug, for its shell pattern only.",
        couverture="The sea turtle plush lying on the fluffy cream rug, three quarter front view at its eye level.",
        calin="holds the sea turtle plush up in front of him with both hands, smiling at it",
        titres=("Elle arrive de l'océan.", "Le soir, elle veille."),
        vie="The sea turtle plush lying on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the sea turtle plush's head and the pattern of its shell.",
        annotations=(("Carapace à motifs", "the shell"), ("Grandes nageoires", "a flipper")),
        nu="The sea turtle plush lying on a white shelf next to two picture books with plain covers, soft light.",
        taille="The sea turtle plush lying on a white table, seen from slightly above, plenty of calm space around.",
        t_taille="En 22 cm ou 28 cm.",
        synthese="The sea turtle plush lying on the cream rug, front view.",
        bandeau=("Carapace à motifs", "22 ou 28 cm"),
        alts=["Peluche tortue de mer verte sur un tapis crème", "Un petit garçon tient la peluche tortue de mer devant lui",
              "Peluche tortue de mer sur un lit d'enfant", "Gros plan sur la tête et la carapace de la peluche tortue",
              "Peluche tortue de mer sur une étagère, à côté de livres", "Peluche tortue de mer, en 22 ou 28 cm",
              "Peluche tortue de mer : livraison offerte, retours 14 jours, carapace à motifs, 22 ou 28 cm"]),

    "herisson": dict(
        dossier="herisson", fiche="16108589252939",
        locks=["herisson/produit/face.jpg"],
        decrit=("a sitting hedgehog plush: a soft beige face, belly and paws, small round pink lined ears, small black "
                "bead eyes, a black nose, its back and head covered with long fluffy grey brown fur imitating "
                "spines, front paws held forward, feet stretched out"),
        image3="",
        couverture="The hedgehog plush sitting on the fluffy cream rug, front view at its eye level.",
        calin="holds the hedgehog plush against his cheek with both hands, eyes closed",
        titres=("Il ne pique pas.", "Le petit gardien du soir."),
        vie="The hedgehog plush sitting on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the hedgehog plush showing its long fluffy back fur and its beige face.",
        annotations=(("Piquants tout doux", "the back fur"), ("Petites oreilles", "an ear")),
        nu="The hedgehog plush sitting on a white shelf next to two picture books with plain covers, soft light.",
        taille="The hedgehog plush sitting on a white bedside table next to a plain white mug for scale, front view.",
        t_taille="De 11 à 22 cm.",
        synthese="The hedgehog plush sitting on the cream rug, front view.",
        bandeau=("Piquants tout doux", "11 à 22 cm"),
        alts=["Peluche hérisson assis sur un tapis crème", "Un petit garçon serre la peluche hérisson contre sa joue",
              "Peluche hérisson assis sur un lit d'enfant", "Gros plan sur les piquants tout doux de la peluche hérisson",
              "Peluche hérisson sur une étagère, à côté de livres", "Peluche hérisson, de 11 à 22 cm",
              "Peluche hérisson : livraison offerte, retours 14 jours, piquants tout doux, 11 à 22 cm"]),
}

for _cle, _d in SERIES_NOUV.items():
    PRODUITS[_cle] = serie(_d)
    if not _d["image3"]:
        PRODUITS[_cle]["image3"] = None
    GALERIES[_cle] = {"fiche": "gid://shopify/Product/" + _d["fiche"], "garder": True,
                      "ordre": list(zip([s[1] for s in PRODUITS[_cle]["slides"]], _d["alts"]))}


SERIES_PLUS = {
    "oie-50": dict(
        dossier="oie-50", fiche="16108589678923",
        locks=["oie-50/produit/blanche.jpg", "oie-50/produit/famille.jpg"],
        decrit=("a big floppy goose plush, 50 cm long, lying flat: fluffy snow white fur, a long neck, a flat orange "
                "beak, small black eyes, two soft wings, two long dangling orange legs with webbed feet"),
        image3=("Image 3 = the same goose in its other colours (yellow, grey, beige, pink, blue, rainbow): use it ONLY "
                "when the scene asks for several of them, and keep each one exactly as shown."),
        couverture="The white goose plush lying flat on the fluffy cream rug, wings open, legs stretched back, seen from slightly above.",
        calin="hugs the big white goose plush against him with both arms, its long legs dangling, laughing",
        titres=("Une oie toute molle.", "Le meilleur coussin."),
        vie="The white goose plush lying across a child's bed among pale blue pillows, morning light.",
        detail="Close-up of the goose plush's head, beak and fluffy neck.",
        annotations=(("Bec tout doux", "the beak"), ("Poil duveteux", "the fur of the neck")),
        nu="Three geese of image 3 in different colours lying side by side on the cream rug, seen from above.",
        taille="Side view of the white goose plush lying on a white bed. Draw one thin deep blue #3D6A8E horizontal "
               "dimension line with small end ticks from its beak to the tip of its feet, and engrave the label "
               "\"50 cm\" centred just below the line, same soft serif, about 7% of the image height. Nothing else written.",
        synthese="The white goose plush lying flat on the cream rug, seen from slightly above.",
        bandeau=("Toute molle", "50 cm"),
        alts=["Grande peluche oie blanche toute molle sur un tapis crème", "Un petit garçon rit en serrant la grande peluche oie blanche",
              "Peluche oie blanche allongée sur un lit d'enfant", "Gros plan sur le bec et le cou duveteux de la peluche oie",
              "Trois peluches oie de couleurs différentes sur un tapis", "Peluche oie blanche de 50 cm de long",
              "Peluche oie : livraison offerte, retours 14 jours, toute molle, 50 cm"]),
    "ours-boucle": dict(
        dossier="ours-boucle", fiche="16108589646155",
        locks=["ours-boucle/produit/beige.jpg", "ours-boucle/produit/paire.jpg"],
        decrit=("a classic sitting teddy bear, 29 cm: curly light beige fur with tight rosette curls all over, round "
                "ears, a short lighter muzzle with a brown stitched nose, small shiny black eyes, soft round paws"),
        image3="Image 3 = the same bear in brown next to the beige one: use the brown one ONLY when the scene asks for both.",
        couverture="The beige curly teddy bear sitting on the fluffy cream rug, front view at its eye level.",
        calin="hugs the beige curly teddy bear tightly against his cheek, eyes closed",
        titres=("Son premier nounours.", "Il veille sur la chambre."),
        vie="The beige curly teddy bear sitting on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the teddy bear's face and curly fur.",
        annotations=(("Poil tout bouclé", "the fur of the head"), ("Museau tout doux", "the muzzle")),
        nu="The beige and the brown teddy bears of image 3 sitting side by side in a small white armchair, soft light.",
        taille="The beige teddy bear sitting on a white bedside table next to a plain white mug for scale. Draw one thin "
               "deep blue #3D6A8E vertical dimension line with small end ticks from the table to the top of its ears, and "
               "engrave the label \"29 cm\" beside it in the same soft serif, about 7% of the image height. Nothing else written.",
        synthese="The beige teddy bear sitting on the cream rug, front view.",
        bandeau=("Poil bouclé", "29 cm"),
        alts=["Peluche ours beige tout bouclé assis sur un tapis crème", "Un petit garçon serre l'ours beige tout bouclé contre sa joue",
              "Peluche ours beige tout bouclé sur un lit d'enfant", "Gros plan sur le poil bouclé et le museau de l'ours beige",
              "Peluches ours beige et ours brun dans un petit fauteuil", "Peluche ours beige de 29 cm, assis",
              "Peluche ours tout bouclé : livraison offerte, retours 14 jours, poil bouclé, 29 cm"]),
    "singe": dict(
        dossier="singe", fiche="16108589121867",
        locks=["singe/produit/rose.jpg", "singe/produit/famille.jpg"],
        decrit=("a pink monkey plush, 70 cm with its arms: soft pink fur, a cream face with big round cartoon eyes, a "
                "smiling mouth and round ears, very long thin arms and legs ending in cream hands and feet that close "
                "with hook and loop, a long curled tail"),
        image3=("Image 3 = the same monkey in its four colours (red, pink, brown, orange) hanging by their arms: use it "
                "ONLY when the scene asks for several, and keep each one exactly as shown."),
        couverture="The pink monkey plush hanging by its long arms from a white wooden coat rack, front view.",
        calin="has the pink monkey plush's long arms wrapped around his neck, laughing",
        titres=("Il s'accroche partout.", "Le clown de la chambre."),
        vie="The pink monkey plush hanging by its hands from the rail of a child's bed, morning light.",
        detail="Close-up of the monkey plush's face and one of its closed hands.",
        annotations=(("Mains à scratch", "a hand"), ("Bouille rieuse", "the face")),
        nu="The four monkeys of image 3 hanging side by side by their arms from a white shelf, soft light.",
        taille="The pink monkey plush lying stretched out flat on a white bed, arms open, plenty of calm space around.",
        t_taille="70 cm, bras compris.",
        synthese="The four monkeys of image 3 hanging side by side from a white wooden rail, front view.",
        bandeau=("Mains à scratch", "70 cm"),
        alts=["Peluche singe rose suspendue par ses longs bras à un portemanteau", "Un petit garçon rit, les longs bras du singe rose autour du cou",
              "Peluche singe rose accrochée au lit d'enfant", "Gros plan sur la bouille et la main à scratch du singe rose",
              "Quatre peluches singe suspendues à une étagère", "Peluche singe rose de 70 cm, bras compris",
              "Peluches singe à longs bras : livraison offerte, retours 14 jours, mains à scratch, 70 cm"]),
    "avocat": dict(
        dossier="avocat", fiche="16108588990795",
        locks=["avocat/produit/face.jpg", "avocat/produit/visage.jpg"],
        decrit=("an avocado plush shaped like half an avocado: light lime green front, a darker green edge, a big round "
                "brown plush pit in the middle, a winking embroidered face with pink cheeks, two short brown plush legs "
                "with round feet, a small loop on top"),
        image3="Image 3 = a close-up of the same face, for the embroidery only.",
        couverture="The avocado plush sitting on the fluffy cream rug, its little legs in front, front view at its eye level.",
        calin="hugs the avocado plush against his chest with both arms, laughing",
        titres=("Il fait un clin d'œil.", "Le coussin rigolo."),
        vie="The avocado plush sitting on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the avocado plush's winking face and the top of its brown pit.",
        annotations=(("Clin d'œil brodé", "the winking eye"), ("Gros noyau doux", "the pit")),
        nu="The avocado plush sitting in a small white armchair, soft light.",
        taille="The avocado plush sitting on a white bed, front view, plenty of calm space around.",
        t_taille="En 45 cm ou 60 cm.",
        synthese="The avocado plush sitting on the cream rug, front view.",
        bandeau=("Clin d'œil brodé", "45 ou 60 cm"),
        alts=["Peluche avocat assise sur un tapis crème", "Un petit garçon rit en serrant la peluche avocat",
              "Peluche avocat sur un lit d'enfant", "Gros plan sur le clin d'œil brodé de la peluche avocat",
              "Peluche avocat dans un petit fauteuil blanc", "Peluche avocat, en 45 ou 60 cm",
              "Peluche avocat : livraison offerte, retours 14 jours, clin d'œil brodé, 45 ou 60 cm"]),
    "ours-coeur": dict(
        dossier="ours-coeur", fiche="16108588958027",
        locks=["ours-coeur/produit/face.jpg", "ours-coeur/produit/profil.jpg"],
        decrit=("a sitting teddy bear, 25 cm: silky light beige fur, a cream muzzle with a brown stitched nose, small "
                "black bead eyes, cream paw pads, holding against its belly a big red plush heart with the word "
                "\"Love\" embroidered in white script (keep this word exactly)"),
        image3="Image 3 = the same bear seen from the side, for its body shape only.",
        couverture="The teddy bear with its red heart sitting on the fluffy cream rug, front view at its eye level.",
        calin="holds the teddy bear with the red heart against his cheek with both hands, smiling",
        titres=("Un je t'aime en peluche.", "Il garde son cœur pour vous."),
        vie="The teddy bear with its red heart sitting on a child's bed against a pale blue pillow, morning light.",
        detail="Close-up of the red heart with the embroidered word and the bear's paws holding it.",
        annotations=(("Cœur brodé", "the heart"), ("Poil soyeux", "the fur of the head")),
        nu="The teddy bear with its red heart sitting on a white shelf next to two picture books with plain covers, soft light.",
        taille="The teddy bear sitting on a white bedside table next to a plain white mug for scale. Draw one thin deep "
               "blue #3D6A8E vertical dimension line with small end ticks from the table to the top of its ears, and "
               "engrave the label \"25 cm\" beside it in the same soft serif, about 7% of the image height. Nothing else written.",
        synthese="The teddy bear with its red heart sitting on the cream rug, front view.",
        bandeau=("Cœur brodé", "25 cm"),
        alts=["Peluche ours beige avec son cœur rouge, assis sur un tapis crème", "Un petit garçon tient l'ours au cœur rouge contre sa joue",
              "Peluche ours au cœur rouge sur un lit d'enfant", "Gros plan sur le cœur rouge brodé Love de la peluche ours",
              "Peluche ours au cœur rouge sur une étagère, à côté de livres", "Peluche ours au cœur rouge de 25 cm, assis",
              "Peluche ours cœur : livraison offerte, retours 14 jours, cœur brodé, 25 cm"]),
}

for _cle, _d in SERIES_PLUS.items():
    PRODUITS[_cle] = serie(_d)
    GALERIES[_cle] = {"fiche": "gid://shopify/Product/" + _d["fiche"], "garder": True,
                      "ordre": list(zip([s[1] for s in PRODUITS[_cle]["slides"]], _d["alts"]))}

# --- Declinaisons du 23/10 : chaque fiche scindee a 5 slides a sa couleur (couverture, papa ou enfant,
# vie, gros plan, taille). Verrou = photo de sa variante ; image 3 = la vedette de la famille, a ne pas montrer.
_COUV = ("a baby security blanket: a 76 cm square of very soft {tissu} minky plush fabric with a stuffed {tete} "
         "attached at the middle of one edge. It can be rolled up and tied with a white satin ribbon so the head sits on top")
_PLAID = ("a baby blanket knitted in soft {c} cotton, 90 x 70 cm: fine smooth knit with small openwork eyelet motifs "
          "(three tiny holes in a little triangle) scattered in a regular grid, and a small scalloped picot edge all around")
_OIE = ("a big floppy goose plush, 50 cm long, lying flat: fluffy {c} fur, a long neck, a flat orange beak, small black "
        "eyes, two soft wings, two long dangling orange legs with webbed feet")
_SINGE = ("a {c} monkey plush, 70 cm with its arms: soft {c} fur, a cream face with big round cartoon eyes, a smiling "
          "mouth and round ears, a small tuft of hair, very long thin arms and legs ending in cream hands and feet that "
          "close with hook and loop, a long curled tail")
_DOUX = ("a fluffy {a} plush, 30 cm: long soft fur in {c}, {corps}, small black bead eyes, and a short word "
         "embroidered in darker thread on its side (keep this embroidery exactly as it is)")
_PASTEL = "a round {a} plush, 30 cm: soft {c} fabric, {corps}, small round black eyes, short stubby legs"

DECLI_23 = {
    "couverture-doudou": dict(base="SERIES_BEBE", heros=("rabbit",), valeurs={
        "Agneau blanc": ("lamb", _COUV.format(tissu="snow white", tete="lamb head: a cream white fleece face, small floppy taupe grey ears, small black eyes, a tiny pink nose"), None, (("Toucher velours", "the fabric"), ("Petites oreilles", "an ear"))),
        "Éléphant taupe": ("elephant", _COUV.format(tissu="taupe grey", tete="elephant head: big floppy ears white inside, a short soft trunk, small black eyes"), None, (("Toucher velours", "the fabric"), ("Petite trompe", "the trunk"))),
        "Éléphant rose": ("elephant", _COUV.format(tissu="soft pink", tete="pink elephant head: big floppy ears pale pink inside, a short soft trunk, small black eyes"), None, (("Toucher velours", "the fabric"), ("Petite trompe", "the trunk"))),
        "Ours bleu": ("bear", _COUV.format(tissu="sky blue", tete="sky blue bear head: small round ears, a cream muzzle, a brown nose, small black eyes"), None, (("Toucher velours", "the fabric"), ("Petites oreilles rondes", "an ear"))),
    }),
    "plaid-bebe": dict(base="SERIES_BEBE", heros=(), valeurs={
        "Beige": ("", _PLAID.format(c="sand beige"), None, None),
        "Crème": ("", _PLAID.format(c="ivory cream"), None, None),
        "Vert sauge": ("", _PLAID.format(c="sage green"), None, None),
        "Bleu": ("", _PLAID.format(c="powder blue"), None, None),
    }),
    "dino-pastel": dict(base="SERIES_NOUV", heros=("turquoise triceratops", "triceratops"), valeurs={
        "Brontosaure vert": ("light green brontosaurus", _PASTEL.format(a="brontosaurus", c="pale mint green", corps="a cream belly, a long neck with a small round head, soft grey plates along the back and grey round spots"),
                             "Close-up of the brontosaurus plush's small head and long neck.", (("Long cou tout doux", "the neck"), ("Ventre tout rond", "the belly"))),
        "Ptérodactyle violet": ("purple pterodactyl", "a standing pterodactyl plush, 30 cm: soft lilac purple fabric, a white belly, a long crest on the head, darker purple soft wings, small black eyes",
                                "Close-up of the pterodactyl plush's head crest and wings.", (("Petites ailes", "a wing"), ("Ventre tout blanc", "the belly"))),
        "T-rex corail": ("coral T-rex", "a standing T-rex plush, 30 cm: soft coral red fabric, a white belly, small black eyes, short arms, soft grey spikes along the back and a grey spot on the side",
                         "Close-up of the T-rex plush's head and small arms.", (("Petits bras", "an arm"), ("Crête toute douce", "the back spikes"))),
        "Stégosaure beige": ("beige stegosaurus", _PASTEL.format(a="stegosaurus", c="camel beige", corps="a cream belly, soft grey plates along the back and grey round spots"),
                             "Close-up of the stegosaurus plush's head and soft back plates.", (("Plaques toutes douces", "a back plate"), ("Ventre tout rond", "the belly"))),
    }),
    "dino-doux": dict(base="SERIES_NOUV", heros=("green triceratops", "triceratops"), valeurs={
        "Stégosaure vert": ("green stegosaurus", _DOUX.format(a="stegosaurus", c="lime green", corps="a pale belly, darker green soft plates along the back"),
                            "Close-up of the stegosaurus plush's long soft fur and back plates.", (("Poil long et doux", "the fur of the back"), ("Plaques toutes douces", "a back plate"))),
        "Brachiosaure turquoise": ("turquoise brachiosaurus", _DOUX.format(a="brachiosaurus", c="turquoise", corps="a white belly, a very long neck and a small head"),
                                   "Close-up of the brachiosaurus plush's long neck and small head.", (("Poil long et doux", "the fur"), ("Long cou", "the neck"))),
        "T-rex vert": ("green T-rex", _DOUX.format(a="T-rex standing on its two legs", c="grass green", corps="a pale belly, short arms, a big round head"),
                       "Close-up of the T-rex plush's head and short arms.", (("Poil long et doux", "the fur"), ("Petits bras", "an arm"))),
    }),
    "oie-50": dict(base="SERIES_PLUS", heros=("white goose",), valeurs={
        "Grise": ("grey goose", _OIE.format(c="light grey"), None, None),
        "Beige": ("beige goose", _OIE.format(c="warm beige"), None, None),
        "Jaune": ("yellow goose", _OIE.format(c="sunny yellow"), None, None),
        "Rose": ("pink goose", _OIE.format(c="tie-dye pink"), None, None),
        "Bleue": ("blue goose", _OIE.format(c="tie-dye sky blue"), None, None),
        "Arc-en-ciel": ("rainbow goose", _OIE.format(c="pastel rainbow tie-dye (pink, blue and yellow)"), None, None),
    }),
    "ours-boucle": dict(base="SERIES_PLUS", heros=("beige curly teddy bear", "beige teddy bear"), valeurs={
        "Brun": ("brown curly teddy bear", "a classic sitting teddy bear, 29 cm: curly chocolate brown fur with tight rosette curls all over, round ears, a short lighter muzzle with a dark brown stitched nose, small shiny black eyes, soft round paws", None, None),
    }),
    "singe": dict(base="SERIES_PLUS", heros=("pink monkey",), valeurs={
        "Rouge": ("red monkey", _SINGE.format(c="deep red"), None, None),
        "Orange": ("orange monkey", _SINGE.format(c="bright orange"), None, None),
        "Brun": ("brown monkey", _SINGE.format(c="chocolate brown"), None, None),
    }),
}
GARDEES_23 = ("01", "02", "03", "04", "06")


def _alts23(titre, bebe):
    b = titre.split(",")[0]
    art = "le" if b.startswith("Plaid") else "la"
    bas = b[0].lower() + b[1:]
    return [f"{b} dans une chambre d'enfant",
            f"Un papa et son bébé avec {art} {bas}" if bebe else f"Un petit garçon serre contre lui {art} {bas}",
            f"{b} au quotidien", f"Gros plan sur {art} {bas}", f"{b}, à sa taille réelle"]


def _poser_declinaisons_23():
    import fiches_couleurs as fc
    import fiches_bebe as fb
    import fiches_nouvelles as fn
    for fam, conf in DECLI_23.items():
        base_d = globals()[conf["base"]][fam]
        bebe = conf["base"] == "SERIES_BEBE"
        familles = fb.FAMILLES_BEBE if bebe else fn.FAMILLES_NOUV
        for valeur, (en, decrit, detail, annots) in conf["valeurs"].items():
            d = dict(base_d)
            for champ in ("couverture", "papa", "calin", "vie", "detail", "taille"):
                if champ in d:
                    for h in conf["heros"]:
                        d[champ] = d[champ].replace(h, en)
            d.update(dossier=f"{fam}-{fc.slug(valeur)}", decrit=decrit,
                     locks=[f"{fam}/produit/{fc.slug(valeur)}.jpg", base_d["locks"][-1]],
                     image3=("Image 3 = another version of the same product line, for reference only: never show it, "
                             "the only product in the image is the one of image 2."))
            if detail:
                d["detail"] = detail
            if annots:
                d["annotations"] = annots
            serie_ = (serie_bebe if bebe else serie)(d)
            serie_["slides"] = [x for x in serie_["slides"] if x[0] in GARDEES_23]
            PRODUITS[d["dossier"]] = serie_
            f = fc.fiche(fam, valeur, familles)
            GALERIES[d["dossier"]] = {"fiche": None, "handle": f["handle"], "garder": "tout",
                                      "ordre": list(zip([x[1] for x in serie_["slides"]], _alts23(f["titre"], bebe)))}


_poser_declinaisons_23()


# --- Photos humaines du 24/10 (Raji) : le cadeau qu'on ouvre partout, le jumeau des fiches 1 + 1, papa et la
# nuit sur les peluches seulement (ligne bebe : jamais de nuit, regle de couchage ; son papa existe deja).
LIGNE_BEBE = {"doudou-plat-lapin", "doudou-oie-prenom", "couverture-doudou", "plaid-bebe", "lange-oursons"}
BEBE_SANS_DOUBLE = LIGNE_BEBE - {"doudou-plat-lapin"}  # hors remise 1 + 1
VISIBLE = " The product is clearly visible and sharp, facing the camera. Natural soft light, candid family photo feeling. No other toy."
HUM = {
    "cadeau": ("21", "21-cadeau.png", "cal-age-3-6.jpg", None,
               "A little boy about five years old sits on the fluffy cream rug: he has just unwrapped his gift, torn "
               "plain kraft paper and an open cream gift box beside him. He lifts the product of image 2 out of the box "
               "with both hands and looks at it, amazed, a radiant open-mouthed smile." + VISIBLE, ENFANT),
    "cadeau_bebe": ("21", "21-cadeau.png", PAPA, None,
                    "The father sits on the fluffy cream rug with his baby boy on his lap, torn plain kraft paper and an "
                    "open cream gift box in front of them. The father lifts the product of image 2 out of the box and the "
                    "baby reaches for it with both hands, delighted." + VISIBLE),
    "jumeau": ("22", "22-jumeau.png", "cal-chambre.jpg", "Un chez lui, un chez mamie.",
               "Exactly two strictly identical copies of the product of image 2, same colour, same size, side by side, "
               "seen from slightly above: one sitting on the fluffy cream rug, the other peeking out of a small open "
               "light blue canvas backpack ready to leave. Daylight. Nothing else but these two copies."),
    "jumeau_bebe": ("22", "22-jumeau.png", "cal-chambre.jpg", "Un à la maison, un à la crèche.",
                    "Exactly two strictly identical copies of the product of image 2, same print, same size, side by "
                    "side, seen from slightly above: one lying on the fluffy cream rug, the other peeking out of a small "
                    "open light blue canvas backpack ready for daycare. Daylight. Nothing else but these two copies."),
    "papa": ("23", "23-papa.png", PAPA, None,
             "The father sits on the fluffy cream rug, his son about five years old on his knees: the boy holds the "
             "product of image 2 up to show it to his dad, both laughing, the father's arm around him." + VISIBLE),
    "nuit": ("24", "24-nuit.png", "cal-hero.jpg", None,
             "Night in this bedroom: a boy about five years old is asleep in his bed under a pale blue blanket, "
             "peacefully hugging the product of image 2 against his cheek. A small cloud-shaped night light glows warm. "
             "In the open doorway in the background, his father, slightly out of focus, watches him with a soft, "
             "relieved smile. Deep blue window, cosy warm light. No other toy.", ENFANT),
}
ALTS_HUM = {"cadeau": "Un petit garçon découvre {nom} en ouvrant son cadeau",
            "cadeau_bebe": "Un papa et son bébé découvrent {nom} dans son paquet cadeau",
            "jumeau": "Deux exemplaires de {nom} : un chez lui, un chez mamie",
            "jumeau_bebe": "Deux exemplaires de {nom} : un à la maison, un à la crèche",
            "papa": "Un papa et son fils jouent avec {nom}",
            "nuit": "Un enfant dort contre {nom}, son papa le regarde"}
# fichier -> (ligne qui remplace la description papa et bebe, regle des personnes)
PERSONNES = {
    "23-papa.png": ("Image 1 also shows real people: copy only the father's natural tenderness, his real skin texture "
                    "and the photographic grain. The father of the final image is a different man who does not exist, "
                    "and the child is a boy about five years old who does not exist, not a baby.",
                    "Only one father and one boy about five years old: no woman, no girl, no other adult, no other hand or silhouette."),
    "24-nuit.png": (None, "Only one boy about five years old, asleep, and his father in the doorway: no woman, no girl, "
                          "no other adult, no other hand or silhouette."),
}


def famille(cle):
    return next((f for f in LIGNE_BEBE if cle == f or cle.startswith(f + "-")), cle)


def alt_resolu(alt, titre):
    """« {nom} » des alts humains = le nom de la fiche, lu au moment de publier (17 fiches ne sont connues que par leur id)."""
    if "{nom}" not in alt:
        return alt
    b = titre.split(",")[0]
    art = "la" if b.split()[0] in ("Peluche", "Grande", "Couverture") else "le"
    return alt.replace("{nom}", f"{art} {b[0].lower()}{b[1:]}")


def _ajouter_humaines():
    for cle, g in GALERIES.items():
        fam, s = famille(cle), PRODUITS[cle]["slides"]
        bebe = fam in LIGNE_BEBE
        debut = ["cadeau_bebe" if bebe else "cadeau"] + ([] if bebe else ["papa", "nuit"])
        fin = [] if fam in BEBE_SANS_DOUBLE else ["jumeau_bebe" if bebe else "jumeau"]
        alts = dict(g["ordre"]) | {HUM[n][1]: ALTS_HUM[n] for n in debut + fin}
        PRODUITS[cle]["slides"] = s[:2] + [HUM[n] for n in debut] + s[2:-1] + [HUM[n] for n in fin] + s[-1:]
        g["ordre"] = [(x[1], alts[x[1]]) for x in PRODUITS[cle]["slides"]]


_ajouter_humaines()

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--plan":
        plan(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == "--publier":
        publier(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == "--generer":
        generer(sys.argv[2], sys.argv[3:] or None)
    else:
        sys.exit(__doc__)
