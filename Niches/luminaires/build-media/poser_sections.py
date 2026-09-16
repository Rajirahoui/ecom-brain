#!/usr/bin/env python3
"""Branche les sections « Le rendu, chez vous » et « L'installation » d'un produit.

Le dossier doit contenir des PNG nommes `rendu-XX-*.png` et `inst-XX-*.png`, plus
un `alts.json` qui donne le texte alternatif de chaque fichier.

Les images sont televersees dans les Fichiers Shopify, puis referencees par les
metachamps `custom.photos_design` (rendu) et `custom.photos_installation` (pose).
Ce sont les deux sources lues par les blocs `estrora-rendu` et `estrora-installation`.

Usage :
    python3 Niches/luminaires/build-media/poser_sections.py <handle> <dossier> [--collection <handle>] [--dry-run]
"""
import argparse
import json
import mimetypes
import pathlib
import sys
import time
import urllib.request
import uuid

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_STAGED, gql  # noqa: E402

Q_PRODUIT = """
query($h:String!){ productByHandle(handle:$h){ id title
  collections(first:20){ nodes{ handle } } } }
"""

M_FICHIERS = """
mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){
  files{ id fileStatus alt ... on MediaImage { image { url } } }
  userErrors{ field message } } }
"""

Q_STATUT = """
query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage { id fileStatus } } }
"""

M_METACHAMPS = """
mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }
"""

M_COLLECTION = """
mutation($id:ID!,$ids:[ID!]!){ collectionAddProducts(id:$id, productIds:$ids){
  collection{ handle productsCount{count} } userErrors{ field message } } }
"""

Q_COLLECTION = """
query($h:String!){ collectionByHandle(handle:$h){ id handle title } }
"""


def televerser(chemin, alt):
    """Met un fichier local dans les Fichiers Shopify, rend son id."""
    mime = mimetypes.guess_type(chemin.name)[0] or "image/png"
    cible = gql(M_STAGED, {"input": [{
        "filename": chemin.name, "mimeType": mime,
        "httpMethod": "POST", "resource": "FILE", "fileSize": str(chemin.stat().st_size),
    }]})["stagedUploadsCreate"]
    if cible["userErrors"]:
        sys.exit("stagedUploadsCreate : %s" % cible["userErrors"])
    cible = cible["stagedTargets"][0]

    frontiere = "----ecombrain%s" % uuid.uuid4().hex
    corps = b""
    for p in cible["parameters"]:
        corps += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n"
                  % (frontiere, p["name"], p["value"])).encode()
    corps += ("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\n"
              "Content-Type: %s\r\n\r\n" % (frontiere, chemin.name, mime)).encode()
    corps += chemin.read_bytes() + ("\r\n--%s--\r\n" % frontiere).encode()
    urllib.request.urlopen(urllib.request.Request(
        cible["url"], corps, {"Content-Type": "multipart/form-data; boundary=%s" % frontiere})).read()

    rep = gql(M_FICHIERS, {"files": [{
        "originalSource": cible["resourceUrl"], "contentType": "IMAGE", "alt": alt,
    }]})["fileCreate"]
    if rep["userErrors"]:
        sys.exit("fileCreate : %s" % rep["userErrors"])
    return rep["files"][0]["id"]


def attendre(ids, patience=90):
    """Shopify traite les fichiers en asynchrone : un metachamp pose trop tot pointe dans le vide."""
    debut = time.time()
    while time.time() - debut < patience:
        etats = gql(Q_STATUT, {"ids": ids})["nodes"]
        if all(n and n["fileStatus"] == "READY" for n in etats):
            return True
        time.sleep(4)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("dossier")
    ap.add_argument("--collection", help="handle d'une collection ou ajouter le produit")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    source = pathlib.Path(args.dossier)
    alts = json.loads((source / "alts.json").read_text()) if (source / "alts.json").exists() else {}
    rendu = sorted(source.glob("rendu-*.png"))
    inst = sorted(source.glob("inst-*.png"))
    if not rendu and not inst:
        sys.exit("Aucun fichier rendu-*.png ni inst-*.png dans %s" % source)

    produit = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)
    deja = [c["handle"] for c in produit["collections"]["nodes"]]

    print("%s" % produit["title"])
    print("  rendu        : %s" % [f.name for f in rendu])
    print("  installation : %s" % [f.name for f in inst])
    print("  collections  : %s" % deja)
    if args.collection:
        print("  a ajouter    : %s%s" % (args.collection, " (deja dedans)" if args.collection in deja else ""))
    if args.dry_run:
        return

    if args.collection and args.collection not in deja:
        col = gql(Q_COLLECTION, {"h": args.collection})["collectionByHandle"]
        if not col:
            sys.exit("Collection introuvable : %s" % args.collection)
        rep = gql(M_COLLECTION, {"id": col["id"], "ids": [produit["id"]]})["collectionAddProducts"]
        if rep["userErrors"]:
            sys.exit("collectionAddProducts : %s" % rep["userErrors"])
        print("ajoute a %s (%d produits)" % (rep["collection"]["handle"], rep["collection"]["productsCount"]["count"]))

    metachamps = []
    for cle, fichiers in (("photos_design", rendu), ("photos_installation", inst)):
        if not fichiers:
            continue
        ids = []
        for f in fichiers:
            ids.append(televerser(f, alts.get(f.name, produit["title"])))
            print("televerse %s" % f.name)
        if not attendre(ids):
            sys.exit("Fichiers encore en traitement pour %s, metachamp non pose." % cle)
        metachamps.append({"ownerId": produit["id"], "namespace": "custom", "key": cle,
                           "type": "list.file_reference", "value": json.dumps(ids)})

    rep = gql(M_METACHAMPS, {"m": metachamps})["metafieldsSet"]
    if rep["userErrors"]:
        sys.exit("metafieldsSet : %s" % rep["userErrors"])
    print("metachamps poses : %s" % [m["key"] for m in rep["metafields"]])


if __name__ == "__main__":
    main()
