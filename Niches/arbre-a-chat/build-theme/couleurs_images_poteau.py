#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Decline en couleur les visuels du poteau restes ecrus.

  python3 couleurs_images_poteau.py --plan
  python3 couleurs_images_poteau.py --generer vert 02a-use
  python3 couleurs_images_poteau.py --generer vert            toutes ses images manquantes

Constat du 27/09, signale par Raji : sur une fiche de couleur, quatre visuels
montrent encore la corde ECRUE. Deux sont dans la galerie (le poteau use qu'on
devisse, l'insert filete), deux sont des images de bande (l'usure sur l'arbre,
l'insert face a son logement). Ils avaient ete televerses sous un nom colore,
mais le fichier venait du dossier ecru.

Montrer une corde que l'acheteur ne recevra pas est une description fausse, au
meme titre que le sisal teint en vert du cactus. Chaque fibre a donc sa version.

Deux references par generation : le visuel ecru pour la composition, la photo de
la fibre pour la corde. Le texte grave, quand il y en a un, est redemande a
l'identique : il ne depend pas de la couleur.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import DECOR, NICHE, _chat, _ferme, ATTENTE_MAX, PAS
from carrousel_solplafond import GRAVURE  # noqa: E402

ASSETS = NICHE / "assets"
REFS = NICHE / "refs" / "chat-p1-poteau" / "couleurs"

FIBRES = {
    "vert": ("chat-p1-poteau-vert", "sisal rope dyed green"),
    "brun": ("chat-p1-poteau-brun", "sisal rope dyed brown"),
    "jute": ("chat-p1-poteau-jute", "jute rope, tan coloured, with a visibly thicker strand than sisal"),
}

# cle, source ecru, texte grave a reprendre, consigne de scene
VISUELS = [
    ("02a-use", ASSETS / "chat-p1-poteau" / "sources" / "02a-use.png", None,
     "A hand unscrewing the worn post with a screwdriver, the rope frayed and torn open "
     "in its middle, the cat tree around it, herringbone oak floor."),
    ("03-insert", ASSETS / "chat-p1-poteau" / "03-insert.png", "Un insert fileté à chaque bout.",
     "Macro on the end cap of the post: the black disc, its M8 threaded socket, the steel "
     "rod laid beside it, the rope winding visible around the cylinder."),
    ("bande-usure", ASSETS / "sections" / "ch-p1-usure.webp", None,
     "Wide shot of the cat tree in the room, one of its posts worn through, the rope torn "
     "open and fraying, the other posts intact."),
    ("bande-compatibilite", ASSETS / "sections" / "ch-p1-compatibilite.webp", None,
     "The end of the post presented facing its socket on the cat tree platform, the black "
     "disc and the threaded hole aligned, shallow depth of field."),
]


def dossier(fibre):
    return ASSETS / FIBRES[fibre][0]


def consigne(fibre, texte, scene):
    corde = FIBRES[fibre][1]
    lignes = [
        "Use ONLY the two attached images.",
        "Image 1 = staging reference: reproduce its composition, camera angle, framing, lighting "
        "and mood as closely as possible. It is the same photograph, in another rope colour.",
        f"Image 2 = the rope that must appear: {corde}. Every piece of rope in the final image "
        "takes THIS colour and THIS fibre, including the rope of image 1. Nothing else changes: "
        "same post, same end caps, same hardware, same furniture, same room.",
        f"Scene: {scene}",
        f"Decor: {DECOR}.",
    ]
    lignes.append(GRAVURE.format(texte=texte) if texte else "No text at all in the image.")
    lignes += [
        "Remove any brand name, logo or watermark coming from the attached images.",
        "No woman in frame.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


def generer(fibre, cles=None):
    d = dossier(fibre)
    d.mkdir(parents=True, exist_ok=True)
    ref_fibre = REFS / f"{fibre}.jpg"
    if not ref_fibre.exists():
        raise SystemExit(f"reference de fibre absente : {ref_fibre}")
    for cle, source, texte, scene in VISUELS:
        if cles and cle not in cles:
            continue
        sortie = d / f"{cle}.png"
        if sortie.exists():
            print(f"  {fibre} {cle} deja la, passe")
            continue
        if not source.exists():
            raise SystemExit(f"source ecrue absente : {source}")
        print(f"  {fibre} {cle} -> {sortie.name}" + (f"  « {texte} »" if texte else ""), flush=True)
        c = _chat()
        c.fil_neuf()
        avant = c.compte_rendus()
        c.joindre([str(source), str(ref_fibre)])
        c.ecrire(consigne(fibre, texte, scene))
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
            raise SystemExit(f"aucun rendu neuf au bout de {ATTENTE_MAX} s : {fibre} {cle}")
        time.sleep(4)
        c = _chat()
        try:
            print("    ", c.dernier_rendu(sortie), flush=True)
        finally:
            _ferme(c)
        time.sleep(5)


if __name__ == "__main__":
    a = sys.argv[1:]
    fibres = [x for x in a if x in FIBRES] or list(FIBRES)
    cles = [x for x in a if x in [v[0] for v in VISUELS]] or None
    if "--plan" in a:
        for f in FIBRES:
            for cle, _s, _t, _sc in VISUELS:
                etat = "OK " if (dossier(f) / f"{cle}.png").exists() else "-> "
                print(f"  {etat}{f:5s} {cle}")
    elif "--generer" in a:
        for f in fibres:
            generer(f, cles)
    else:
        raise SystemExit(__doc__)
