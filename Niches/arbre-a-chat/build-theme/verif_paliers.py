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
                      GRIFFOIR, FEUILLE, _prix_cout, _regles)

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
# Hausse du 2026-09-25 (decision de Raji) : les quatre poteaux de rechange
# passent de 14,90 / 27,90 / 49,90 a 19,90 / 32,90 / 54,90, les trois variantes
# montant de 5,00 EUR. Deux lignes de cette table en dependent, et elles seules :
# le palier Durable du Massif, qui contient le poteau lot de 2, et le palier
# Essentiel des fiches poteau. L'economie ne bouge sur ni l'un ni l'autre : elle
# porte sur le griffoir (29,50) et sur l'herbe a chat (4,95), pas sur le poteau.
# Baisse du 2026-09-25 (decision de Raji, meme session que la hausse ci-dessus) :
# le Massif passe de 249,00 a 229,00 EUR. 209,00 avait ete demande, puis ecarte
# parce que le plancher x2 y supprimait les DEUX paliers pack du produit phare
# (Essentiel a x1,87, Durable a x1,96) : la fiche serait tombee a une seule
# carte, sans barre ni economie. 229,00 est la coupe la plus profonde qui les
# garde, Essentiel a x2,03. Le point de rupture exact est 225,62 EUR, et il est
# tenu par le griffoir vertical (30,23 EUR de cout pour 59,00), pas par le
# Massif.
REFERENCE = {
    ("le-massif", "essentiel"): (288.00, 29.50, 258.50),
    ("le-massif", "durable"): (320.90, 29.50, 291.40),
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
    ("poteau-sisal-de-rechange", "essentiel"): (29.80, 4.95, 24.85),
}


def gql(q):
    req = urllib.request.Request(
        f"https://{SHOP}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q}).encode(),
        headers={"X-Shopify-Access-Token": TOK, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


def catalogue():
    """handle -> {variante: (prix, cout)}. Le titre de variante fait la cle.

    Fusion du 2026-09-13 : "offerts" porte la valeur brute (liste de cles)
    du metachamp fiche.offerts, source des offerts d'un palier dans
    paliers.calculer() (guide + pieces materielles, jouet ajoute a part).
    Absent ou vide -> [], jamais None (calculer() en fait une liste tout de
    suite, pas de cas particulier a gerer plus loin).
    """
    q = """{ products(first:60){ nodes{ handle status
             variants(first:30){ nodes{ title price
               inventoryItem{ unitCost{ amount } } } }
             metafield(namespace:"fiche", key:"offerts"){ value } } } }"""
    out = {}
    for p in gql(q)["data"]["products"]["nodes"]:
        vs = {}
        for v in p["variants"]["nodes"]:
            uc = v["inventoryItem"]["unitCost"]
            vs[v["title"]] = (float(v["price"]), float(uc["amount"]) if uc else None)
        mf = p["metafield"]
        offerts = json.loads(mf["value"]) if mf else []
        out[p["handle"]] = {"variants": vs, "status": p["status"], "offerts": offerts}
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


def verifier_centimes_pairs(cat):
    """Garde ajoutee le 13/09 (revue finale) : TAUX vaut 0.50 (paliers.py),
    une remise est donc exactement une moitie de prix. Un prix dont le
    centime est impair (ex. 34,91) donne une moitie non entiere en centimes
    (17,455) : Python (round(), banker's rounding) et le moteur de remise
    Shopify au checkout n'arrondissent pas forcement pareil sur ce cas
    limite, et l'affiche (calcule ici) peut alors diverger de l'encaisse
    (calcule par Shopify) d'un centime. Aucun prix du catalogue actuel n'est
    dans ce cas (tout finit par ,X0), mais rien n'empechait hier un futur
    prix impair de passer sans qu'aucun controle ne le voie venir.

    Verifie tout handle qui apparait un jour comme REMISABLE dans une regle
    de _regles() (celui dont le prix est coupe en deux), pas les
    declencheurs : un declencheur n'est jamais divise, seul le remisable
    l'est.
    """
    print("\ncentimes pairs sur tout remisable (moitie de prix exacte)")
    remisables = set()
    for _nom, _declencheurs, remisables_regle, _quantite in _regles():
        remisables.update(remisables_regle)
    for handle in sorted(remisables):
        if handle not in cat:
            exiger(False, f"  {handle} (remisable) : introuvable au catalogue")
            continue
        for titre_variante, (prix, _cout) in cat[handle]["variants"].items():
            cents = round(prix * 100)
            variante = f" ({titre_variante})" if titre_variante else ""
            exiger(cents % 2 == 0,
                   f"  {handle}{variante} : {prix:.2f} € = {cents} centimes, "
                   f"pair attendu (moitie exacte)")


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
    verifier_centimes_pairs(cat)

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
