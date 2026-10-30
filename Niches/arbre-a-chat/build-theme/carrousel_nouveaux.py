#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carrousels des quatre produits sources le 13/10 : hamac de radiateur, hamac de
fenetre, cabane, perchoir mural incurve.

  python3 carrousel_nouveaux.py --plan                       ce qui sera produit
  python3 carrousel_nouveaux.py --generer [produit] [cles]   les slides manquantes du moteur
  python3 carrousel_nouveaux.py --cotes [produit]            l'infographie des cotes, rendue par code

Meme univers, meme typo et meme pilote que le sol-plafond et le cactus : le
decor CHATELIER est rappele en texte, et une image deja validee du site est
jointe en reference de rendu (memoire « generer une image : toujours avec une
reference »). Image 1 = scene du site, image 2 = verrou produit, image 3 =
seconde vue du produit quand le premier verrou ne montre pas tout, puis le chat
reel quand un chat entre dans le cadre.

Specs : `Sourcing — 5 nouveaux produits (2026-10-13).md`. Seules les valeurs
publiees par le fournisseur se gravent ; tout le reste reste hors image.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import (  # noqa: E402  meme decor, meme typo, meme pilotage
    DECOR, GRAVURE, NICHE, SCENES, CHAT_REEL, ENCRE, PAPIER, SERIF, _chat, _ferme,
    ATTENTE_MAX, PAS,
)

REFS = NICHE / "refs"

# Le 14/10 vers 0 h 30, le pilote est reste 38 min bloque dans un recv sans fin, et
# dernier_rendu() ne finissait plus : l'onglet etait en visibilityState hidden (ecran
# verrouille), Chrome y bride les promesses et les minuteurs. Delai maximal sur
# chaque socket, attente tolerante, et extraction synchrone par canvas.
import socket  # noqa: E402
socket.setdefaulttimeout(90)


def compte(avant_inclus=False):
    """Nombre de rendus du fil courant, ou None si la connexion a coupe."""
    try:
        c = _chat()
    except OSError:
        return None
    try:
        return c.compte_rendus()
    except OSError:
        return None
    finally:
        _ferme(c)


def pieces_parties():
    """Pieces jointes du dernier message utilisateur du fil, lues dans l'historique
    ChatGPT (backend-api), pas dans le DOM. None si le fil n'a pas encore d'id."""
    import json as _json
    for _ in range(10):
        c = _chat()
        try:
            r = c.js("""(async () => {
              const m = location.pathname.match(/\\/c\\/([0-9a-f-]+)/); if (!m) return null;
              const s = await (await fetch('/api/auth/session')).json();
              const d = await (await fetch('/backend-api/conversation/' + m[1],
                         {headers: {Authorization: 'Bearer ' + s.accessToken}})).json();
              let n = null, t = 0;
              for (const x of Object.values(d.mapping || {})) {
                const g = x.message; if (!g || g.author.role !== 'user') continue;
                if ((g.create_time || 0) < t) continue; t = g.create_time || 0;
                const parts = (g.content && g.content.parts) || [];
                n = Math.max(((g.metadata || {}).attachments || []).length,
                             parts.filter(q => typeof q === 'object').length);
              }
              return JSON.stringify(n); })()""")
        finally:
            _ferme(c)
        if r is not None and _json.loads(r) is not None:
            return _json.loads(r)
        time.sleep(3)
    return None


def envoyer_avec_references(c, n):
    """Envoie, puis exige que le message parti porte ses n references. Sinon on
    arrete TOUTE la serie : un prompt sans photo ne se rattrape pas en reessayant."""
    c.envoyer(attendues=n)
    _ferme(c)
    time.sleep(4)
    parties = pieces_parties()
    if parties is None or parties < n:
        raise SystemExit(f"message parti avec {parties} reference(s) sur {n} : serie arretee")


