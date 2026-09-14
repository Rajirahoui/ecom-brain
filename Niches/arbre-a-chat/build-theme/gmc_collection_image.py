#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'image de la collection Griffoirs pointe sur un fichier supprime
(collections/chatelier-poteau-sisal.png, HTTP 404) : Shopify la sert en og:image sur
/collections/griffoirs, donc un apercu casse sur les reseaux et un signal de site
incomplet. Remplacee par le packshot du griffoir vertical (produit de la collection).
Controle d'abord les images des autres collections (HEAD), ne touche que celles en 404.
Usage :
    python3 gmc_collection_image.py            # dry-run : etat des images de collection
    python3 gmc_collection_image.py --ecrire   # remplace celle(s) en 404, relit
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "collections-images-avant.json"
REMPLACANTS = {
    "griffoirs": ("https://cdn.shopify.com/s/files/1/1028/6730/4831/files/01-packshot_eb56c92a-4840-4e3e-8dcd-d0f38ee509f4.png",
                  "Griffoir vertical en sisal sur base ronde, vue d'ensemble sur fond neutre"),
}
MAJ = "mutation($input: CollectionInput!) { collectionUpdate(input: $input) { collection { id image { url } } userErrors { field message } } }"


def statut(url):
    try:
        return urllib.request.urlopen(urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"}), timeout=30).status
    except urllib.error.HTTPError as e:
        return e.code


def main(argv):
    ecrire = "--ecrire" in argv
    cols = gql('{ collections(first: 20) { nodes { id handle image { url altText } } } }')["data"]["collections"]["nodes"]
    cassees = []
    for c in cols:
        u = (c["image"] or {}).get("url")
        code = statut(u) if u else None
        print(f"  {c['handle']:20} {'aucune image' if not u else 'HTTP ' + str(code) + '  ' + u.split('/collections/')[-1].split('?')[0][:40]}")
        if u and code == 404:
            cassees.append(c)
    if not cassees:
        print("aucune image de collection cassee")
        return 0
    manquants = [c["handle"] for c in cassees if c["handle"] not in REMPLACANTS]
    if manquants:
        raise SystemExit(f"ARRET : image cassee sans remplacant prevu : {manquants}")
    if not ecrire:
        print(f"\ndry-run : {[c['handle'] for c in cassees]} a remplacer. Relancer avec --ecrire.")
        return 0
    SAUVEGARDE.write_text(json.dumps(cassees, ensure_ascii=False, indent=1), encoding="utf-8")
    for c in cassees:
        src, alt = REMPLACANTS[c["handle"]]
        if statut(src) != 200:
            raise SystemExit(f"ARRET : le remplacant de {c['handle']} ne repond pas 200")
        r = gql(MAJ, {"input": {"id": c["id"], "image": {"src": src, "altText": alt}}})
        d = (r.get("data") or {}).get("collectionUpdate") or {}
        if r.get("errors") or d.get("userErrors"):
            print("ERREUR collectionUpdate", c["handle"], r.get("errors") or d["userErrors"])
            return 1
    apres = {c["handle"]: (c["image"] or {}).get("url") for c in gql('{ collections(first: 20) { nodes { handle image { url } } } }')["data"]["collections"]["nodes"]}
    for c in cassees:
        u = apres[c["handle"]]
        print(f"  {c['handle']:20} nouvelle image {u.split('/collections/')[-1].split('?')[0][:40] if u else 'AUCUNE'} HTTP {statut(u) if u else '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
