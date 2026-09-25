#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose les galeries generees des trois sol-plafond 256 cm sur leurs fiches.

  python3 medias_solplafond.py --lire       etat des trois galeries
  python3 medias_solplafond.py --ecrire     televerse, attache, ordonne, detache les photos fournisseur

Verrou 1 de la recette : les photos fournisseur ne servent que de verrou, aucune
ne reste dans la galerie. Celles qui y sont aujourd'hui sont detachees APRES que
les dix slides generees soient en place, et leur identifiant est consigne dans
`backup-solplafond-<date>/` pour pouvoir revenir en arriere.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from carrousel_solplafond import COLORIS, NICHE  # noqa: E402

SAUVEGARDE = Path(__file__).parent / f"backup-solplafond-{date.today().isoformat()}"

HANDLES = {
    "vert": "arbre-a-chat-sol-plafond-256-cm-vert",
    "beige": "arbre-a-chat-sol-plafond-256-cm-beige",
    "brun": "arbre-a-chat-sol-plafond-256-cm-brun",
}
COUL = {"vert": "à colonne verte", "beige": "beige", "brun": "brun"}

ALTS = [
    ("01-packshot.png", "Arbre à chat sol-plafond {c}, vue d'ensemble sur fond clair"),
    ("02-salon.png", "Arbre à chat sol-plafond {c} calé du sol au plafond dans un salon, un chat sur un plateau"),
    ("03-sisal.png", "Poteaux gainés de sisal de l'arbre à chat sol-plafond {c}, détail de matière"),
    ("04-calage.png", "Embouts de calage de l'arbre à chat sol-plafond {c} contre le plafond, sans perçage"),
    ("05-hauteur.png", "Arbre à chat sol-plafond {c} sur toute sa hauteur, réglable de 237 à 256 cm"),
    ("06-niche.png", "Chat installé dans la niche fermée de l'arbre à chat sol-plafond {c}"),
    ("07-griffes.png", "Chat qui griffe un poteau de sisal de l'arbre à chat sol-plafond {c}"),
    ("08-hamac.png", "Chat endormi dans le hamac haut de l'arbre à chat sol-plafond {c}"),
    ("09-synthese.png", "Synthèse de l'arbre à chat sol-plafond {c} : sisal naturel, 237 à 256 cm, "
                        "20,5 kg annoncés, sans perçage"),
    ("10-carton.png", "Carton de livraison d'un arbre à chat Chateliers posé dans une entrée"),
]

Q_LIRE = """{ products(first: 20, query: "status:draft") { nodes { id handle status
  media(first: 30) { nodes { id alt ... on MediaImage { image { url width } } } } } } }"""

M_STAGED = """mutation($input: [StagedUploadInput!]!) {
  stagedUploadsCreate(input: $input) {
    stagedTargets { url resourceUrl parameters { name value } }
    userErrors { field message } } }"""

M_MEDIA = """mutation($id: ID!, $media: [CreateMediaInput!]!) {
  productUpdate(product: {id: $id}, media: $media) {
    product { id media(first: 30) { nodes { id alt } } }
    userErrors { field message } } }"""

M_REORDER = """mutation($id: ID!, $moves: [MoveInput!]!) {
  productReorderMedia(id: $id, moves: $moves) { userErrors { field message } } }"""

M_SUPPR = """mutation($id: ID!, $mediaIds: [ID!]!) {
  productDeleteMedia(productId: $id, mediaIds: $mediaIds) {
    deletedMediaIds userErrors { field message } } }"""


def fiches():
    par_handle = {n["handle"]: n for n in gql(Q_LIRE)["data"]["products"]["nodes"]}
    return {c: par_handle[h] for c, h in HANDLES.items() if h in par_handle}


def stager(chemin, nom_distant):
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    d = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/png",
                                  "resource": "IMAGE", "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(p["name"], p["value"]) for p in cible["parameters"]],
               nom_distant, octets, "image/png")
    return cible["resourceUrl"]


def lire():
    for c, f in fiches().items():
        print(f"{c:6s} {f['handle']}  {len(f['media']['nodes'])} medias")
        for m in f["media"]["nodes"]:
            larg = (m.get("image") or {}).get("width")
            print(f"       {larg}  {m['alt']}")


def ecrire():
    SAUVEGARDE.mkdir(exist_ok=True)
    registre = {}
    for coloris, fiche in fiches().items():
        dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
        manquants = [n for n, _a in ALTS if not (dossier / n).exists()]
        if manquants:
            sys.exit(f"[{coloris}] galerie incomplete, il manque {manquants}")
        anciens = [{"id": m["id"], "alt": m["alt"],
                    "url": (m.get("image") or {}).get("url")} for m in fiche["media"]["nodes"]]
        registre[coloris] = {"handle": fiche["handle"], "detaches": anciens}

        media = []
        for nom, gabarit in ALTS:
            nom_distant = f"ch-{COLORIS[coloris]['dossier']}-{Path(nom).stem}.png"
            media.append({"originalSource": stager(dossier / nom, nom_distant),
                          "mediaContentType": "IMAGE",
                          "alt": gabarit.format(c=COUL[coloris])})
        d = gql(M_MEDIA, {"id": fiche["id"], "media": media})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{coloris}] medias : {d['userErrors']}")
        noeuds = d["product"]["media"]["nodes"]
        par_alt = {n["alt"]: n["id"] for n in noeuds}
        attendu = [m["alt"] for m in media]
        moves = [{"id": par_alt[a], "newPosition": str(i)}
                 for i, a in enumerate(attendu) if a in par_alt]
        r = gql(M_REORDER, {"id": fiche["id"], "moves": moves})["data"]["productReorderMedia"]
        if r["userErrors"]:
            sys.exit(f"[{coloris}] ordre : {r['userErrors']}")
        if anciens:
            s = gql(M_SUPPR, {"id": fiche["id"],
                              "mediaIds": [a["id"] for a in anciens]})["data"]["productDeleteMedia"]
            if s["userErrors"]:
                sys.exit(f"[{coloris}] detachement : {s['userErrors']}")
        print(f"  {coloris} : {len(media)} slides posees, {len(anciens)} photo(s) fournisseur retiree(s)")
    (SAUVEGARDE / "medias-fournisseur-detaches.json").write_text(
        json.dumps(registre, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"registre : {SAUVEGARDE / 'medias-fournisseur-detaches.json'}")


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        ecrire()
    else:
        lire()
