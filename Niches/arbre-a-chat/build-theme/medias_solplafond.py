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

# Vert et brun passent a 252 le 2026-09-29 : leur chassis AMT0249 fait 230 a
# 252 cm. L'ancien handle redirige en 301.
HANDLES = {
    "vert": "arbre-a-chat-sol-plafond-252-cm-vert",
    "beige": "arbre-a-chat-sol-plafond-256-cm-beige",
    "brun": "arbre-a-chat-sol-plafond-252-cm-brun",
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

# Plus de filtre de statut : les trois fiches sont en ligne depuis le 25/09, et
# le filtre « draft » rendait une liste vide sans rien dire.
# Les alts de vert et brun suivent leur propre chassis et leur propre corde.
ALTS_COLORIS = {
    "vert": {
        "03-sisal.png": "Tronçon de sisal teinté vert sous un plateau en peluche sable de "
                        "l'arbre à chat sol-plafond à colonne verte",
        "05-hauteur.png": "Arbre à chat sol-plafond à colonne verte sur toute sa hauteur, "
                          "réglable de 230 à 252 cm",
        "09-synthese.png": "Synthèse de l'arbre à chat sol-plafond à colonne verte : sisal teinté "
                           "vert, 230 à 252 cm, 20,5 kg annoncés, sans perçage",
    },
    "brun": {
        "03-sisal.png": "Tronçons de sisal naturel sur un poteau en peluche brune de l'arbre à "
                        "chat sol-plafond brun",
        "05-hauteur.png": "Arbre à chat sol-plafond brun sur toute sa hauteur, réglable de 230 "
                          "à 252 cm",
        "09-synthese.png": "Synthèse de l'arbre à chat sol-plafond brun : sisal naturel, 230 à "
                           "252 cm, 20,5 kg annoncés, sans perçage",
    },
}

# Slide en ligne -> fichier qui la remplace, a la meme place dans la galerie.
REMPLACEMENTS = {
    "vert": {"03-sisal.png": "03-sisal-v2.png", "05-hauteur.png": "05-hauteur-v2.png",
             "09-synthese.png": "09-synthese-v2.png"},
    "brun": {"03-sisal.png": "03-sisal-v2.png", "05-hauteur.png": "05-hauteur-v2.png",
             "09-synthese.png": "09-synthese-v2.png"},
}


def alts(coloris):
    propres = ALTS_COLORIS.get(coloris, {})
    return [(nom, propres.get(nom, gabarit.format(c=COUL[coloris]))) for nom, gabarit in ALTS]


Q_LIRE = """{ products(first: 20, query: "handle:arbre-a-chat-sol-plafond-*") { nodes { id handle status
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


Q_UN = """query($id: ID!){ product(id:$id){ media(first:30){ nodes{ id alt } } } }"""


def ordonner(coloris, oid):
    """Remet la galerie dans l'ordre des alts attendus, puis relit pour verifier."""
    attendu = [a for _n, a in alts(coloris)]
    noeuds = gql(Q_UN, {"id": oid})["data"]["product"]["media"]["nodes"]
    par_alt = {n["alt"]: n["id"] for n in noeuds}
    absents = [a for a in attendu if a not in par_alt]
    if absents:
        sys.exit(f"[{coloris}] alts absents de la galerie : {absents}")
    moves = [{"id": par_alt[a], "newPosition": str(i)} for i, a in enumerate(attendu)]
    r = gql(M_REORDER, {"id": oid, "moves": moves})["data"]["productReorderMedia"]
    if r["userErrors"]:
        sys.exit(f"[{coloris}] ordre : {r['userErrors']}")
    import time
    for _ in range(10):
        lu = [n["alt"] for n in gql(Q_UN, {"id": oid})["data"]["product"]["media"]["nodes"]]
        if lu == attendu:
            print(f"  {coloris} : galerie dans l'ordre, {len(lu)} medias")
            return
        time.sleep(3)
    sys.exit(f"[{coloris}] la galerie n'est pas dans l'ordre apres reordonnancement : {lu}")


def remplacer():
    """Echange chaque slide fausse contre sa version corrigee, a la meme place.

    L'ancienne n'est detachee qu'une fois la nouvelle posee et ordonnee ; son
    identifiant et son URL sont consignes pour un retour arriere.
    """
    SAUVEGARDE.mkdir(exist_ok=True)
    registre = {}
    for coloris, fiche in fiches().items():
        table = REMPLACEMENTS.get(coloris)
        if not table:
            continue
        dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
        manquants = [n for n in table.values() if not (dossier / n).exists()]
        if manquants:
            sys.exit(f"[{coloris}] fichiers absents : {manquants}")
        noeuds = fiche["media"]["nodes"]
        prefixe = f"ch-{COLORIS[coloris]['dossier']}-"
        position = {}
        for i, n in enumerate(noeuds):
            url = ((n.get("image") or {}).get("url") or "").split("?")[0].rsplit("/", 1)[-1]
            for ancien in table:
                if url == prefixe + ancien:
                    position[ancien] = (i, n)
        absents = [a for a in table if a not in position]
        if absents:
            sys.exit(f"[{coloris}] slides en ligne introuvables : {absents}")
        attendus = dict(alts(coloris))
        media = [{"originalSource": stager(dossier / neuf, prefixe + neuf),
                  "mediaContentType": "IMAGE", "alt": attendus[ancien]}
                 for ancien, neuf in table.items()]
        d = gql(M_MEDIA, {"id": fiche["id"], "media": media})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{coloris}] medias : {d['userErrors']}")
        anciens_ids = {n["id"] for _i, n in position.values()}
        # L'ordre se pose APRES le detachement : calcule avant, sur treize medias
        # au lieu de dix, il faisait glisser la galerie (constate le 30/09).
        s = gql(M_SUPPR, {"id": fiche["id"], "mediaIds": list(anciens_ids)})["data"]["productDeleteMedia"]
        if s["userErrors"]:
            sys.exit(f"[{coloris}] detachement : {s['userErrors']}")
        ordonner(coloris, fiche["id"])
        registre[coloris] = [{"slide": a, "id": n["id"], "alt": n["alt"],
                              "url": (n.get("image") or {}).get("url")}
                             for a, (_i, n) in position.items()]
        print(f"  {coloris} : {len(media)} slides remplacees a leur place")
    (SAUVEGARDE / "slides-remplacees.json").write_text(
        json.dumps(registre, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if "--remplacer" in sys.argv:
        remplacer()
    elif "--ordonner" in sys.argv:
        for col, f in fiches().items():
            ordonner(col, f["id"])
    elif "--ecrire" in sys.argv:
        ecrire()
    else:
        lire()
