"""Images d'ambiance Calinuage (visuels/ambiance) televersees dans Fichiers par stagedUploadsCreate + fileCreate.

Noms neutres (aucun age dans l'URL), JPG d'origine (jamais webp : le CDN ne le negocie pas).
Les sections les referencent en shopify://shop_images/<nom>.
Usage : python3 donnees/images.py
"""
import json
import sys
import time
import urllib.request
import uuid
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
AMBIANCE = ICI.parent / "visuels" / "ambiance"


def images_attendues():
    return [
        ("cal-hero.jpg", "cal-castelet.jpg", "Un doudou ourson crème posé dans un berceau blanc, devant un mur bleu ciel"),
        ("cal-chambre.jpg", "cal-chambre.jpg", "Un doudou ourson crème posé dans un berceau blanc"),
        ("cal-age-0-12.jpg", "cal-premiers-calins.jpg", "Un doudou plat lapin posé sur une couverture tricotée blanche"),
        ("cal-age-1-3.jpg", "cal-compagnon-sieste.jpg", "Un doudou ourson sur un petit oreiller à l’heure de la sieste"),
        ("cal-age-3-6.jpg", "cal-ami-aventures.jpg", "Un ourson en peluche à l’entrée d’une petite tente de jeu, avec des livres"),
        ("cal-coffret.jpg", "cal-coffret.jpg", "Coffret ouvert avec un doudou ourson, un plaid bébé bleu ciel plié et une carte"),
        ("cal-double.jpg", "cal-double.jpg", "Deux doudous ourson identiques, l’un sur l’oreiller du lit, l’autre dans un petit sac à dos"),
    ]


def _multipart(champs, nom_fichier, contenu, type_mime):
    borne = uuid.uuid4().hex
    corps = b""
    for k, v in champs:
        corps += f"--{borne}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    corps += (f"--{borne}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{nom_fichier}\"\r\n"
              f"Content-Type: {type_mime}\r\n\r\n").encode() + contenu + f"\r\n--{borne}--\r\n".encode()
    return corps, f"multipart/form-data; boundary={borne}"


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    deja = graphql(env, '{ files(first: 100, query: "media_type:IMAGE") { nodes { ... on MediaImage { image { url } } } } }',
                   transport=transport)["data"]["files"]["nodes"]
    urls = " ".join((n.get("image") or {}).get("url", "") for n in deja)
    for src, nom, alt in images_attendues():
        if f"/{nom.rsplit('.', 1)[0]}" in urls:
            print("deja en ligne :", nom)
            continue
        contenu = (AMBIANCE / src).read_bytes()
        cible = graphql(env, """mutation($i: [StagedUploadInput!]!) { stagedUploadsCreate(input: $i) {
          stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }""",
                        {"i": [{"filename": nom, "mimeType": "image/jpeg", "resource": "FILE", "httpMethod": "POST"}]},
                        transport=transport)["data"]["stagedUploadsCreate"]
        if cible["userErrors"]:
            raise RuntimeError(cible["userErrors"])
        t = cible["stagedTargets"][0]
        corps, ctype = _multipart([(p["name"], p["value"]) for p in t["parameters"]], nom, contenu, "image/jpeg")
        urllib.request.urlopen(urllib.request.Request(t["url"], data=corps, headers={"Content-Type": ctype}), timeout=120).read()
        rep = graphql(env, """mutation($f: [FileCreateInput!]!) { fileCreate(files: $f) { files { id fileStatus } userErrors { field message } } }""",
                      {"f": [{"originalSource": t["resourceUrl"], "alt": alt, "contentType": "IMAGE", "filename": nom}]},
                      transport=transport)["data"]["fileCreate"]
        if rep["userErrors"]:
            raise RuntimeError(f"{nom} : {rep['userErrors']}")
        print("televersee :", nom)
        time.sleep(1)


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
