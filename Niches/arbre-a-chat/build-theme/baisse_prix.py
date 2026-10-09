#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baisse de prix du 2026-10-09 : des clics, aucune vente.

Decision de Raji : -20 a -40 € sur le prix de base, tant que chaque fiche reste
en benefice. Grille retenue : 16 fiches, marge nette au pire jour de la
rotation (google_ads_catalogue.marge_nette) entre 27 et 76 €, avant la pub.
Les accessoires sous 70 € ne bougent pas : -20 € les poserait entre 0 et 15 €.

Pas de prix barre : le registre (barre.py) bloque la plupart des fiches
jusqu'au 31/10 ou au 03/11, et une baisse permanente n'est pas une offre.

Ce script ne monte jamais un prix, et il refuse une fiche dont le prix actuel
n'est pas celui de la grille (quelqu'un l'a change entre-temps). Il ecrit un
snapshot avant toute ecriture ; --retour remet les prix du snapshot.

Apres l'ecriture : ecrire_paliers.py, aligner_paliers_mural5.py --appliquer,
verif_paliers.py, verif_prix_formules.py, calendrier.py etat.

Attention : prix_marge.py remonte tout produit sous x2,25. Le relancer
annulerait cette baisse sur Le Massif, le 184 cm, les sol-plafond, les
ensembles muraux et les cactus.

Usage : python3 baisse_prix.py              a blanc
        python3 baisse_prix.py --ecrire
        python3 baisse_prix.py --retour     remet le snapshot (a blanc sans --ecrire)
"""
import json
import sys

sys.path.insert(0, ".")

SNAPSHOT = "snapshot-baisse-2026-10-09.json"

# handle : (prix actuel attendu, nouveau prix)
GRILLE = {
    "le-massif": (229.00, 189.00),
    "arbre-a-chat-170-cm-multi-niveaux": (199.00, 159.00),
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": (199.00, 159.00),
    "arbre-a-chat-sol-plafond-256-cm-beige": (240.00, 199.00),
    "arbre-a-chat-sol-plafond-252-cm-vert": (187.00, 147.00),
    "arbre-a-chat-sol-plafond-252-cm-brun": (187.00, 147.00),
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": (149.00, 119.00),
    "arbre-a-chat-multi-niveaux-double-niche": (139.00, 109.00),
    "arbre-a-chat-compact-2-configurations": (129.00, 99.00),
    "arbre-a-chat-nid-ferme-entree-de-gamme": (99.00, 79.00),
    "parcours-mural-5-elements": (149.00, 109.00),
    "parcours-mural-3-elements": (119.00, 89.00),
    "ensemble-mural-chat-5-pieces-noir": (153.00, 119.00),
    "ensemble-mural-chat-5-pieces-bois-clair": (153.00, 119.00),
    "griffoir-cactus-chat-83-cm-base-verte": (89.90, 69.90),
    "griffoir-cactus-chat-83-cm-base-jute": (89.90, 69.90),
}

M = """mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkUpdate(productId:$id, variants:$v){userErrors{field message}}}"""


def catalogue():
    from shopify import gql

    q = """{products(first:100){nodes{id handle status
      variants(first:50){nodes{id price compareAtPrice}}}}}"""
    return {p["handle"]: p for p in gql(q)["data"]["products"]["nodes"]}


def plan(cat, grille=GRILLE):
    """Les ecritures a faire, et les refus. Une fiche a plusieurs variantes est refusee."""
    a_faire, refus = [], []
    for handle, (attendu, nouveau) in grille.items():
        p = cat.get(handle)
        if not p:
            refus.append((handle, "absente du catalogue"))
            continue
        vs = p["variants"]["nodes"]
        if len(vs) != 1:
            refus.append((handle, f"{len(vs)} variantes, grille prevue pour une seule"))
            continue
        actuel = float(vs[0]["price"])
        if abs(actuel - nouveau) < 0.001:
            continue
        if abs(actuel - attendu) > 0.001:
            refus.append((handle, f"prix actuel {actuel:.2f}, grille attend {attendu:.2f}"))
            continue
        if nouveau >= actuel:
            refus.append((handle, "la grille monterait le prix"))
            continue
        a_faire.append((p["id"], handle, vs[0]["id"], actuel, nouveau))
    return a_faire, refus


def ecrire(lignes):
    from shopify import gql

    for pid, handle, vid, avant, apres in lignes:
        r = gql(M, {"id": pid, "v": [{"id": vid, "price": f"{apres:.2f}"}]})
        err = r["data"]["productVariantsBulkUpdate"]["userErrors"]
        print(f"  {'ECHEC' if err else 'ok   '} {avant:>7.2f} -> {apres:>7.2f}  {handle} {err or ''}")


def main():
    cat = catalogue()
    if "--retour" in sys.argv:
        snap = json.load(open(SNAPSHOT))
        lignes = [(cat[h]["id"], h, cat[h]["variants"]["nodes"][0]["id"],
                   float(cat[h]["variants"]["nodes"][0]["price"]), prix)
                  for h, prix in snap.items() if h in cat]
        for _, h, _, a, p in lignes:
            print(f"  {a:>7.2f} -> {p:>7.2f}  {h}")
        if "--ecrire" in sys.argv:
            ecrire(lignes)
        return
    a_faire, refus = plan(cat)
    for h, raison in refus:
        print(f"  REFUS {h} : {raison}")
    for _, h, _, a, n in a_faire:
        print(f"  {a:>7.2f} -> {n:>7.2f} ({n - a:+.2f})  {h}")
    if refus:
        raise SystemExit("ARRET : grille et catalogue divergent, rien n'est ecrit.")
    if "--ecrire" not in sys.argv:
        print("\na blanc. Relancer avec --ecrire.")
        return
    # Une relance ne doit pas ecraser le snapshot par les prix deja baisses.
    try:
        snap = json.load(open(SNAPSHOT))
    except FileNotFoundError:
        snap = {}
    for _, h, _, a, _ in a_faire:
        snap.setdefault(h, a)
    json.dump(snap, open(SNAPSHOT, "w"), indent=1)
    print(f"snapshot : {SNAPSHOT}")
    ecrire(a_faire)


if __name__ == "__main__":
    main()
