"""Met le carrousel v2 d'une COPIE de fiche en ligne : image 1 neuve + images 2 à 12 de l'original en ligne. Mac et PC.

Équivalent PC (18-11) de `copie_monter.py` du Mac, resté dans le dossier temporaire de sa session.
Règle de Raji (16-11) : la copie garde le carrousel de son original et ne change QUE l'image 1.

Usage : python -I -X utf8 envoi_copie.py <n> <image1.png> "<texte alternatif de l'image 1>" [--essai]
  <n> = numéro de la copie dans ../_copies-v2.tsv (colonnes : n, groupe, original, décor original, copie, handle, gid, décor copie).

Étapes :
  1. l'original doit être en v2 : 12 médias en ligne, le 1er alt = alts[0] de sa fiche ;
  2. arrêt si la copie a déjà 12 médias tous créés aujourd'hui (l'autre machine l'a peut-être faite) ;
  3. sauvegarde des médias de la copie dans <original>-v2/copies/_sauvegardes/<copie>-medias-avant.json ;
  4. envoi de l'image 1 (JPEG qualité 86, <handle copie>-01-<décor>.jpg) et des images 2 à 12 depuis les URL de l'original,
     avec leurs textes alternatifs ;
  5. attente des 12 READY, retrait des anciens médias de la copie (fileUpdate referencesToRemove), vérification.
Ne touche ni à l'original, ni aux fiches JSON.
"""
from __future__ import annotations

import io
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

import requests
from PIL import Image

RACINE = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(RACINE / "_Scripts"))
import shopify_admin as sa  # noqa: E402

NICHE = RACINE / "Niches/tabouret-de-bar"
CARR = NICHE / "assets/carrousels"

Q_MEDIA = """query($id:ID!){ product(id:$id){ id title handle status
  media(first:50){ nodes{ id alt status mediaContentType ... on MediaImage { createdAt image { url } } } } } }"""
Q_HANDLE = """query($h:String!){ productByIdentifier(identifier:{handle:$h}){ id } }"""
M_STAGED = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }"""
M_AJOUT = """mutation($p:ProductUpdateInput!,$m:[CreateMediaInput!]){ productUpdate(product:$p, media:$m){
  product { id } userErrors { field message } } }"""
M_DETACHE = """mutation($f:[FileUpdateInput!]!){ fileUpdate(files:$f){ files { id } userErrors { field message code } } }"""


def ligne(n: int) -> dict:
    for l in (CARR / "_copies-v2.tsv").read_text(encoding="utf-8").splitlines():
        c = l.split("\t")
        if c and c[0] == str(n):
            return dict(zip(["n", "groupe", "original", "decor_orig", "copie", "handle", "gid", "decor"], c))
    raise SystemExit(f"copie n° {n} absente de _copies-v2.tsv")


def medias(gid: str) -> dict:
    return sa.gql(Q_MEDIA, {"id": gid})["product"]


def staged(nom: str, data: bytes) -> str:
    t = sa.gql(M_STAGED, {"input": [{"resource": "IMAGE", "filename": nom, "mimeType": "image/jpeg",
                                      "httpMethod": "POST", "fileSize": str(len(data))}]})["stagedUploadsCreate"]["stagedTargets"][0]
    r = requests.post(t["url"], data={p["name"]: p["value"] for p in t["parameters"]},
                      files={"file": (nom, data, "image/jpeg")}, timeout=180)
    if r.status_code not in (200, 201, 204):
        raise sa.ShopifyError(f"envoi {nom} : HTTP {r.status_code} {r.text[:300]}")
    return t["resourceUrl"]


def main(argv: list[str]) -> int:
    n, img1, alt1 = int(argv[0]), Path(argv[1]), argv[2]
    essai = "--essai" in argv
    L = ligne(n)
    sa.assert_shop()
    fo = json.loads((NICHE / "fiches-produits" / f"{L['original']}.json").read_text(encoding="utf-8"))
    oid = sa.gql(Q_HANDLE, {"h": fo["handle"]})["productByIdentifier"]["id"]
    orig = medias(oid)["media"]["nodes"]
    if len(orig) != 12 or orig[0]["alt"] != fo["alts"][0]:
        print(f"original {L['original']} pas en v2 en ligne ({len(orig)} médias) : arrêt"); return 1
    cp = medias(L["gid"])
    anciens = cp["media"]["nodes"]
    aujourdhui = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if len(anciens) == 12 and all((m.get("createdAt") or "").startswith(aujourdhui) for m in anciens):
        print(f"copie {L['copie']} : 12 médias déjà créés aujourd'hui (autre machine ?) : arrêt"); return 2
    print(f"copie n° {n} {cp['title']} ({cp['handle']}, {cp['status']}) : {len(anciens)} médias en place ; décor {L['decor']}")
    print(f"  01 <- {img1.name} « {alt1} »")
    for i, m in enumerate(orig[1:], start=2):
        print(f"  {i:02d} <- original « {m['alt']} »")
    if essai:
        print("ESSAI : rien envoyé"); return 0

    sv = CARR / f"{L['original']}-v2" / "copies" / "_sauvegardes"
    sv.mkdir(parents=True, exist_ok=True)
    (sv / f"{L['copie']}-medias-avant.json").write_text(json.dumps(
        {"produit": L["gid"], "handle": cp["handle"], "date": time.strftime("%Y-%m-%d %H:%M"), "medias": anciens},
        ensure_ascii=False, indent=1), encoding="utf-8")

    b = io.BytesIO(); Image.open(img1).convert("RGB").save(b, "JPEG", quality=86, optimize=True, progressive=True)
    nom1 = f"{cp['handle']}-01-{L['decor'].lower()}.jpg"
    nouveaux = [{"originalSource": staged(nom1, b.getvalue()), "alt": alt1, "mediaContentType": "IMAGE"}]
    for m in orig[1:]:
        nouveaux.append({"originalSource": m["image"]["url"].split("?")[0], "alt": m["alt"], "mediaContentType": "IMAGE"})
    sa.gql(M_AJOUT, {"p": {"id": L["gid"]}, "m": nouveaux})
    print("  envoyé (image 1 + 11 images de l'original)", flush=True)

    ids_anciens = {m["id"] for m in anciens}
    for _ in range(60):
        neufs = [m for m in medias(L["gid"])["media"]["nodes"] if m["id"] not in ids_anciens]
        if any(m["status"] == "FAILED" for m in neufs):
            print("un média est FAILED : anciens médias laissés en place"); return 1
        if len(neufs) == 12 and all(m["status"] == "READY" for m in neufs):
            break
        time.sleep(5)
    else:
        print("pas 12 médias READY après 5 min : anciens médias laissés en place"); return 1
    if anciens:
        sa.gql(M_DETACHE, {"f": [{"id": m["id"], "referencesToRemove": [L["gid"]]} for m in anciens]})
    fin = medias(L["gid"])["media"]["nodes"]
    attendu = [alt1] + [m["alt"] for m in orig[1:]]
    ok = len(fin) == 12 and [m["alt"] for m in fin] == attendu
    print("VÉRIFIÉ" if ok else f"DIFFÉRENT : {len(fin)} médias")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
