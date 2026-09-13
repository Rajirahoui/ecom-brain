#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle que les 4 remises automatiques existent et sont bien formees.

Usage : python3 verif_remises.py

ATTENDUES est une table de reference tapee a la main (nom -> (taux,
quantite)), sur le meme principe que REFERENCE dans verif_paliers.py :
comparer l'etat reel de Shopify a une valeur figee independante du calcul,
pas a lui-meme. Les handles des declencheurs et des remisables restent la
propriete exclusive de paliers._regles() ; ce controle ne les relit pas, il
verifie seulement que chaque regle nommee existe, est active, combine avec
les remises produit et porte le bon taux et la bonne quantite remisable.

Ruling du 13/09 (decision finale) : deux pistes ont ete essayees puis
abandonnees pour donner au palier Durable du Massif deux remises
cumulees (fusion dans CH-REMISE-ARBRES avec quantite 2, puis une
cinquieme regle CH-REMISE-POTEAU-AVEC-GRIFFOIR declenchee par le
griffoir). Aucune des deux n'a ete retenue : le Durable encaisse desormais
une seule remise, celle du griffoir. CH-REMISE-ARBRES ne porte plus le
poteau dans sa liste remisable. ORPHELINES_INTERDITES verifie explicitement
que les deux regles perimees n'existent plus.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verif_paliers import gql  # noqa: E402

ATTENDUES = {
    "CH-REMISE-ARBRES": (0.5, 1),
    "CH-REMISE-GRIFFOIRS": (0.5, 1),
    "CH-REMISE-MURAUX": (0.5, 1),
    "CH-REMISE-PIECES": (0.5, 1),
}
ORPHELINES_INTERDITES = ["CH-REMISE-MASSIF-POTEAU", "CH-REMISE-POTEAU-AVEC-GRIFFOIR"]


def main():
    q = """{ discountNodes(first:50){ nodes{ discount{
             ... on DiscountAutomaticBxgy { title status
               combinesWith { productDiscounts orderDiscounts shippingDiscounts }
               customerGets { value {
                 ... on DiscountOnQuantity { quantity{ quantity } effect {
                   ... on DiscountPercentage { percentage } } } } } } } } } }"""
    vues = {}
    for n in gql(q)["data"]["discountNodes"]["nodes"]:
        d = n["discount"]
        if d and d.get("title", "").startswith("CH-REMISE-"):
            vues[d["title"]] = d
    echecs = []
    for nom, (taux, quantite) in ATTENDUES.items():
        d = vues.get(nom)
        if not d:
            print("  ECHEC", nom, "absente"); echecs.append(nom); continue
        if d["status"] != "ACTIVE":
            print("  ECHEC", nom, "statut", d["status"]); echecs.append(nom); continue
        if not d["combinesWith"]["productDiscounts"]:
            print("  ECHEC", nom, "ne combine pas avec les remises produit")
            echecs.append(nom); continue
        pct = d["customerGets"]["value"]["effect"]["percentage"]
        if abs(pct - taux) > 1e-6:
            print("  ECHEC", nom, "taux", pct); echecs.append(nom); continue
        qte = int(d["customerGets"]["value"]["quantity"]["quantity"])
        if qte != quantite:
            print("  ECHEC", nom, "quantite remisable", qte, "attendue", quantite)
            echecs.append(nom); continue
        print("  ok   ", nom)
    for orpheline in ORPHELINES_INTERDITES:
        if orpheline in vues:
            print("  ECHEC", orpheline, "toujours presente, doit avoir disparu")
            echecs.append(orpheline)
        else:
            print("  ok   ", orpheline, "absente (attendu)")
    print(f"\n{len(echecs)} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
