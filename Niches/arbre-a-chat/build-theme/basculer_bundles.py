#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Passe les treize anciens produits-bundle en DRAFT.

Le bloc formules (taches 0-7) les remplace : ils ne doivent plus etre
atteignables sur le storefront. Les metachamps `fiche.composants` restent
en place, ils documentent la composition d'origine (brief tache 8).

DSERS repasse parfois des produits en DRAFT tout seul sur cette boutique
(memoire du 2026-09) : ce script recompte les ACTIVE avant et apres son
propre passage et signale tout ecart qu'il n'a pas cause lui-meme, exactement
comme le brief le demande a l'envers (ici on VEUT que les treize passent en
DRAFT ; ce qu'on ne veut pas, c'est qu'un quatorzieme les suive en silence).

Usage :
    python3 basculer_bundles.py --verifier   n'ecrit rien, affiche l'etat actuel
    python3 basculer_bundles.py --ecrire      bascule et revalide
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BUNDLES = ["bundle-salon", "bundle-salon-170", "bundle-salon-184",
           "bundle-salon-sol-plafond", "bundle-salon-double-niche",
           "bundle-salon-compact", "bundle-salon-nid-ferme", "bundle-durabilite",
           "composition-feuille-souris", "coin-sieste-planches-hamac",
           "duo-canape-griffoir-planches", "pack-parcours-3-hamac",
           "mur-complet-parcours-hamac"]

ECRIRE = "--ecrire" in sys.argv


def catalogue():
    q = '{ products(first:100){ nodes{ id handle status onlineStoreUrl } } }'
    return {p["handle"]: p for p in gql(q)["data"]["products"]["nodes"]}


def main():
    cat = catalogue()
    manquants = [h for h in BUNDLES if h not in cat]
    if manquants:
        raise SystemExit(f"ARRET : handle(s) absent(s) du catalogue : {manquants}")

    actifs_avant = {h for h, p in cat.items() if p["status"] == "ACTIVE"}
    print(f"{len(cat)} produits au catalogue, {len(actifs_avant)} ACTIVE avant passage\n")

    a_basculer = [h for h in BUNDLES if cat[h]["status"] != "DRAFT"]
    deja_draft = [h for h in BUNDLES if cat[h]["status"] == "DRAFT"]
    for h in deja_draft:
        print(f"  deja DRAFT : {h}")
    for h in a_basculer:
        print(f"  a basculer : {h} ({cat[h]['status']} -> DRAFT)")

    if not ECRIRE:
        print("\n(--verifier, rien ecrit)")
        return 0

    m = """
    mutation($product: ProductUpdateInput!) {
      productUpdate(product: $product) {
        product { id status }
        userErrors { field message }
      }
    }"""
    erreurs = 0
    for h in a_basculer:
        r = gql(m, {"product": {"id": cat[h]["id"], "status": "DRAFT"}})
        err = r["data"]["productUpdate"]["userErrors"]
        if err:
            print(f"  ERREUR {h} : {err}")
            erreurs += 1
        else:
            print(f"  ok     {h} -> DRAFT")

    # Recompte, sans confiance dans ce qu'on vient d'ecrire.
    cat2 = catalogue()
    print("\nrecompte apres bascule :")
    for h in BUNDLES:
        p = cat2[h]
        statut_ok = p["status"] == "DRAFT"
        url_ok = p["onlineStoreUrl"] is None
        print(f"  {'ok    ' if statut_ok and url_ok else 'ECHEC '}{h} : "
              f"{p['status']}, onlineStoreUrl={p['onlineStoreUrl']}")
        if not (statut_ok and url_ok):
            erreurs += 1

    actifs_apres = {h for h, p in cat2.items() if p["status"] == "ACTIVE"}
    attendu = actifs_avant - set(a_basculer)
    ecart = actifs_apres ^ attendu
    print(f"\n{len(actifs_apres)} ACTIVE apres passage "
          f"({len(actifs_avant)} avant, {len(a_basculer)} bascule(s) demandee(s) ici)")
    if ecart:
        print(f"  ECART NON EXPLIQUE PAR CE SCRIPT (DSERS ou autre session ?) : {sorted(ecart)}")
        erreurs += 1
    else:
        print("  aucun ecart hors de ce que ce script a lui-meme bascule")

    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
