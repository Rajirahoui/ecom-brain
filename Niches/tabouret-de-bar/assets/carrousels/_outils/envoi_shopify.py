"""Met le carrousel v2 d'une fiche sur son produit Shopify (boutique du tabouret). Mac et PC.

Remplace `carrousel_un.py` du Mac, resté dans le dossier temporaire de sa session (PC, 18-11).

Usage : python -I -X utf8 envoi_shopify.py <slug de la fiche> [--essai]
  --essai : vérifie tout (fiche, images, alts, produit) et n'envoie rien.

Ce que fait l'envoi, dans cet ordre (méthode du lot, README des modèles 1 à 21) :
  1. contrôle : la fiche pointe vers un dossier *-v2 (`carrousel`), 12 images NN-*.png, 12 `alts` ;
  2. sauvegarde des médias en place (id, alt, URL) dans <carrousel>/_travail/sauvegarde-medias-avant.json ;
  3. envoi des 12 images en JPEG qualité 86, nommées <handle>-<NN-nom>.jpg, avec leur texte alternatif ;
  4. attente que les 12 soient READY ;
  5. retrait des anciens médias du produit (fileUpdate referencesToRemove : le fichier reste dans Contenu > Fichiers) ;
  6. vérification : 12 médias, dans l'ordre, premier alt = alts[0].
Les copies de la fiche (fiches-produits/_copies.md) ne sont pas touchées.
"""
from __future__ import annotations

import io
import json
import sys
import time
from pathlib import Path

try:
    import truststore  # AVG intercepte le HTTPS sur le PC : magasin de certificats du système
    truststore.inject_into_ssl()
except ImportError:
    pass

import requests
from PIL import Image

RACINE = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(RACINE / "_Scripts"))
import shopify_admin as sa  # noqa: E402

NICHE = RACINE / "Niches/tabouret-de-bar"

Q_PRODUIT = """query($h:String!){ productByIdentifier(identifier:{handle:$h}){ id title status
  media(first:50){ nodes{ id alt status mediaContentType ... on MediaImage { image { url } } } } } }"""
M_STAGED = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }"""
M_AJOUT = """mutation($p:ProductUpdateInput!,$m:[CreateMediaInput!]){ productUpdate(product:$p, media:$m){
  product { id } userErrors { field message } } }"""
M_DETACHE = """mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ files { id } userErrors { field message code } } }"""


def jpeg(p: Path) -> bytes:
    b = io.BytesIO()
    Image.open(p).convert("RGB").save(b, "JPEG", quality=86, optimize=True, progressive=True)
    return b.getvalue()


def staged(nom: str, data: bytes) -> str:
    t = sa.gql(M_STAGED, {"input": [{"resource": "IMAGE", "filename": nom, "mimeType": "image/jpeg",
                                      "httpMethod": "POST", "fileSize": str(len(data))}]})
    t = t["stagedUploadsCreate"]["stagedTargets"][0]
    r = requests.post(t["url"], data={p["name"]: p["value"] for p in t["parameters"]},
                      files={"file": (nom, data, "image/jpeg")}, timeout=180)
    if r.status_code not in (200, 201, 204):
        raise sa.ShopifyError(f"envoi {nom} : HTTP {r.status_code} {r.text[:300]}")
    return t["resourceUrl"]


def produit(handle: str) -> dict:
    p = sa.gql(Q_PRODUIT, {"h": handle})["productByIdentifier"]
    if not p:
        raise sa.ShopifyError(f"produit introuvable : {handle}")
    return p


def main(argv: list[str]) -> int:
    slug = argv[0]
    essai = "--essai" in argv
    fiche_p = NICHE / "fiches-produits" / f"{slug}.json"
    f = json.loads(fiche_p.read_text(encoding="utf-8"))
    car = f["carrousel"]
    if not car.endswith("-v2"):
        print(f"la fiche pointe vers {car}, pas vers un dossier -v2 : mettre `carrousel` à jour d'abord"); return 1
    d = NICHE / "assets/carrousels" / car
    imgs = sorted(d.glob("[0-9][0-9]-*.png"))
    alts = f.get("alts") or []
    if len(imgs) != 12 or len(alts) != 12:
        print(f"{len(imgs)} images et {len(alts)} alts : il en faut 12 et 12"); return 1
    nums = [p.name[:2] for p in imgs]
    if nums != [f"{i:02d}" for i in range(1, 13)]:
        print(f"numéros d'images inattendus : {nums}"); return 1
    sa.assert_shop()
    p = produit(f["handle"])
    anciens = p["media"]["nodes"]
    print(f"{p['title']} ({p['id']}, {p['status']}) : {len(anciens)} médias en place")
    for img, alt in zip(imgs, alts):
        print(f"  {img.name:40} <- {alt}")
    if essai:
        print("ESSAI : rien envoyé"); return 0

    sauvegarde = d / "_travail" / "sauvegarde-medias-avant.json"
    sauvegarde.parent.mkdir(exist_ok=True)
    sauvegarde.write_text(json.dumps({"produit": p["id"], "handle": f["handle"], "date": time.strftime("%Y-%m-%d %H:%M"),
                                      "medias": anciens}, ensure_ascii=False, indent=1), encoding="utf-8")

    medias = []
    for img, alt in zip(imgs, alts):
        nom = f"{f['handle']}-{img.stem}.jpg"
        medias.append({"originalSource": staged(nom, jpeg(img)), "alt": alt, "mediaContentType": "IMAGE"})
        print(f"  envoyé {nom}", flush=True)
    sa.gql(M_AJOUT, {"p": {"id": p["id"]}, "m": medias})

    ids_anciens = {m["id"] for m in anciens}
    for _ in range(60):
        nouveaux = [m for m in produit(f["handle"])["media"]["nodes"] if m["id"] not in ids_anciens]
        if len(nouveaux) == 12 and all(m["status"] == "READY" for m in nouveaux):
            break
        if any(m["status"] == "FAILED" for m in nouveaux):
            print("un média est FAILED : anciens médias laissés en place"); return 1
        time.sleep(5)
    else:
        print("les 12 nouveaux médias ne sont pas READY après 5 min : anciens médias laissés en place"); return 1

    if anciens:
        sa.gql(M_DETACHE, {"f": [{"id": m["id"], "referencesToRemove": [p["id"]]} for m in anciens]})

    fin = produit(f["handle"])["media"]["nodes"]
    ok = len(fin) == 12 and [m["alt"] for m in fin] == alts
    print(f"vérifié : {len(fin)} médias, ordre et alts {'OK' if ok else 'DIFFÉRENTS'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
