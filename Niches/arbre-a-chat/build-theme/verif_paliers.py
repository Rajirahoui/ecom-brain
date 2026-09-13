#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recalcule les paliers depuis le catalogue live et refuse tout ecart.

Usage : python3 verif_paliers.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import (FICHES, PLANCHER, TAUX, calculer,  # noqa: E402
                      GRIFFOIR, FEUILLE, _prix_cout)

SHOP = os.environ["SHOPIFY_SHOP"]
TOK = os.environ["SHOPIFY_ACCESS_TOKEN"]

# Table de reference ecrite en dur, tiree de la spec, independante du calcul
# de paliers.py. Revue de tache 1 : comparer p["economie"] a
# remise_du_panier(p["composants"]) est une tautologie, la fonction qui
# produit la valeur ne peut jamais se contredire elle-meme. Ici, une valeur
# tapee a la main contre une valeur calculee : une regression dans
# _regles() (handle mal recopie, liste remisable inversee, taux qui derive)
# a maintenant quelque chose de fixe a heurter.
# cle : (handle, cle_de_palier) -> (barre, economie, pack)
#
# Ruling du 13/09 (decision finale sur les remises, tache 3) : le palier
# Durable du Massif n'encaisse plus qu'une seule remise (le griffoir, pas
# le poteau) : economie 29,50 au lieu de 43,45, pack 306,40 au lieu de
# 292,45. `CH-REMISE-ARBRES` ne porte plus le poteau dans sa liste
# remisable, la remise ne peut plus s'y poser.
REFERENCE = {
    ("le-massif", "essentiel"): (308.00, 29.50, 278.50),
    ("le-massif", "durable"): (335.90, 29.50, 306.40),
    ("arbre-a-chat-170-cm-multi-niveaux", "essentiel"): (258.00, 29.50, 228.50),
    ("arbre-a-chat-du-sol-au-plafond-5-niveaux", "essentiel"): (208.00, 29.50, 178.50),
    ("arbre-a-chat-multi-niveaux-double-niche", "essentiel"): (198.00, 29.50, 168.50),
    ("arbre-a-chat-compact-2-configurations", "essentiel"): (188.00, 29.50, 158.50),
    ("arbre-a-chat-nid-ferme-entree-de-gamme", "essentiel"): (158.00, 29.50, 128.50),
    (GRIFFOIR, "essentiel"): (103.90, 22.45, 81.45),
    (FEUILLE, "essentiel"): (79.80, 17.45, 62.35),
    ("griffoir-mural-sisal-forme-souris", "essentiel"): (79.80, 17.45, 62.35),
    ("parcours-mural-5-elements", "essentiel"): (198.90, 24.95, 173.95),
    ("parcours-mural-3-elements", "essentiel"): (168.90, 24.95, 143.95),
    ("hamac-mural", "essentiel"): (94.80, 22.45, 72.35),
    ("poteau-sisal-de-rechange", "essentiel"): (24.80, 4.95, 19.85),
}


