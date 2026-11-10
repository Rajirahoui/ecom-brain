#!/usr/bin/env python3
"""Pose la video de section d'une fiche produit Estrora.

La video va dans les Fichiers de la boutique (pas dans le carrousel), puis dans le
metachamp produit `custom.video_section`, lu par le bloc `estrora-video`. Le gabarit
produit est commun a toutes les fiches : la video ne peut pas vivre dans les reglages
du bloc sans s'imposer a tout le catalogue. Une fiche sans metachamp n'affiche rien.

Shopify traite une video en asynchrone : on attend qu'elle soit READY avant de la
poser, sinon le metachamp pointe vers un fichier qui ne se lit pas encore.

Usage :
    python3 Niches/luminaires/build-media/poser_video_section.py <handle> <video.mp4> \\
        --alt "texte alternatif" [--dry-run]
"""
import argparse
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ajouter_video import envoyer_video  # noqa: E402
from swap_galet_media import gql  # noqa: E402

DEFINITION = {
    "name": "Vidéo de section", "namespace": "custom", "key": "video_section",
    "type": "file_reference", "ownerType": "PRODUCT",
    "description": "Vidéo 16:9 affichée en grand sous la fiche, par le bloc « Estrora — vidéo ».",
    "validations": [{"name": "file_type_options", "value": "[\"Video\"]"}],
}

Q_DEFS = """{ metafieldDefinitions(first:100, ownerType:PRODUCT, namespace:"custom"){ nodes{ key } } }"""
M_DEF = """
mutation($d:MetafieldDefinitionInput!){ metafieldDefinitionCreate(definition:$d){
  createdDefinition{ key } userErrors{ field message } } }
"""
Q_PRODUIT = """
query($h:String!){ productByHandle(handle:$h){ id title status
  metafield(namespace:"custom", key:"video_section"){ value } } }
"""
M_FICHIER = """
mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){
  files{ id fileStatus } userErrors{ field message } } }
"""
Q_STATUT = """query($id:ID!){ node(id:$id){ ... on Video { fileStatus
  sources{ url width height format } } } }"""
M_SET = """
mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key value } userErrors{ field message } } }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("video")
    ap.add_argument("--alt", default="")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    video = pathlib.Path(args.video)
    if not video.is_file():
        sys.exit("Video introuvable : %s" % video)
    produit = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)

    existantes = {n["key"] for n in gql(Q_DEFS)["metafieldDefinitions"]["nodes"]}
    print("%s (%s)" % (produit["title"], produit["status"]))
    print("  definition custom.video_section : %s" % ("deja la" if "video_section" in existantes else "a creer"))
    print("  metachamp actuel : %s" % ((produit["metafield"] or {}).get("value") or "vide"))
    print("  envoie %s (%.1f Mo)" % (video.name, video.stat().st_size / 1e6))
    if args.dry_run:
        return

    if "video_section" not in existantes:
        rep = gql(M_DEF, {"d": DEFINITION})["metafieldDefinitionCreate"]
        if rep["userErrors"]:
            sys.exit("metafieldDefinitionCreate : %s" % rep["userErrors"])

    source = envoyer_video(video)
    rep = gql(M_FICHIER, {"f": [{"originalSource": source, "contentType": "VIDEO", "alt": args.alt}]})["fileCreate"]
    if rep["userErrors"]:
        sys.exit("fileCreate : %s" % rep["userErrors"])
    vid = rep["files"][0]["id"]
    print("fichier cree : %s" % vid)

    for _ in range(60):
        noeud = gql(Q_STATUT, {"id": vid})["node"]
        if noeud["fileStatus"] in ("READY", "FAILED"):
            break
        time.sleep(5)
    print("statut : %s" % noeud["fileStatus"])
    if noeud["fileStatus"] != "READY":
        sys.exit("La video n'est pas prete, metachamp non pose.")
    for s in noeud["sources"]:
        print("  source %s %sx%s" % (s["format"], s["width"], s["height"]))

    rep = gql(M_SET, {"m": [{"ownerId": produit["id"], "namespace": "custom", "key": "video_section",
                             "type": "file_reference", "value": vid}]})["metafieldsSet"]
    if rep["userErrors"]:
        sys.exit("metafieldsSet : %s" % rep["userErrors"])
    print("metachamp pose : custom.video_section = %s" % rep["metafields"][0]["value"])


if __name__ == "__main__":
    main()
