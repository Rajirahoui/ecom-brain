#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la galerie generee du griffoir cactus sur sa fiche, et la relie aux variantes.

  python3 medias_cactus.py --lire     etat de la fiche
  python3 medias_cactus.py --ecrire   televerse, attache, ordonne, relie aux variantes,
                                      puis detache les photos fournisseur

Deux coloris de base vendus en VARIANTES, pas en fiches separees : chaque
variante recoit son packshot, pour que la vignette suive le choix du client.
Les photos fournisseur ne servent que de verrou (verrou 1 de la recette) et
sortent de la galerie ; leur identifiant est consigne avant de partir.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from carrousel_cactus import DOSSIER  # noqa: E402

PRODUIT = "gid://shopify/Product/15907249258879"
SAUVEGARDE = Path(__file__).parent / f"backup-cactus-{date.today().isoformat()}"

# Ordre de galerie : les deux coloris d'abord, le client choisit avant de lire.
ORDRE = [
    ("01-packshot-vert.png", "Griffoir cactus à base verte, vue d'ensemble sur fond clair"),
    ("02-packshot-jute.png", "Griffoir cactus à base jute, vue d'ensemble sur fond clair"),
    ("03-salon.png", "Griffoir cactus posé au sol près d'un canapé, trois troncs de hauteurs différentes"),
    ("04-base.png", "Base ronde de 40 cm du griffoir cactus, posée sur un parquet"),
    ("05-sisal.png", "Corde de sisal enroulée sur un tronc du griffoir cactus, détail de matière"),
    ("06-cotes.png", "Cotes du griffoir cactus : troncs de 83, 58 et 33 cm, base de 40 cm, 3,5 kg"),
    ("07-chat.png", "Chat dressé sur ses pattes arrière qui griffe le tronc le plus haut du griffoir cactus"),
]
# Le libelle de variante porte le code fournisseur : GN = base verte, BN = base jute.
PACKSHOT_VARIANTE = {"GN": "01-packshot-vert.png", "BN": "02-packshot-jute.png"}

Q_LIRE = """query($id: ID!) { product(id: $id) { id handle status
  media(first: 40) { nodes { id alt ... on MediaImage { image { url width } } } }
  variants(first: 20) { nodes { id title
    media(first: 5) { nodes { id alt } } } } } }"""

M_STAGED = """mutation($input: [StagedUploadInput!]!) {
  stagedUploadsCreate(input: $input) {
    stagedTargets { url resourceUrl parameters { name value } }
    userErrors { field message } } }"""

M_MEDIA = """mutation($id: ID!, $media: [CreateMediaInput!]!) {
  productUpdate(product: {id: $id}, media: $media) {
    product { id media(first: 40) { nodes { id alt } } }
    userErrors { field message } } }"""

M_REORDER = """mutation($id: ID!, $moves: [MoveInput!]!) {
  productReorderMedia(id: $id, moves: $moves) { userErrors { field message } } }"""

M_VARIANTE = """mutation($productId: ID!, $variants: [ProductVariantsBulkInput!]!) {
  productVariantsBulkUpdate(productId: $productId, variants: $variants) {
    productVariants { id title media(first: 3) { nodes { id } } }
    userErrors { field message } } }"""

M_SUPPR = """mutation($id: ID!, $mediaIds: [ID!]!) {
  productDeleteMedia(productId: $id, mediaIds: $mediaIds) {
    deletedMediaIds userErrors { field message } } }"""


def fiche():
    return gql(Q_LIRE, {"id": PRODUIT})["data"]["product"]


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
    f = fiche()
    print(f"{f['handle']}  {f['status']}  {len(f['media']['nodes'])} medias")
    for m in f["media"]["nodes"]:
        print(f"   {(m.get('image') or {}).get('width')}  {m['alt'] or '(sans alt)'}")
    for v in f["variants"]["nodes"]:
        noms = [n["alt"] or n["id"] for n in v["media"]["nodes"]]
        print(f"   variante {v['title'][:40]} -> {noms or 'aucune image'}")


def ecrire():
    f = fiche()
    manquants = [n for n, _a in ORDRE if not (DOSSIER / n).exists()]
    if manquants:
        sys.exit(f"galerie incomplete, il manque {manquants}")
    SAUVEGARDE.mkdir(exist_ok=True)
    anciens = [{"id": m["id"], "alt": m["alt"], "url": (m.get("image") or {}).get("url")}
               for m in f["media"]["nodes"]]

    media = [{"originalSource": stager(DOSSIER / n, f"ch-g6-cactus-{Path(n).stem}.png"),
              "mediaContentType": "IMAGE", "alt": a} for n, a in ORDRE]
    d = gql(M_MEDIA, {"id": PRODUIT, "media": media})["data"]["productUpdate"]
    if d["userErrors"]:
        sys.exit(f"medias : {d['userErrors']}")
    par_alt = {n["alt"]: n["id"] for n in d["product"]["media"]["nodes"]}
    attendu = [a for _n, a in ORDRE]
    moves = [{"id": par_alt[a], "newPosition": str(i)} for i, a in enumerate(attendu) if a in par_alt]
    r = gql(M_REORDER, {"id": PRODUIT, "moves": moves})["data"]["productReorderMedia"]
    if r["userErrors"]:
        sys.exit(f"ordre : {r['userErrors']}")
    print(f"  {len(media)} slides posees")

    alt_par_fichier = {n: a for n, a in ORDRE}
    variantes = []
    for v in f["variants"]["nodes"]:
        code = "GN" if "GN" in v["title"] else ("BN" if "BN" in v["title"] else None)
        if not code:
            continue
        mid = par_alt.get(alt_par_fichier[PACKSHOT_VARIANTE[code]])
        if mid:
            variantes.append({"id": v["id"], "mediaId": mid})
    if variantes:
        vr = gql(M_VARIANTE, {"productId": PRODUIT, "variants": variantes})["data"]["productVariantsBulkUpdate"]
        if vr["userErrors"]:
            sys.exit(f"variantes : {vr['userErrors']}")
        print(f"  {len(variantes)} variante(s) reliees a leur packshot")

    if anciens:
        s = gql(M_SUPPR, {"id": PRODUIT, "mediaIds": [a["id"] for a in anciens]})["data"]["productDeleteMedia"]
        if s["userErrors"]:
            sys.exit(f"detachement : {s['userErrors']}")
        print(f"  {len(anciens)} photo(s) fournisseur retiree(s)")
    (SAUVEGARDE / "medias-fournisseur-detaches.json").write_text(
        json.dumps({"produit": PRODUIT, "detaches": anciens}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(f"registre : {SAUVEGARDE / 'medias-fournisseur-detaches.json'}")


if __name__ == "__main__":
    ecrire() if "--ecrire" in sys.argv else lire()
