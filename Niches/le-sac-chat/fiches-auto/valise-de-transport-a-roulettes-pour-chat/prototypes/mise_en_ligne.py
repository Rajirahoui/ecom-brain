#!/usr/bin/env python3
"""JETABLE (test du 2026-10-06) — remet la galerie dans l'ordre standard du store, passe la fiche
« Valise de transport à roulettes pour chat » en ACTIVE puis la publie sur les 5 canaux.
Demande explicite de Raji : « mets-le en actif » + « Fini la lutte » juste après le packshot.
"""
import json
import sys
import time
import urllib.request

from gql import gql

PID = "gid://shopify/Product/15845480759636"
ORDRE = ["vue principale", "Fini la lutte", "Dimensions", "Roulettes", "Air frais", "Ouverture", "Chariot"]
PUBLICATIONS = ["gid://shopify/Publication/317195878740", "gid://shopify/Publication/319769772372",
                "gid://shopify/Publication/321296335188", "gid://shopify/Publication/324146364756",
                "gid://shopify/Publication/343217701204"]


def stop(msg, rep):
    print("ERREUR :", msg)
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    sys.exit(1)


def medias():
    r = gql('query($id:ID!){ product(id:$id){ media(first:20){ nodes{ id alt } } } }', {"id": PID})
    return r["data"]["product"]["media"]["nodes"]


# 1. Ordre de la galerie
nodes = medias()
moves = []
for pos, cle in enumerate(ORDRE):
    m = next((n for n in nodes if (n["alt"] or "").startswith(cle) or cle in (n["alt"] or "")), None)
    if not m:
        stop(f"média introuvable pour « {cle} »", nodes)
    moves.append({"id": m["id"], "newPosition": str(pos)})
r = gql("""mutation($id:ID!, $m:[MoveInput!]!){ productReorderMedia(id:$id, moves:$m){
           job{ id done } mediaUserErrors{ field message } } }""", {"id": PID, "m": moves})
res = (r.get("data") or {}).get("productReorderMedia") or {}
if r.get("errors") or res.get("mediaUserErrors"):
    stop("productReorderMedia", r)
job = res.get("job")
for _ in range(30):
    if not job or job.get("done"):
        break
    time.sleep(1)
    job = gql('query($id:ID!){ job(id:$id){ id done } }', {"id": job["id"]})["data"]["job"]
print("galerie :", [n["alt"].split(" - ")[0] if " - " in (n["alt"] or "") else n["alt"] for n in medias()])

# 2. ACTIVE
r = gql("""mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product{ status } userErrors{ field message } } }""",
        {"p": {"id": PID, "status": "ACTIVE"}})
res = (r.get("data") or {}).get("productUpdate") or {}
if r.get("errors") or res.get("userErrors"):
    stop("productUpdate status", r)
print("statut :", res["product"]["status"])

# 3. Canaux (après ACTIVE : publier un brouillon ne laisse aucune trace)
r = gql("""mutation($id:ID!, $i:[PublicationInput!]!){ publishablePublish(id:$id, input:$i){ userErrors{ field message } } }""",
        {"id": PID, "i": [{"publicationId": p} for p in PUBLICATIONS]})
res = (r.get("data") or {}).get("publishablePublish") or {}
if r.get("errors") or res.get("userErrors"):
    stop("publishablePublish", r)

# 4. Vérification
time.sleep(3)
r = gql("""query($id:ID!){ product(id:$id){ status onlineStoreUrl
           resourcePublications(first:10){ nodes{ isPublished publication{ name } } } } }""", {"id": PID})
p = r["data"]["product"]
print("canaux publiés :", [x["publication"]["name"] for x in p["resourcePublications"]["nodes"] if x["isPublished"]])
url = p.get("onlineStoreUrl") or "https://le-sac-chat.com/products/valise-de-transport-a-roulettes-pour-chat"
try:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as rep:
        print("page publique :", rep.status, url)
except Exception as e:
    print("page publique : ERREUR", e, url)
