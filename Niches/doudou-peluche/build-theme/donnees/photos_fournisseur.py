"""Retire les photos AliExpress restées en fin de carrousel sur les fiches en ligne (Raji, 22/10).

Une photo fournisseur se reconnaît à son nom de CDN AliExpress (S ou H + 32 hex). Souvent elle est aussi
l'image d'une variante : la variante passe d'abord sur la couverture, puis la photo est détachée de
la fiche (referencesToRemove : elle reste dans Fichiers). Fiches ACTIVE seulement ; les brouillons
n'ont que des photos fournisseur et ne sont pas en ligne.
Usage : python3 donnees/photos_fournisseur.py            (à blanc : liste ce qui serait fait)
        python3 donnees/photos_fournisseur.py --ecrire
"""
import json
import re
import sys
import time
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))

FOURNISSEUR = re.compile(r"/[SH][0-9a-f]{32}[A-Za-z0-9]?\.(webp|jpe?g|png)(\?|$)")

Q = """query($c: String) { products(first: 50, after: $c, query: "status:active") { pageInfo { hasNextPage endCursor }
  nodes { id handle status media(first: 50) { nodes { id ... on MediaImage { image { url } } } }
    variants(first: 100) { nodes { id media(first: 1) { nodes { id } } } } } } }"""


def est_fournisseur(url):
    return bool(FOURNISSEUR.search(url or ""))


def plan(fiche):
    """{produit, retirer, variantes, couverture} ou None si la fiche est propre."""
    medias = fiche["media"]["nodes"]
    retirer = [m["id"] for m in medias if est_fournisseur((m.get("image") or {}).get("url"))]
    if not retirer:
        return None
    # une photo fournisseur par variante = imprimés ou coloris : c'est la seule vue du choix, on la garde
    if len({m["id"] for v in fiche["variants"]["nodes"] for m in v["media"]["nodes"] if m["id"] in retirer}) > 1:
        return None
    gardees = [m["id"] for m in medias if m["id"] not in retirer]
    if not gardees:
        raise ValueError(f"{fiche['id']} : aucune autre photo, la fiche finirait vide")
    variantes = [v["id"] for v in fiche["variants"]["nodes"] if any(m["id"] in retirer for m in v["media"]["nodes"])]
    return {"produit": fiche["id"], "retirer": retirer, "variantes": variantes, "couverture": gardees[0]}


def _ok(rep, cle):
    d = (rep.get("data") or {}).get(cle) or {}
    err = rep.get("errors") or d.get("userErrors") or d.get("mediaUserErrors")
    if err:
        raise RuntimeError(f"{cle} : {err}")


def appliquer(env, p):
    from boutique import graphql
    if p["variantes"]:
        _ok(graphql(env, """mutation($p: ID!, $v: [ProductVariantDetachMediaInput!]!) {
              productVariantDetachMedia(productId: $p, variantMedia: $v) { userErrors { field message } } }""",
                    {"p": p["produit"], "v": [{"variantId": v, "mediaIds": p["retirer"]} for v in p["variantes"]]}),
            "productVariantDetachMedia")
        _ok(graphql(env, """mutation($p: ID!, $v: [ProductVariantAppendMediaInput!]!) {
              productVariantAppendMedia(productId: $p, variantMedia: $v) { userErrors { field message } } }""",
                    {"p": p["produit"], "v": [{"variantId": v, "mediaIds": [p["couverture"]]} for v in p["variantes"]]}),
            "productVariantAppendMedia")
    _ok(graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { userErrors { field message } } }""",
                {"f": [{"id": m, "referencesToRemove": [p["produit"]]} for m in p["retirer"]]}), "fileUpdate")


def main(ecrire):
    from boutique import charger_env, graphql, verifier_boutique
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, "016bth-kb.myshopify.com")
    fiches, cur = [], None
    while True:
        d = graphql(env, Q, {"c": cur})["data"]["products"]
        fiches += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            break
        cur = d["pageInfo"]["endCursor"]
    plans = [(f["handle"], p) for f in fiches if (p := plan(f))]
    for h, p in plans:
        print(f"{h:<42} retirer {len(p['retirer'])}  variantes -> couverture : {len(p['variantes'])}")
    print(f"{len(plans)} fiche(s) sur {len(fiches)}")
    if ecrire and plans:
        sauve = ICI / "backup-legal-2026-10-22" / f"photos-fournisseur-{time.strftime('%Y%m%d-%H%M%S')}.json"
        sauve.write_text(json.dumps(fiches, ensure_ascii=False, indent=1))
        for h, p in plans:
            appliquer(env, p)
            print("fait :", h)


if __name__ == "__main__":
    main("--ecrire" in sys.argv)