def gql(q):
    req = urllib.request.Request(
        f"https://{SHOP}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q}).encode(),
        headers={"X-Shopify-Access-Token": TOK, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


def catalogue():
    """handle -> {variante: (prix, cout)}. Le titre de variante fait la cle."""
    q = """{ products(first:60){ nodes{ handle status
             variants(first:5){ nodes{ title price
               inventoryItem{ unitCost{ amount } } } } } } }"""
    out = {}
    for p in gql(q)["data"]["products"]["nodes"]:
        vs = {}
        for v in p["variants"]["nodes"]:
            uc = v["inventoryItem"]["unitCost"]
            vs[v["title"]] = (float(v["price"]), float(uc["amount"]) if uc else None)
        out[p["handle"]] = {"variants": vs, "status": p["status"]}
    return out


ECHECS = []


def exiger(condition, message):
    if condition:
        print("  ok   ", message)
    else:
        print("  ECHEC", message)
        ECHECS.append(message)


def verifier_exclues_justifiees(cat):
    """Prouve par le calcul, pas par un commentaire, que les deux fiches
    EXCLUES tombent bien sous le plancher de marge si on leur donnait le
    pack essentiel qu'aurait n'importe quelle autre fiche de leur famille
    (le complement le plus proche, remise a moitie prix du moins cher des
    deux lignes : la meme arithmetique que tout autre palier a un seul
    complement dans ce fichier).

    Ce calcul ne passe pas par remise_du_panier() : ces deux handles sont,
    a raison, absents des declencheurs de toutes les regles de _regles(),
    donc la remise n'y appliquerait jamais rien et masquerait la vraie
    raison de l'exclusion derriere une technicalite. La question posee ici
    est economique, pas mecanique : « si on lui donnait le meme pack qu'aux
    autres, tiendrait-il le plancher ? » La reponse doit etre non pour les
    deux.
    """
    print("\nfiches exclues : preuve chiffree du plancher (hypothese)")
    for handle, complement in (
            ("arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac", GRIFFOIR),
            ("planche-murale-sisal-lot-de-2", FEUILLE)):
        prix_f, cout_f = _prix_cout(cat, handle, None)
        prix_c, cout_c = _prix_cout(cat, complement, None)
        somme = round(prix_f + prix_c, 2)
        eco = round(min(prix_f, prix_c) * TAUX, 2)
        pack = round(somme - eco, 2)
        cout = cout_f + cout_c
        marge = round(pack / cout, 4)
        exiger(marge < PLANCHER,
               f"  {handle} + {complement} : pack hypothetique {pack} "
               f"(cout {cout:.2f}) -> marge {marge:.2f} < plancher {PLANCHER}, "
               f"exclusion justifiee par le chiffre")


def metachamps():
    q = """{ products(first:60){ nodes{ handle
             metafield(namespace:"fiche", key:"paliers"){ value } } } }"""
    return {p["handle"]: (p["metafield"]["value"] if p["metafield"] else None)
            for p in gql(q)["data"]["products"]["nodes"]}


def main():
    cat = catalogue()
    # Ruling 1 du scan de pre-vol : on controle les 20 fiches ecrites,
    # pas seulement les 16 qui portent un pack.
    from paliers import EXCLUES, SANS_PACK
    toutes = list(FICHES) + list(EXCLUES) + list(SANS_PACK)
    reference_vue = set()
    for handle in toutes:
        print(f"\n{handle}")
        exiger(handle in cat, f"{handle} existe au catalogue")
        if handle not in cat:
            continue
        calcules = calculer(handle, cat)
        if handle in EXCLUES or handle in SANS_PACK:
            exiger(len(calcules) == 1,
                   f"  fiche exclue : un seul palier, {len(calcules)} calcule(s)")
        else:
            exiger(len(calcules) == len(FICHES[handle]),
                   f"{len(FICHES[handle])} paliers attendus, {len(calcules)} calcules")
        for p in calcules:
            for c in p["composants"]:
                exiger(c["handle"] in cat, f"  composant {c['handle']} existe")
            if p["cle"] == "seul":
                exiger(p["barre"] is None, "  le palier seul n'a pas de barre")
                continue
            somme = round(sum(c["prix"] for c in p["composants"]), 2)
            exiger(abs(p["barre"] - somme) < 0.005,
                   f"  barre {p['barre']} = somme reelle {somme}")
            cle_ref = (handle, p["cle"])
            if cle_ref in REFERENCE:
                reference_vue.add(cle_ref)
                barre_ref, eco_ref, pack_ref = REFERENCE[cle_ref]
                exiger(abs(p["barre"] - barre_ref) < 0.005,
                       f"  barre {p['barre']} = reference spec {barre_ref}")
                exiger(abs(p["economie"] - eco_ref) < 0.005,
                       f"  economie {p['economie']} = reference spec {eco_ref}")
                exiger(abs(p["prix"] - pack_ref) < 0.005,
                       f"  pack {p['prix']} = reference spec {pack_ref}")
            exiger(p["marge"] >= PLANCHER,
                   f"  marge {p['marge']:.2f} >= plancher {PLANCHER}")

    verifier_exclues_justifiees(cat)

    exiger(reference_vue == set(REFERENCE),
           f"  {len(reference_vue)}/{len(REFERENCE)} lignes de la table de "
           f"reference verifiees")

    mf = metachamps()
    print("\nmetachamp fiche.paliers")
    for handle in toutes:
        brut = mf.get(handle)
        exiger(brut is not None, f"  {handle} porte fiche.paliers")
        if not brut:
            continue
        ecrits = json.loads(brut)
        calcules = [{k: v for k, v in p.items() if k != "marge"}
                    for p in calculer(handle, cat)]
        exiger(ecrits == calcules, f"  {handle} : le metachamp egale le calcul")

    print(f"\n{len(ECHECS)} echec(s)")
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
