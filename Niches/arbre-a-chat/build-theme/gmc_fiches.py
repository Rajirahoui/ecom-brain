#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire des fiches publiques le dossier de sourcing et l'allegation de matiere.

Trois fiches citent leur fournisseur en clair sur la page servie, ce qui contredit
la marque du flux (Chateliers) et expose le sourcing :
  - arbre 184 cm : « fiche fabricant PAWZ Road, jumeau Amazon FR B0CQXKC4FD »
  - arbre 170 cm : « fiche fournisseur AliExpress 1005008998367322 »
  - Le Massif    : « ref. AMT0279BG »

Piege trouve a l'execution : deux de ces trois chaines ne vivent PAS dans
descriptionHtml mais dans des metachamps (`specs.matieres`, `fiche.bandes`), donc
un script qui ne toucherait que la description laisserait le texte en ligne tout
en semblant avoir travaille.

Et le titre du Massif annonce « bois massif » alors que la matiere n'a jamais ete
relevee : le jumeau de la meme famille est en panneau de particules. Le nom de
gamme reste, l'allegation part. La note de provenance reste elle aussi, seul
l'identifiant fournisseur disparait.

Usage :
    python3 gmc_fiches.py            # dry-run
    python3 gmc_fiches.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
SAUVEGARDE = Path(__file__).parent / "backup-fiches-2026-09-14"

A_184 = "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac"
A_170 = "arbre-a-chat-170-cm-multi-niveaux"

# handle -> liste de (ancien, nouveau) dans descriptionHtml
DESCRIPTIONS = {
    "le-massif": [
        ("Donnée relevée sur la fiche technique du fournisseur, réf. AMT0279BG.",
         "Donnée relevée sur la fiche technique du fournisseur."),
    ],
}

# handle -> namespace.key -> liste de (ancien, nouveau)
METACHAMPS = {
    A_184: {
        "specs.matieres": [
            ("Données : fiche fabricant PAWZ Road, jumeau Amazon FR B0CQXKC4FD, relevée le 28/08.",
             "Données relevées sur la fiche technique du fournisseur le 28/08."),
        ],
        "fiche.bandes": [
            ("Ces trois cotes viennent de la fiche fabricant PAWZ Road et de son jumeau vendu sur Amazon.",
             "Ces trois cotes viennent de la fiche technique du fournisseur."),
        ],
    },
    A_170: {
        "specs.matieres": [
            ("Données : fiche fournisseur AliExpress 1005008998367322, relevée le 30/08.",
             "Données relevées sur la fiche technique du fournisseur le 30/08."),
        ],
    },
}

TITRES = {
    "le-massif": ("Le Massif · arbre à chat en bois massif", "Le Massif · arbre à chat en bois"),
}

LIRE = """{ products(first:50){ nodes{ id handle title descriptionHtml
            metafields(first:40){ nodes{ namespace key type value } } } } }"""


def appliquer(texte, paires, ou):
    for ancien, nouveau in paires:
        if ancien not in texte:
            print(f"  ATTENTION {ou} : fragment introuvable, rien change")
            print(f"    cherche : {ancien[:70]}")
            continue
        texte = texte.replace(ancien, nouveau)
        print(f"  OK {ou} : reference fournisseur retiree")
    return texte


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    d = gql(LIRE)["data"]["products"]["nodes"]
    produits = {p["handle"]: p for p in d}
    (SAUVEGARDE / "produits.json").write_text(
        json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

    maj_produits, maj_metachamps = [], []

    for handle, paires in DESCRIPTIONS.items():
        p = produits[handle]
        corps = appliquer(p["descriptionHtml"], paires, f"{handle}/description")
        entree = {"id": p["id"], "descriptionHtml": corps}
        if handle in TITRES:
            ancien, nouveau = TITRES[handle]
            if p["title"] != ancien:
                print(f"  ATTENTION {handle} : titre inattendu « {p['title']} », titre non change")
            else:
                entree["title"] = nouveau
                print(f"  OK {handle} : titre « {nouveau} »")
        maj_produits.append(entree)

    for handle, champs in METACHAMPS.items():
        p = produits[handle]
        index = {f"{m['namespace']}.{m['key']}": m for m in p["metafields"]["nodes"]}
        for cle, paires in champs.items():
            m = index.get(cle)
            if m is None:
                print(f"  ATTENTION {handle} : metachamp {cle} absent")
                continue
            valeur = appliquer(m["value"], paires, f"{handle}/{cle}")
            if m["type"] == "json":
                # Un JSON casse rendrait la fiche muette sans lever d'erreur cote Shopify.
                json.loads(valeur)
            if valeur != m["value"]:
                ns, key = cle.split(".", 1)
                maj_metachamps.append({"ownerId": p["id"], "namespace": ns, "key": key,
                                       "type": m["type"], "value": valeur})

    print(f"\n{len(maj_produits)} produit(s), {len(maj_metachamps)} metachamp(s) a ecrire")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return

    for entree in maj_produits:
        r = gql("""mutation($p:ProductUpdateInput!){
                     productUpdate(product:$p){ product{ handle title } userErrors{ field message } } }""",
                {"p": entree})
        erreurs = r["data"]["productUpdate"]["userErrors"]
        print("productUpdate :", erreurs or r["data"]["productUpdate"]["product"]["handle"])

    if maj_metachamps:
        r = gql("""mutation($m:[MetafieldsSetInput!]!){
                     metafieldsSet(metafields:$m){ metafields{ key } userErrors{ field message } } }""",
                {"m": maj_metachamps})
        erreurs = r["data"]["metafieldsSet"]["userErrors"]
        print("metafieldsSet :", erreurs or [m["key"] for m in r["data"]["metafieldsSet"]["metafields"]])


main()