def tirer_rendu(sortie, attendu):
    """Derniere image GENEREE du fil (alt « Image générée »), par canvas synchrone puis tranches.

    `attendu` : un bout de la consigne, pour refuser un fil qui ne serait pas le notre."""
    import base64
    c = _chat()
    try:
        assert attendu in c.js('document.querySelector("main").innerText'), "fil inattendu"
        n = c.js("""(() => {
          const ims = [...document.querySelectorAll('img')].filter(i =>
            /^\\s*(image g[ée]n[ée]r[ée]e|generated image)/i.test(i.alt || '') &&
            Math.max(i.naturalWidth, i.naturalHeight) >= 1000);  // 9:16 sort en 941 de large
          if (!ims.length) return 0;
          const im = ims[ims.length - 1];
          const cv = document.createElement('canvas');
          cv.width = im.naturalWidth; cv.height = im.naturalHeight;
          cv.getContext('2d').drawImage(im, 0, 0);
          window.__rendu = cv.toDataURL('image/png').split(',')[1];
          return window.__rendu.length; })()""")
        if not n:
            raise SystemExit("rendu annonce mais pas encore charge (alt « Image générée » absent)")
        parts = [c.js(f"window.__rendu.slice({i}, {i + 400000})") for i in range(0, n, 400000)]
        Path(sortie).write_bytes(base64.b64decode("".join(parts)))
        return n
    finally:
        _ferme(c)

