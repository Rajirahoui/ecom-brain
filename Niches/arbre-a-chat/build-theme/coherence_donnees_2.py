#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Passe GMC du 14/09 au soir : deux phrases « pack » que coherence_donnees.py avait
manquees (son motif cherchait « en pack » et « le pack », pas « les packs » ni
« composition »). Meme decision de Raji : les bundles sont en DRAFT, aucun pack
ni composition n'existe sur la boutique.
  griffoir-mural-sisal-forme-souris : « Le duo existe en composition sur la boutique. »
  hamac-mural : « Il termine un parcours mural ou un coin sieste, les packs existent
                 sur la boutique. »
Usage :
    python3 coherence_donnees_2.py            # dry-run
    python3 coherence_donnees_2.py --ecrire   # applique, sauvegarde, relit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from coherence_donnees import remplacer, erreurs, LIRE_PRODUITS, MAJ_PRODUIT  # noqa: E402

SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "coherence-donnees-2-avant.json"
PRODUITS = {
    "griffoir-mural-sisal-forme-souris": [(" Le duo existe en composition sur la boutique.", "")],
    "hamac-mural": [(" Il termine un parcours mural ou un coin sieste, les packs existent sur la boutique.",
                     " Il termine un parcours mural ou un coin sieste.")],
}


def main(argv):
    ecrire = "--ecrire" in argv
    produits = {p["handle"]: p for p in gql(LIRE_PRODUITS)["data"]["products"]["nodes"]}
    avant, apres = {}, {}
    for handle, paires in PRODUITS.items():
        val = produits[handle]["descriptionHtml"]
        neuf = val
        for a, b in paires:
            neuf = remplacer(neuf, a, b)
        avant[handle], apres[handle] = val, neuf
        print(f"  {handle:36} {len(val):>5} -> {len(neuf):>5}")
    if not ecrire:
        print("\ndry-run : rien ecrit. Relancer avec --ecrire.")
        return 0
    SAUVEGARDE.write_text(json.dumps(avant, ensure_ascii=False, indent=1), encoding="utf-8")
    for handle, corps in apres.items():
        r = gql(MAJ_PRODUIT, {"input": {"id": produits[handle]["id"], "descriptionHtml": corps}})
        if erreurs(r, "productUpdate"):
            print("ERREUR productUpdate", handle, erreurs(r, "productUpdate"))
            return 1
    relu = {p["handle"]: p["descriptionHtml"] for p in gql(LIRE_PRODUITS)["data"]["products"]["nodes"]}
    ecarts = [h for h, c in apres.items() if relu[h] != c]
    if ecarts:
        print("ARRET : relecture differente pour", ecarts)
        return 1
    print("relecture : 2 descriptions identiques a l'attendu, sauvegarde", SAUVEGARDE.name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
