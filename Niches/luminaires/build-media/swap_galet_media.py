#!/usr/bin/env python3
"""Remplace les visuels lifestyle de la fiche Galet par la selection validee par Raji.

Les packshots sur fond blanc et la planche de cotes sont conserves.
Ordre final : les 13 decors dans l'ordre ORDRE ci-dessous, puis les packshots, puis les cotes.

Usage :
    python3 Niches/luminaires/build-media/swap_galet_media.py --dry-run
    python3 Niches/luminaires/build-media/swap_galet_media.py
"""
import argparse
import json
import mimetypes
import os
import pathlib
import sys
import time
import urllib.request
import uuid

SHOP = "sduiz1-1g.myshopify.com"
API = "2025-07"
PRODUCT_GID = "gid://shopify/Product/16022413279562"
VAULT = pathlib.Path(__file__).resolve().parents[3]
SERIE = VAULT / "Niches/luminaires/assets/carrousels/galet-selection-raji-2026-09-15"
# Ordre du carrousel, par prefixe de fichier. Arrete avec Raji le 2026-09-15 :
# le produit vu de pres ouvre la serie, les vues larges ferment.
ORDRE = ["05", "04", "03", "09", "06", "08", "01", "02", "10", "07", "12", "13", "11"]
# Un visuel conserve : packshot sur fond blanc ou planche de cotes.
GARDES = ("packshot", "dimensions")


def token():
    env = pathlib.Path(os.environ.get("SHOPIFY_ENV_FILE", pathlib.Path.home() / ".shopify-ecombrain.env"))
    for ligne in env.read_text().splitlines():
        if ligne.startswith("SHOPIFY_ACCESS_TOKEN="):
            return ligne.split("=", 1)[1].strip()
    sys.exit("SHOPIFY_ACCESS_TOKEN absent de %s — lancer _Scripts/shopify_token.sh" % env)


TOK = token()


def gql(query, variables=None):
    req = urllib.request.Request(
        "https://%s/admin/api/%s/graphql.json" % (SHOP, API),
        json.dumps({"query": query, "variables": variables or {}}).encode(),
        {"X-Shopify-Access-Token": TOK, "Content-Type": "application/json"},
    )
    rep = json.load(urllib.request.urlopen(req))
    if rep.get("errors"):
        sys.exit("GraphQL : %s" % rep["errors"])
    return rep["data"]


Q_MEDIA = """
query($id:ID!){ product(id:$id){ title media(first:50){ nodes{
  id ... on MediaImage { image { url altText } } } } } }
"""

M_STAGED = """
mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ field message } } }
"""

M_CREATE = """
mutation($id:ID!,$media:[CreateMediaInput!]!){ productCreateMedia(productId:$id,media:$media){
  media{ ... on MediaImage { id } } mediaUserErrors{ field message } } }
"""

M_REORDER = """
mutation($id:ID!,$moves:[MoveInput!]!){ productReorderMedia(id:$id,moves:$moves){
  job{ id done } userErrors{ field message } } }
"""

M_DELETE = """
mutation($id:ID!,$ids:[ID!]!){ productDeleteMedia(productId:$id,mediaIds:$ids){
  deletedMediaIds mediaUserErrors{ field message } } }
"""


def nom(noeud):
    url = (noeud.get("image") or {}).get("url") or ""
    return url.split("/")[-1].split("?")[0]


def envoyer(chemin):
    """Charge un fichier local vers le staging Shopify, rend son resourceUrl."""
    taille = chemin.stat().st_size
    mime = mimetypes.guess_type(chemin.name)[0] or "image/png"
    cible = gql(M_STAGED, {"input": [{
        "filename": chemin.name, "mimeType": mime,
        "httpMethod": "POST", "resource": "IMAGE", "fileSize": str(taille),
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

    req = urllib.request.Request(cible["url"], corps,
                                 {"Content-Type": "multipart/form-data; boundary=%s" % frontiere})
    urllib.request.urlopen(req).read()
    return cible["resourceUrl"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    par_prefixe = {p.name[:2]: p for p in SERIE.glob("*.png")}
    manquants = [k for k in ORDRE if k not in par_prefixe]
    if manquants:
        sys.exit("Fichiers absents de %s : %s" % (SERIE, manquants))
    if len(par_prefixe) != len(ORDRE):
        sys.exit("%d PNG dans %s, %d dans ORDRE." % (len(par_prefixe), SERIE, len(ORDRE)))
    nouveaux = [par_prefixe[k] for k in ORDRE]

    media = gql(Q_MEDIA, {"id": PRODUCT_GID})["product"]["media"]["nodes"]
    gardes = [m for m in media if any(g in nom(m) for g in GARDES)]
    remplaces = [m for m in media if m not in gardes]

    print("Produit : %d visuels — %d conserves, %d remplaces par %d neufs"
          % (len(media), len(gardes), len(remplaces), len(nouveaux)))
    for m in remplaces:
        print("  retire   %s" % nom(m))
    for m in gardes:
        print("  conserve %s" % nom(m))
    for n, p in enumerate(nouveaux, 1):
        print("  position %-2d %s" % (n, p.name))
    if args.dry_run:
        return

    entrees = []
    for p in nouveaux:
        entrees.append({"originalSource": envoyer(p), "mediaContentType": "IMAGE",
                        "alt": "Applique murale en verre Estrora — %s" % p.stem})
        print("charge %s" % p.name)

    cree = gql(M_CREATE, {"id": PRODUCT_GID, "media": entrees})["productCreateMedia"]
    if cree["mediaUserErrors"]:
        sys.exit("productCreateMedia : %s" % cree["mediaUserErrors"])
    ids_neufs = [m["id"] for m in cree["media"]]
    print("%d visuels crees" % len(ids_neufs))

    # Shopify traite les images en asynchrone : laisser le temps au media d'exister.
    time.sleep(10)

    supprime = gql(M_DELETE, {"id": PRODUCT_GID, "ids": [m["id"] for m in remplaces]})["productDeleteMedia"]
    if supprime["mediaUserErrors"]:
        sys.exit("productDeleteMedia : %s" % supprime["mediaUserErrors"])
    print("%d visuels supprimes" % len(supprime["deletedMediaIds"]))

    ordre = ids_neufs + [m["id"] for m in gardes]
    moves = [{"id": mid, "newPosition": str(i)} for i, mid in enumerate(ordre)]
    reordonne = gql(M_REORDER, {"id": PRODUCT_GID, "moves": moves})["productReorderMedia"]
    if reordonne["userErrors"]:
        sys.exit("productReorderMedia : %s" % reordonne["userErrors"])
    print("ordre applique : %d decors, puis %d visuels conserves" % (len(ids_neufs), len(gardes)))


if __name__ == "__main__":
    main()