PRODUITS = {
    "hamac-radiateur": {
        "dossier": "chat-n1-hamac-radiateur",
        "locks": ["hamac-radiateur/produit/beige-galerie-10.jpg",
                  "hamac-radiateur/produit/galerie-09.jpg"],
        "decrit": ("a radiator cat hammock: a rectangular bed of soft BEIGE plush (warm sand "
                   "colour, never white, never grey) stretched on a thin black steel frame, "
                   "with a raised plush back panel that hangs over the top of the radiator by "
                   "two black metal hooks. Image 3 shows the bare frame and hook shape only: "
                   "the plush in the final image is always beige"),
        "slides": [
            ("01", "01-packshot.png", "01-packshot.png", None, False,
             "Studio packshot on a plain warm off-white background #FDFBF7: the hammock "
             "hooked on the top of a plain white panel radiator seen from a three quarter "
             "angle, no room, no props, no cat."),
            ("02", "02-salon.png", "02-salon.png", "Sa place au chaud.", True,
             "A white panel radiator under the tall window, the beige hammock hooked on it, "
             "the cat of image 4 curled up asleep in it, wide living room shot, the radiator "
             "and the whole hammock visible."),
            ("03", "03-peluche.png", "03-matiere.png", "Housse lavable en machine.", False,
             "Tight macro on the beige plush of the hammock, the soft pile visible fibre by "
             "fibre, one corner of the black frame blurred behind."),
            ("04", "04-crochets.png", "04-stabilite.png", "Se suspend sans outil.", False,
             "Close-up on the top edge of the white radiator: the two black steel hooks of "
             "the frame resting over it, the beige plush back panel hanging in front."),
            ("05", "05-chat.png", "07-sisal.png", "Pour un chat jusqu'à 5 kg.", True,
             "The cat of image 4 lying stretched out in the hammock, seen from slightly "
             "above, eyes half closed, afternoon light on its fur. Keep the scale honest: "
             "the bed is 46 cm long."),
        ],
        "cotes": [("46 cm", "la longueur"), ("30 cm", "la largeur du couchage"),
                  ("25 cm", "la hauteur"), ("5 kg", "la charge annoncée")],
        "note": "Cotes et charge publiées par le fabricant, relevées le 2026-10-13.",
    },
    "hamac-fenetre": {
        "dossier": "chat-n2-hamac-fenetre",
        "locks": ["hamac-fenetre/produit/ovale-galerie-04.jpg",
                  "hamac-fenetre/produit/ovale-galerie-02.jpg"],
        "decrit": ("an oval window cat bed 50 x 36 cm: a cream plush cushion with a puffy "
                   "scalloped bolster rim, held by two vertical white brackets, each bracket "
                   "carrying two large clear round suction cups pressed on the glass"),
        "slides": [
            ("01", "01-packshot.png", "01-packshot.png", None, False,
             "Studio packshot on a plain warm off-white background #FDFBF7, the oval bed "
             "with its two brackets and four suction cups, three quarter view, no room, no "
             "props, no cat."),
            ("02", "02-fenetre.png", "02-salon.png", "Il regarde dehors, au soleil.", True,
             "The bed stuck on the glass of the tall window of the living room, the cat of "
             "image 4 lying in it and looking outside at Parisian rooftops, seen from inside "
             "the room, soft daylight."),
            ("03", "03-ventouses.png", "04-stabilite.png", "Quatre ventouses de 85 mm.", False,
             "Close-up on one bracket pressed on the window glass: two clear round suction "
             "cups, the edge of the cream bolster in the foreground."),
            ("04", "04-chat.png", "07-sisal.png", "Annoncé pour 13,6 kg.", True,
             "The cat of image 4 asleep and curled up in the bed on the window, seen from "
             "the side, the bed holding flat against the glass."),
            ("05", "05-peluche.png", "03-matiere.png", "Un coussin épais, bord boudiné.", False,
             "Tight macro on the cream scalloped bolster rim of the bed, the plush visible "
             "fibre by fibre, the window light behind."),
        ],
        "cotes": [("50 cm", "la longueur"), ("36 cm", "la largeur"),
                  ("4 × 85 mm", "les ventouses"), ("13,6 kg", "la charge annoncée")],
        "note": "Cotes, ventouses et charge (30 lb) publiées par le fabricant, relevées le 2026-10-13.",
    },
    "cabane": {
        "dossier": "chat-n3-cabane",
        "locks": ["cabane/produit/galerie-01.jpg"],
        "decrit": ("a small A-frame cat house 50 x 40 x 40 cm: a light solid wood frame with "
                   "white rounded edges, a sloping roof covered in natural sisal mat with fine "
                   "white stripes, cream fabric curtains tied at the entrance. There is NO cushion and "
                   "NO pillow inside: the floor of the house is one sisal mat that runs inside "
                   "and comes out of the door as a half round scratching mat 35 cm deep. Never "
                   "add a cushion, a pillow, a blanket or a bed inside"),
        "slides": [
            ("01", "01-packshot.png", "01-packshot.png", None, False,
             "Studio packshot on a plain warm off-white background #FDFBF7, the cat house "
             "seen from a low three quarter angle, the half round mat in front, no room, no "
             "props, no cat."),
            ("02", "02-salon.png", "02-salon.png", "Une cabane qui reste au salon.", True,
             "The cat house on the herringbone oak floor beside the boucle sofa, the cat of "
             "image 4 lying inside, its head out between the curtains, wide living room shot, "
             "the whole house visible."),
            ("03", "03-toit.png", "07-sisal.png", "Le toit se griffe.", True,
             "The cat of image 4 standing on its hind legs against the sloping sisal roof, "
             "front paws scratching it, seen from the side."),
            ("04", "04-matiere.png", "03-matiere.png", "Bois massif et sisal.", False,
             "Tight macro where the wooden frame meets the sisal roof, the woven sisal and "
             "the wood grain visible, a tied curtain blurred behind."),
            ("05", "05-tapis.png", "06-niche.png", "Un tapis à griffer devant la porte.", False,
             "Low shot on the half round sisal mat coming out of the entrance, the open "
             "curtains, the same sisal mat visible as the floor inside, no cushion, no cat."),
        ],
        "cotes": [("50 cm", "la longueur"), ("40 cm", "la largeur"),
                  ("40 cm", "la hauteur"), ("35 cm", "le tapis devant la porte")],
        "note": "Cotes publiées par le fabricant sur son visuel coté, relevées le 2026-10-13. Montage requis.",
    },
    "perchoir-mural": {
        "dossier": "chat-n4-perchoir-mural",
        "locks": ["etagere-murale/produit/qlfyuu-01-packshot-platform-a.jpg",
                  "etagere-murale/produit/meme-objet-autre-vendeur-1005009569955270-06.jpg"],
        "decrit": ("ONE single curved wall perch 50 x 25 x 17 cm: a bent plywood board curved "
                   "like a shallow hammock with a dark grey cushion pad on top, on a light "
                   "wooden wall bracket with two black metal tabs. It is sold alone: never "
                   "show a second shelf, a step, a hammock, a round nest or any other module"),
        "slides": [
            ("01", "01-packshot.png", "01-packshot.png", None, False,
             "Studio packshot on a plain warm off-white background #FDFBF7, the single curved "
             "perch seen from a three quarter angle, no wall, no props, no cat."),
            ("02", "02-mur.png", "02-salon.png", "Un poste en hauteur, au mur.", True,
             "The single perch fixed on the white wall of the living room at about 1.5 m, "
             "above the boucle sofa, the cat of image 4 lying on it and watching the room. "
             "Only one perch on the wall."),
            ("03", "03-courbe.png", "03-matiere.png", "Une courbe qui le berce.", False,
             "Side view close-up of the perch on the wall: the curve of the bent wood and "
             "the grey cushion, shallow depth of field."),
            ("04", "04-saut.png", "05-hauteur.png", "Il y monte d'un bond.", True,
             "The cat of image 4 jumping from the back of the sofa up to the single perch on "
             "the wall, mid air, seen from the side."),
            ("05", "05-fixation.png", "04-stabilite.png", "Deux pattes à visser au mur.", False,
             "Low angle close-up under the perch on the wall: the wooden bracket and the two "
             "black metal tabs against the white wall."),
        ],
        "cotes": [("50 cm", "la longueur"), ("25 cm", "la profondeur"),
                  ("17 cm", "la hauteur")],
        "note": "Cotes publiées par le fabricant sur son packshot coté, relevées le 2026-10-13.",
    },
    "arbre-cactus": {
        "dossier": "chat-n5-arbre-cactus",
        "locks": ["arbre-cactus/produit/AMT0110GN-description-02-packshot-fond-blanc.jpg",
                  "arbre-cactus/produit/AMT0110GN-galerie-04-cotes-143cm.jpg"],
        "decrit": ("a 143 cm cactus themed cat tree: four sage green plush posts with bands of "
                   "green sisal, one curved cactus arm on the left post, a tan teddy plush top "
                   "perch with a hanging pompom, a green cube niche with two openings, two tan "
                   "plush platforms, a small round green platform, a green hammock on a metal "
                   "frame, on a tan plush base 55 x 45 cm. The cats visible in images 2 and 3 "
                   "are NOT part of the product; image 3 is for shape only, ignore its lines "
                   "and numbers"),
        "slides": [
            ("01", "01-packshot.png", "01-packshot.png", None, False,
             "Studio packshot on a plain warm off-white background #FDFBF7, the whole cat tree "
             "from base to top perch, straight three quarter view, no room, no props, no cat."),
            ("02", "02-salon.png", "02-salon.png", "Il grimpe jusqu'à 143 cm.", True,
             "The cat tree standing against the white wall beside the boucle sofa, wide living "
             "room shot, the whole tree visible from base to top, the cat of image 4 lying on "
             "the top perch. Keep the scale honest: the top perch is at 143 cm, a little lower "
             "than the window handle."),
            ("03", "03-sisal.png", "07-sisal.png", "Des poteaux gainés de sisal.", True,
             "The cat of image 4 standing on its hind legs and scratching a green sisal band "
             "of one post, seen from the side, the cactus arm blurred behind."),
            ("04", "04-hamac.png", "06-niche.png", "Un hamac de 51 × 41 cm.", True,
             "The cat of image 4 curled up asleep in the green hammock of the tree, seen from "
             "slightly above, the posts around it."),
            ("05", "05-niche.png", "03-matiere.png", "Une niche à deux entrées.", False,
             "Close-up on the green cube niche of the tree, its round front opening and its "
             "side opening, the tan plush platform below, no cat."),
        ],
        "cotes": [("143 cm", "la hauteur"), ("55 × 45 cm", "la base"),
                  ("45 × 30 cm", "le perchoir du haut"), ("51 × 41 cm", "le hamac"),
                  ("30 × 30 × 25 cm", "la niche")],
        "note": "Cotes publiées par le fabricant sur son visuel coté, relevées le 2026-10-13.",
    },
}


