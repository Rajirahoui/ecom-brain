#!/usr/bin/env python3
"""PROTOTYPE (test du 2026-10-06, conservé comme référence pour lsc_shopify.py) — crée la fiche « Valise de transport à roulettes pour chat »
sur le-sac-chat (xsag03-1j) en BROUILLON. Prototype de l'étape « création » du futur robot.

Usage : python3 creer_fiche.py [--dry-run]
"""
import json
import mimetypes
import os
import sys
import uuid
import urllib.request

from gql import gql

DRY = "--dry-run" in sys.argv
DOSSIER = "/Users/redle/Desktop/Ecom Brain/Niches/le-sac-chat/fiches-auto/valise-de-transport-a-roulettes-pour-chat"
REF = "/Users/redle/Desktop/Ecom Brain/Niches/le-sac-chat/refs/ae-1005007635558390"
TITRE = "Valise de transport à roulettes pour chat"
HANDLE = "valise-de-transport-a-roulettes-pour-chat"

IMAGES = [  # ordre fixe de la galerie le-sac-chat (dossier final/, renommé le 2026-10-06)
    (f"{DOSSIER}/final/01-packshot-fond-blanc.png", f"{TITRE} - vue principale"),
    (f"{DOSSIER}/final/02-fini-la-lutte-veterinaire.png", f"Fini la lutte avant le vétérinaire - {TITRE}"),
    (f"{DOSSIER}/final/03-dimensions.png", f"Dimensions de la {TITRE} - 60 x 39 x 44 cm"),
    (f"{DOSSIER}/final/04-roulettes-poignee-telescopique.png", f"Roulettes et poignée télescopique - {TITRE}"),
    (f"{DOSSIER}/final/05-air-frais-constant.png", f"Air frais constant - {TITRE}"),
    (f"{DOSSIER}/final/06-ouverture-par-le-dessus.png", f"Ouverture par le dessus - {TITRE}"),
    (f"{DOSSIER}/final/07-chariot-detachable.png", f"Chariot détachable - {TITRE}"),
]

DESCRIPTION = open(f"{DOSSIER}/description.html", encoding="utf-8").read()
SEO_DESC = ("Valise de transport à roulettes pour chat jusqu’à 15 kg : poignée télescopique de 85 cm, "
            "filets d’aération, ouverture par le dessus et chariot détachable.")
PRIX = "190.99"  # 63,39 € (coloris gris, AliExpress 1005007635558390, relevé le 2026-10-06) x 3 = 190,17 -> ,99 au-dessus
COLLECTIONS = ["gid://shopify/Collection/698322059604",   # tous-nos-sacs
               "gid://shopify/Collection/698336018772"]   # sac-de-transport-pour-chat-xxl
PUBLICATIONS = ["gid://shopify/Publication/317195878740",  # Boutique en ligne
                "gid://shopify/Publication/319769772372",  # Google & YouTube
                "gid://shopify/Publication/321296335188",  # Inbox
                "gid://shopify/Publication/324146364756",  # Pinterest
                "gid://shopify/Publication/343217701204"]  # Facebook & Instagram


def stop(msg, rep=None):
    print("ERREUR :", msg)
    if rep is not None:
        print(json.dumps(rep, ensure_ascii=False, indent=1))
    sys.exit(1)


def verifier_sources():
    for chemin, alt in IMAGES:
        if not os.path.isfile(chemin):
            stop(f"image absente : {chemin}")
        if "�" in alt:
            stop(f"alt corrompu : {alt}")
    print(f"7 images présentes, description {len(DESCRIPTION)} caractères, méta {len(SEO_DESC)} caractères")


def deja_la():
    r = gql('query($q:String!){ products(first:5, query:$q){ nodes { id handle status } } }',
            {"q": f"handle:{HANDLE}"})
    return r["data"]["products"]["nodes"]


