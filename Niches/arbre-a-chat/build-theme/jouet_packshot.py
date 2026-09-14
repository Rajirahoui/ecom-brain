#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Passe GMC du 14/09 au soir : l'image principale du jouet (image_link du flux)
montrait cinq coloris alors que seul le rose est vendu. Decision de Raji :
recadrer le rose depuis la photo du fabricant (fait par PIL, fichier fourni en
argument), le televerser, le mettre en position 1, et reculer l'ancienne
photo en fin de galerie (elle reste : elle montre les cinq coloris du
fabricant, ce n'est pas un mensonge, ce n'est plus l'image du flux).
Usage :
    python3 jouet_packshot.py <fichier.png>            # dry-run : etat actuel
    python3 jouet_packshot.py <fichier.png> --ecrire   # televerse, attache, reordonne, relit
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from televerser_images import _multipart, M_STAGED  # noqa: E402

HANDLE = "jouet-a-macher-a-lherbe-a-chat"
ALT = "Jouet à mâcher rose garni d'herbe à chat, vue d'ensemble sur fond neutre"
SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "jouet-medias-avant.json"
LIRE = """query($h: String!) { productByHandle(handle: $h) { id
  media(first: 20) { nodes { id alt status ... on MediaImage { image { url width height } } } } } }"""
CREER = """mutation($id: ID!, $media: [CreateMediaInput!]!) { productCreateMedia(productId: $id, media: $media) {
  media { id status alt } mediaUserErrors { field message } } }"""
REORDONNER = """mutation($id: ID!, $moves: [MoveInput!]!) { productReorderMedia(id: $id, moves: $moves) {
  job { id } userErrors { field message } } }"""


def produit():
    return gql(LIRE, {"h": HANDLE})["data"]["productByHandle"]


def televerser(chemin: Path):
    octets = chemin.read_bytes()
    r = gql(M_STAGED, {"input": [{"resource": "IMAGE", "filename": chemin.name, "mimeType": "image/png",
                                  "httpMethod": "POST", "fileSize": str(len(octets))}]})
    d = r["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        raise SystemExit(f"stagedUploadsCreate : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(p["name"], p["value"]) for p in cible["parameters"]], chemin.name, octets, "image/png")
    return cible["resourceUrl"]


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    chemin, ecrire = Path(argv[0]), "--ecrire" in argv
    p = produit()
    medias = p["media"]["nodes"]
    print(f"{HANDLE} : {len(medias)} medias, position 1 = {medias[0]['image']['url'].split('/files/')[-1].split('?')[0]}")
    print(f"fichier a poser en 1 : {chemin.name}, {chemin.stat().st_size} octets")
    if not ecrire:
        print("dry-run : rien envoye. Relancer avec --ecrire.")
        return 0
    SAUVEGARDE.write_text(json.dumps(medias, ensure_ascii=False, indent=1), encoding="utf-8")
    ancien_premier = medias[0]["id"]

    ressource = televerser(chemin)
    r = gql(CREER, {"id": p["id"], "media": [{"originalSource": ressource, "mediaContentType": "IMAGE", "alt": ALT}]})
    d = r["data"]["productCreateMedia"]
    if d["mediaUserErrors"]:
        print("ERREUR productCreateMedia :", d["mediaUserErrors"])
        return 1
    nouveau = d["media"][0]["id"]
    for _ in range(30):  # le media se traite en arriere-plan
        etat = {m["id"]: m for m in produit()["media"]["nodes"]}
        if etat.get(nouveau, {}).get("status") == "READY":
            break
        time.sleep(2)
    else:
        print("ARRET : le nouveau media n'est pas READY apres 60 s")
        return 1
    n = len(etat)
    r = gql(REORDONNER, {"id": p["id"], "moves": [{"id": nouveau, "newPosition": "0"},
                                                  {"id": ancien_premier, "newPosition": str(n - 1)}]})
    d = r["data"]["productReorderMedia"]
    if d["userErrors"]:
        print("ERREUR productReorderMedia :", d["userErrors"])
        return 1
    time.sleep(3)
    apres = produit()["media"]["nodes"]
    ok = apres[0]["id"] == nouveau and apres[-1]["id"] == ancien_premier and len(apres) == len(medias) + 1
    img = apres[0]["image"]
    print(f"relecture : position 1 = {img['url'].split('/files/')[-1].split('?')[0]} {img['width']}x{img['height']}, "
          f"ancienne en position {len(apres)}, {len(apres)} medias -> {'OK' if ok else 'ECART'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
