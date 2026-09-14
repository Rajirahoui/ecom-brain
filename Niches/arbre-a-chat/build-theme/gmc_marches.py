#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ramene le store a un seul marche vendable : la France.

Trois gestes, dans cet ordre :
  1. supprimer le marche « Francophone » (FR, BE, LU, CH) ;
  2. supprimer les zones « UE (Union Européenne) » et « International » du profil ;
  3. supprimer la methode « Express » a 10,99 EUR de la zone France.

Sans ca le site promet « Livraison offerte » a un Belge que le checkout facture 22 EUR,
et l'Express annonce 1 a 2 jours sur un produit prepare a la commande chez un fournisseur.

Usage :
    python3 gmc_marches.py            # dry-run, liste ce qui sera supprime
    python3 gmc_marches.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
MARCHE_A_COUPER = "Francophone"
ZONES_A_COUPER = {"UE (Union Européenne)", "International"}
METHODE_A_COUPER = "Express"

ETAT = """{
  markets(first:10){ nodes{ id name } }
  deliveryProfiles(first:5){ nodes{ id name profileLocationGroups{
    locationGroupZones(first:10){ nodes{
      zone{ id name }
      methodDefinitions(first:10){ nodes{ id name } } } } } } }
}"""


def main():
    d = gql(ETAT)["data"]
    marches = [m for m in d["markets"]["nodes"] if m["name"] == MARCHE_A_COUPER]
    profil = d["deliveryProfiles"]["nodes"][0]
    zones, methodes = [], []
    for groupe in profil["profileLocationGroups"]:
        for z in groupe["locationGroupZones"]["nodes"]:
            if z["zone"]["name"] in ZONES_A_COUPER:
                zones.append(z["zone"])
            else:
                for m in z["methodDefinitions"]["nodes"]:
                    if m["name"] == METHODE_A_COUPER:
                        methodes.append(m)

    print(f"marche a supprimer   : {[m['name'] for m in marches]}")
    print(f"zones a supprimer    : {sorted(z['name'] for z in zones)}")
    print(f"methodes a supprimer : {[m['name'] for m in methodes]}")
    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    for m in marches:
        r = gql("mutation($id:ID!){ marketDelete(id:$id){ deletedId userErrors{field message} } }",
                {"id": m["id"]})
        erreurs = r["data"]["marketDelete"]["userErrors"]
        print(f"marketDelete {m['name']} : {'OK' if not erreurs else erreurs}")

    entree = {}
    if zones:
        entree["zonesToDelete"] = [z["id"] for z in zones]
    if methodes:
        entree["methodDefinitionsToDelete"] = [m["id"] for m in methodes]
    if entree:
        r = gql("""mutation($id:ID!,$p:DeliveryProfileInput!){
                     deliveryProfileUpdate(id:$id, profile:$p){
                       profile{ id } userErrors{ field message } } }""",
                {"id": profil["id"], "p": entree})
        erreurs = r["data"]["deliveryProfileUpdate"]["userErrors"]
        print(f"deliveryProfileUpdate : {'OK' if not erreurs else erreurs}")


main()
