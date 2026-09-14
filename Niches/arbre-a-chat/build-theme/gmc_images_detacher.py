#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Passe GMC du 14/09 au soir : sept images secondaires portent un texte incruste
faux ou promotionnel, et le canal Google & YouTube natif envoie toutes les images
d'un produit (additional_image_link), sans exclusion possible.
  le-massif #12               « Expedie de France, recu en 2 a 7 jours »  faux (origine et delai)
  jouet-a-macher #4           « Offert des qu'un arbre est au panier »     faux (aucune remise)
  5 arbres #10 (cartons)      « Livraison offerte en France »              vrai, mais texte promotionnel
Decision de Raji : detacher les 7 des produits. Les fichiers restent dans
Contenu > Fichiers (fileUpdate avec referencesToRemove ne supprime rien), le
registre garde identifiant, position et alt pour les rattacher.
Usage :
    python3 gmc_images_detacher.py            # dry-run
    python3 gmc_images_detacher.py --ecrire   # detache, sauvegarde, relit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "images-detachees.json"
CIBLES = {
    "le-massif": [12],
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": [10],
    "arbre-a-chat-170-cm-multi-niveaux": [10],
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": [10],
    "arbre-a-chat-compact-2-configurations": [10],
    "arbre-a-chat-nid-ferme-entree-de-gamme": [10],
    "jouet-a-macher-a-lherbe-a-chat": [4],
}
# Ce que chaque image cible doit porter, sinon on n'y touche pas (l'ordre des
# galeries a pu bouger depuis le releve).
ATTENDU = {
    "le-massif": "massif-12-carton",
    "jouet-a-macher-a-lherbe-a-chat": "04-offert",
}
LIRE = """{ products(first: 60, query: "status:active") { nodes { id handle
  media(first: 20) { nodes { id alt ... on MediaImage { image { url } } } } } } }"""
DETACHER = """mutation($files: [FileUpdateInput!]!) { fileUpdate(files: $files) {
  files { id } userErrors { field message code } } }"""


def cibles(produits):
    out = []
    for handle, positions in CIBLES.items():
        p = produits[handle]
        medias = p["media"]["nodes"]
        for k in positions:
            m = medias[k - 1]
            nom = m["image"]["url"].split("/files/")[-1].split("?")[0]
            marqueur = ATTENDU.get(handle, "10-carton")
            if marqueur not in nom:
                raise SystemExit(f"ARRET : {handle} #{k} est {nom!r}, attendu un fichier contenant {marqueur!r}")
            out.append({"handle": handle, "productId": p["id"], "position": k, "mediaId": m["id"],
                        "alt": m["alt"], "fichier": nom, "total_avant": len(medias)})
    return out


def main(argv):
    ecrire = "--ecrire" in argv
    produits = {p["handle"]: p for p in gql(LIRE)["data"]["products"]["nodes"]}
    liste = cibles(produits)
    for c in liste:
        print(f"  {c['handle'][:30]:30} #{c['position']:<2} {c['fichier'][:40]:40} ({c['total_avant']} medias)")
    if not ecrire:
        print(f"\ndry-run : {len(liste)} images a detacher, rien fait. Relancer avec --ecrire.")
        return 0
    SAUVEGARDE.write_text(json.dumps(liste, ensure_ascii=False, indent=1), encoding="utf-8")
    r = gql(DETACHER, {"files": [{"id": c["mediaId"], "referencesToRemove": [c["productId"]]} for c in liste]})
    d = (r.get("data") or {}).get("fileUpdate") or {}
    if r.get("errors") or d.get("userErrors"):
        print("ERREUR fileUpdate :", r.get("errors") or d["userErrors"])
        return 1
    apres = {p["handle"]: p for p in gql(LIRE)["data"]["products"]["nodes"]}
    ecarts = []
    for c in liste:
        ids = {m["id"] for m in apres[c["handle"]]["media"]["nodes"]}
        n = len(ids)
        if c["mediaId"] in ids or n != c["total_avant"] - 1:
            ecarts.append(f"{c['handle']} : {n} medias, cible {'encore presente' if c['mediaId'] in ids else 'absente'}")
    if ecarts:
        print("ARRET : relecture inattendue :", ecarts)
        return 1
    print(f"relecture : {len(liste)} images detachees, chaque galerie a perdu exactement 1 media ; sauvegarde {SAUVEGARDE.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