def dossier_de(produit):
    return NICHE / "assets" / PRODUITS[produit]["dossier"]


def consigne(conf, slide):
    _cle, _f, _scene, texte, vivant, scene = slide
    n_locks = len(conf["locks"])
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = rendering reference from my own website: reproduce its light, palette, "
        "photographic style and mood. It shows a DIFFERENT product: copy the room and the "
        "light, never its shapes.",
        "Image 2 = the product, the only product that may appear: " + conf["decrit"] + ". Keep "
        "it EXACTLY identical, shape, colour, proportions, material and finish. Do not redesign "
        "it and never borrow a part from image 1.",
    ]
    if n_locks > 1:
        lignes.append("Image 3 = a second view of the same product, for its shape only.")
    if vivant:
        lignes.append(f"Image {n_locks + 2} = a real photograph of a cat: copy its irregular "
                      "fur, its undercoat, its asymmetric whiskers and the photographic grain. "
                      "One single cat.")
        scene = scene.replace("image 4", f"image {n_locks + 2}")
    lignes += [f"Scene: {DECOR}.", scene]
    lignes.append(GRAVURE.format(texte=texte) if texte else "No text at all in the image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from the attached "
        "images: the supplier photos carry English captions and dimension lines, none of them "
        "may survive.",
        "No people in frame, neither men nor women, no hand, no silhouette.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


def generer(produit, cles=None):
    conf = PRODUITS[produit]
    dossier = dossier_de(produit)
    dossier.mkdir(parents=True, exist_ok=True)
    for slide in conf["slides"]:
        cle, fichier, scene, texte, vivant, _s = slide
        if cles and cle not in cles:
            continue
        sortie = dossier / fichier
        if sortie.exists():
            print(f"  {produit} {cle} deja la, passe", flush=True)
            continue
        refs = [SCENES / scene] + [REFS / l for l in conf["locks"]] + ([CHAT_REEL] if vivant else [])
        for r in refs:
            if not r.exists():
                raise SystemExit(f"reference absente : {r}")
        print(f"  {produit} {cle} -> {sortie.name}" + (f"  « {texte} »" if texte else "  (sans texte)"),
              flush=True)
        # Le 13/10, Chrome a ferme le websocket deux fois pendant `joindre`, AVANT
        # tout envoi : rien n'est parti, on peut reprendre sans payer deux rendus.
        # Une coupure apres `envoyer` n'est jamais reprise ici.
        for essai in range(3):
            c = _chat()
            try:
                c.fil_neuf()
                avant = c.compte_rendus()
                c.joindre([str(r) for r in refs])
                c.ecrire(consigne(conf, slide))
            except (ConnectionResetError, BrokenPipeError, OSError, SystemExit) as e:  # SystemExit : pieces jointes jamais affichees, rien n'est parti
                _ferme(c)
                print(f"    coupure avant envoi ({e}), essai {essai + 2}/3", flush=True)
                time.sleep(15)
                continue
            envoyer_avec_references(c, len(refs))
            break
        else:
            raise SystemExit(f"{produit} {cle} : trois coupures avant envoi")

        debut, pret = time.time(), False
        while time.time() - debut < ATTENTE_MAX:
            time.sleep(PAS)
            n = compte()
            if n is not None and n > avant:
                pret = True
                break
        if not pret:
            raise SystemExit(f"aucun rendu neuf au bout de {ATTENTE_MAX} s sur {produit} {cle} : "
                             "lire la fin du fil, le quota arrive comme un message texte")
        time.sleep(4)
        print("    ", tirer_rendu(sortie, consigne(conf, slide)[-120:]), flush=True)
        time.sleep(5)


def cotes(produit):
    """L'infographie des cotes, composee et non generee : un chiffre grave par le
    moteur peut deriver, et une cote fausse est un mensonge au sens du gate HALAL."""
    from PIL import Image, ImageDraw, ImageFont
    conf = PRODUITS[produit]
    dossier = dossier_de(produit)
    packshot = dossier / "01-packshot.png"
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
    x, y = int(cote * 0.55), int(cote * 0.245)
    for v, l in conf["cotes"]:
        d.line([(x, y), (cote - marge, y)], fill=(226, 215, 195), width=2)
        d.text((x, y + int(cote * 0.022)), v, font=valeur, fill=ENCRE)
        d.text((x, y + int(cote * 0.078)), l, font=libelle, fill=(122, 104, 85))
        y += int(cote * 0.118)
    mots, ligne, lignes = conf["note"].split(), "", []
    for m in mots:
        essai = (ligne + " " + m).strip()
        if d.textlength(essai, font=note) > cote - 2 * marge:
            lignes.append(ligne)
            ligne = m
        else:
            ligne = essai
    lignes.append(ligne)
    yn = cote - marge - len(lignes) * int(cote * 0.022)
    for l in lignes:
        d.text((marge, yn), l, font=note, fill=(122, 104, 85))
        yn += int(cote * 0.022)
    sortie = dossier / "06-cotes.png"
    pl.save(sortie)
    print("  cotes ->", sortie)


def main(argv):
    if "--plan" in argv:
        for p, conf in PRODUITS.items():
            print(p, "->", dossier_de(p))
            for s in conf["slides"]:
                print(f"   {s[0]} {s[1]:18} {'« ' + s[3] + ' »' if s[3] else '(sans texte)'}"
                      f"{'  + chat' if s[4] else ''}")
            print(f"   06 06-cotes.png        composee : {', '.join(v for v, _ in conf['cotes'])}")
        return
    reste = [a for a in argv if not a.startswith("--")]
    produits = [a for a in reste if a in PRODUITS] or list(PRODUITS)
    cles = [a for a in reste if a not in PRODUITS] or None
    if "--generer" in argv:
        for p in produits:
            generer(p, cles)
    if "--cotes" in argv:
        for p in produits:
            cotes(p)


if __name__ == "__main__":
    main(sys.argv[1:])