def televerser(chemin):
    nom = os.path.basename(chemin)
    mime = mimetypes.guess_type(nom)[0] or "image/png"
    r = gql("""mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){
               stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ field message } } }""",
            {"i": [{"resource": "IMAGE", "filename": nom, "mimeType": mime, "httpMethod": "POST",
                    "fileSize": str(os.path.getsize(chemin))}]})
    res = r.get("data", {}).get("stagedUploadsCreate") or {}
    if r.get("errors") or res.get("userErrors"):
        stop(f"stagedUploadsCreate {nom}", r)
    cible = res["stagedTargets"][0]
    limite = "----" + uuid.uuid4().hex
    corps = b""
    for p in cible["parameters"]:
        corps += f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
    corps += (f'--{limite}\r\nContent-Disposition: form-data; name="file"; filename="{nom}"\r\n'
              f"Content-Type: {mime}\r\n\r\n").encode() + open(chemin, "rb").read() + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(cible["url"], data=corps,
                                 headers={"Content-Type": f"multipart/form-data; boundary={limite}"})
    with urllib.request.urlopen(req, timeout=120) as rep:
        if rep.status not in (200, 201, 204):
            stop(f"upload {nom} : HTTP {rep.status}")
    return cible["resourceUrl"]


def main():
    verifier_sources()
    existants = deja_la()
    if existants:
        stop(f"le handle existe déjà : {existants}")
    if DRY:
        print("dry-run : rien n'est écrit")
        return

    media = []
    for chemin, alt in IMAGES:
        media.append({"originalSource": televerser(chemin), "alt": alt, "mediaContentType": "IMAGE"})
        print("téléversé :", os.path.basename(chemin))

    r = gql("""mutation($p:ProductCreateInput!, $m:[CreateMediaInput!]){ productCreate(product:$p, media:$m){
               product{ id handle status variants(first:1){ nodes{ id } } } userErrors{ field message } } }""",
            {"p": {
                "title": TITRE, "handle": HANDLE, "descriptionHtml": DESCRIPTION,
                "vendor": "Le Sac Chat", "productType": "", "status": "DRAFT",
                "templateSuffix": "transport-extensible",
                "seo": {"title": TITRE, "description": SEO_DESC},
                "metafields": [
                    {"namespace": "mm-google-shopping", "key": "custom_product", "type": "boolean", "value": "true"},
                    {"namespace": "sourcing", "key": "aliexpress_ref", "type": "single_line_text_field",
                     "value": "1005007635558390"},
                    {"namespace": "sourcing", "key": "aliexpress_coloris", "type": "single_line_text_field",
                     "value": "Grey"},
                ],
            }, "m": media})
    res = (r.get("data") or {}).get("productCreate") or {}
    if r.get("errors") or res.get("userErrors") or not res.get("product"):
        stop("productCreate", r)
    pid = res["product"]["id"]
    vid = res["product"]["variants"]["nodes"][0]["id"]
    print("produit créé :", pid, res["product"]["handle"], res["product"]["status"])

    r = gql("""mutation($p:ID!, $v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){
               productVariants{ id price compareAtPrice } userErrors{ field message } } }""",
            {"p": pid, "v": [{"id": vid, "price": PRIX, "compareAtPrice": None, "taxable": False,
                              "inventoryItem": {"sku": "AE-1005007635558390-GRIS", "tracked": False}}]})
    res = (r.get("data") or {}).get("productVariantsBulkUpdate") or {}
    if r.get("errors") or res.get("userErrors"):
        stop("productVariantsBulkUpdate", r)
    print("prix posé :", res["productVariants"])

    for cid in COLLECTIONS:
        r = gql("""mutation($c:ID!, $p:[ID!]!){ collectionAddProducts(id:$c, productIds:$p){
                   collection{ handle } userErrors{ field message } } }""", {"c": cid, "p": [pid]})
        res = (r.get("data") or {}).get("collectionAddProducts") or {}
        if r.get("errors") or res.get("userErrors"):
            stop(f"collectionAddProducts {cid}", r)
        print("collection :", res["collection"]["handle"])

    r = gql("""mutation($id:ID!, $i:[PublicationInput!]!){ publishablePublish(id:$id, input:$i){
               userErrors{ field message } } }""",
            {"id": pid, "i": [{"publicationId": p} for p in PUBLICATIONS]})
    res = (r.get("data") or {}).get("publishablePublish") or {}
    if r.get("errors") or res.get("userErrors"):
        stop("publishablePublish", r)
    print("canaux : 5 (le produit reste invisible tant qu'il est en DRAFT)")
    json.dump({"product_id": pid, "variant_id": vid}, open(f"{DOSSIER}/shopify.json", "w"))


if __name__ == "__main__":
    main()
