#!/usr/bin/env python3
"""Ajoute une video a une fiche produit Estrora et la place a une position du carrousel.

Shopify traite une video en asynchrone : on attend qu'elle soit READY avant de la
deplacer, sinon productReorderMedia la laisse a la fin sans erreur.

Usage :
    python3 Niches/luminaires/build-media/ajouter_video.py <handle> <video.mp4> \\
        --position 2 --alt "texte alternatif" [--dry-run]
"""
import argparse
import pathlib
import sys
import time
import urllib.request
import uuid

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_REORDER, M_STAGED, gql  # noqa: E402

Q_PRODUIT = """
query($handle:String!){ productByHandle(handle:$handle){ id title status media(first:50){ nodes{
  id alt mediaContentType status ... on MediaImage { image { url } } } } } }
"""

M_CREATE_VIDEO = """
mutation($id:ID!,$media:[CreateMediaInput!]!){ productCreateMedia(productId:$id,media:$media){
  media{ id status } mediaUserErrors{ field message } } }
"""

Q_STATUT = """query($id:ID!){ node(id:$id){ ... on Video { id status } } }"""


def envoyer_video(chemin):
    """Charge une video locale vers le staging Shopify, rend son resourceUrl."""
    cible = gql(M_STAGED, {"input": [{
        "filename": chemin.name, "mimeType": "video/mp4",
        "httpMethod": "POST", "resource": "VIDEO", "fileSize": str(chemin.stat().st_size),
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
              "Content-Type: video/mp4\r\n\r\n" % (frontiere, chemin.name)).encode()
    corps += chemin.read_bytes() + ("\r\n--%s--\r\n" % frontiere).encode()

    req = urllib.request.Request(cible["url"], corps,
                                 {"Content-Type": "multipart/form-data; boundary=%s" % frontiere})
    urllib.request.urlopen(req).read()
    return cible["resourceUrl"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("video")
    ap.add_argument("--position", type=int, default=2, help="position voulue, 1 = premiere")
    ap.add_argument("--alt", default="")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    video = pathlib.Path(args.video)
    if not video.is_file():
        sys.exit("Video introuvable : %s" % video)
    produit = gql(Q_PRODUIT, {"handle": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)
    media = produit["media"]["nodes"]

    print("%s (%s) — %d medias en place" % (produit["title"], produit["status"], len(media)))
    print("  ajoute %s (%.1f Mo) en position %d" % (video.name, video.stat().st_size / 1e6, args.position))
    if args.dry_run:
        return

    source = envoyer_video(video)
    cree = gql(M_CREATE_VIDEO, {"id": produit["id"], "media": [{
        "originalSource": source, "mediaContentType": "VIDEO", "alt": args.alt}]})["productCreateMedia"]
    if cree["mediaUserErrors"]:
        sys.exit("productCreateMedia : %s" % cree["mediaUserErrors"])
    vid = cree["media"][0]["id"]
    print("video creee : %s" % vid)

    for _ in range(60):
        statut = gql(Q_STATUT, {"id": vid})["node"]["status"]
        if statut in ("READY", "FAILED"):
            break
        time.sleep(5)
    print("statut : %s" % statut)
    if statut != "READY":
        sys.exit("La video n'est pas prete, ordre non applique.")

    rep = gql(M_REORDER, {"id": produit["id"], "moves": [
        {"id": vid, "newPosition": str(args.position - 1)}]})["productReorderMedia"]
    if rep["userErrors"]:
        sys.exit("productReorderMedia : %s" % rep["userErrors"])
    time.sleep(3)

    for n, m in enumerate(gql(Q_PRODUIT, {"handle": args.handle})["productByHandle"]["media"]["nodes"], 1):
        nom = ((m.get("image") or {}).get("url") or "").split("/")[-1].split("?")[0] or m["mediaContentType"]
        print("%-3d %-36s %s" % (n, nom, m["status"]))


if __name__ == "__main__":
    main()
