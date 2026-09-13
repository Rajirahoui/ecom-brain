#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HISTORIQUE, remise supprimee le 13/09 : ce script ne s'execute plus.

Etendait la remise « Jouet offert pour tout arbre à chat » aux trois familles
(arbres-a-chat, griffoirs, arbres-muraux). Cette extension meme est ce qui a
cree le conflit trouve en revue finale du 13/09 (point 2) : les trois
collections declenchantes sont EXACTEMENT celles des quatre regles
CH-REMISE-*, et Shopify ne consomme une ligne declencheuse que pour une
seule regle. Eprouve sur trois vrais paniers (voir verif_offerts.py) : la
regle de famille gagnait systematiquement, le jouet repartait facture
4,90 EUR malgre la promesse d'offre. La remise BXGY (id gardee dans
verif_offerts.py, REMISE_JOUET) a ete supprimee ; le jouet reste une
inclusion physique au carton (fiche.offerts, ecrire_offerts_jouet.py), plus
jamais une ligne de panier issue du bloc formules. Fichier garde pour la
trace de decision, pas pour etre rejoue -- relance sur un ID de remise
supprime, `lire()` echoue des le premier appel.

Etendait la remise (BXGY) : le jouet part deja comme inclusion physique au
carton sur les paliers pack. Elle couvrait le cas ou le client ajoutait
lui-meme le produit jouet a son panier depuis sa fiche, en presence d'un
autre article d'une des familles promises. Sans extension, ce client aurait
ete facture 4,90 EUR pour un article annonce offert deux blocs plus haut sur
les fiches griffoir et mural -- mais avec extension, c'est un AUTRE client
(celui qui prend le griffoir/l'arbre/le mural EN MEME TEMPS que le jouet) qui
se retrouvait facture le jouet, la remise de famille ayant gagne le
declencheur partage. Aucune des deux versions n'etait sans faille.

Ne touche a aucune des quatre regles CH-REMISE-* (closes, verifiees par
verif_remises.py) : autre regle, autre script, meme piege documente dans
creer_remises.py -- `add` sur les collections declenchantes est additif,
pas un remplacement, donc on garde `arbres-a-chat` sans le repasser en
argument, on ajoute seulement les deux nouvelles.

Usage :
    python3 etendre_remise_jouet.py --verifier   n'ecrit rien, affiche l'etat
    python3 etendre_remise_jouet.py --ecrire      etend et renomme, puis revalide
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

REMISE_ID = "gid://shopify/DiscountAutomaticNode/2629797675391"
NOUVEAU_TITRE = "Jouet offert avec toute formule complète"
COLLECTIONS_A_AJOUTER = ["griffoirs", "arbres-muraux"]
COLLECTIONS_ATTENDUES_APRES = {"arbres-a-chat", "griffoirs", "arbres-muraux"}

ECRIRE = "--ecrire" in sys.argv

LECTURE = """
{ automaticDiscountNode(id: "%s") {
  automaticDiscount {
    __typename
    ... on DiscountAutomaticBxgy {
      title status startsAt endsAt
      combinesWith { productDiscounts orderDiscounts shippingDiscounts }
      customerBuys {
        value { __typename ... on DiscountQuantity { quantity } }
        items { __typename
          ... on DiscountCollections { collections(first:10){ nodes{ id handle } } }
        }
      }
      customerGets {
        value { __typename ... on DiscountOnQuantity {
          quantity{ quantity } effect{ ... on DiscountPercentage { percentage } } } }
        items { __typename
          ... on DiscountProducts { products(first:10){ nodes{ id handle } } }
        }
      }
    }
  }
} }""" % REMISE_ID

MISE_A_JOUR = """
mutation($id:ID!,$d:DiscountAutomaticBxgyInput!){
  discountAutomaticBxgyUpdate(id:$id, automaticBxgyDiscount:$d){
    automaticDiscountNode{ id }
    userErrors{ field message } } }"""


def collection_gid(handle):
    ids = json.loads((Path(__file__).parent / "collection_ids.json").read_text(encoding="utf-8"))
    if handle not in ids:
        raise SystemExit(f"ARRET : collection {handle} absente de collection_ids.json")
    return ids[handle]


def lire():
    d = gql(LECTURE)["data"]["automaticDiscountNode"]["automaticDiscount"]
    if d["__typename"] != "DiscountAutomaticBxgy":
        raise SystemExit(f"ARRET : type inattendu {d['__typename']}")
    return d


def main():
    d = lire()
    collections_avant = {c["handle"] for c in d["customerBuys"]["items"]["collections"]["nodes"]}
    print(f"titre actuel      : {d['title']}")
    print(f"statut            : {d['status']}")
    print(f"collections avant : {sorted(collections_avant)}")
    print(f"combinesWith      : {d['combinesWith']}")

    # Anti-clobber : on part de l'etat reellement lu a l'instant, pas d'une
    # supposition figee lors de l'exploration initiale.
    a_ajouter = [h for h in COLLECTIONS_A_AJOUTER if h not in collections_avant]
    if not a_ajouter:
        print("\nrien a ajouter : les collections attendues sont deja toutes presentes")
    else:
        print(f"\na ajouter : {a_ajouter}")

    if not ECRIRE:
        print("\n(--verifier, rien ecrit)")
        return 0

    jouet_gets = {p["handle"]: p["id"] for p in d["customerGets"]["items"]["products"]["nodes"]}

    payload = {
        "title": NOUVEAU_TITRE,
        "startsAt": d["startsAt"],
        "combinesWith": d["combinesWith"],
        "customerBuys": {
            "value": {"quantity": d["customerBuys"]["value"]["quantity"]},
            "items": {"collections": {"add": [collection_gid(h) for h in a_ajouter]}},
        },
        "customerGets": {
            # Reaffirme le meme produit gets (idempotent) : le meme principe
            # additif que pour buys, on ne s'appuie pas sur le silence de
            # l'API pour deviner qu'un champ omis reste inchange.
            "value": {"discountOnQuantity": {
                "quantity": str(d["customerGets"]["value"]["quantity"]["quantity"]),
                "effect": {"percentage": d["customerGets"]["value"]["effect"]["percentage"]}}},
            "items": {"products": {"productsToAdd": list(jouet_gets.values())}},
        },
    }
    if d["endsAt"]:
        payload["endsAt"] = d["endsAt"]

    r = gql(MISE_A_JOUR, {"id": REMISE_ID, "d": payload})
    err = r["data"]["discountAutomaticBxgyUpdate"]["userErrors"]
    if err:
        raise SystemExit(f"ERREUR discountAutomaticBxgyUpdate : {err}")
    print("\nregle mise a jour")

    d2 = lire()
    collections_apres = {c["handle"] for c in d2["customerBuys"]["items"]["collections"]["nodes"]}
    print(f"titre apres      : {d2['title']}")
    print(f"collections apres: {sorted(collections_apres)}")

    ok = (d2["title"] == NOUVEAU_TITRE
          and collections_apres == COLLECTIONS_ATTENDUES_APRES
          and d2["status"] == "ACTIVE")
    if not ok:
        raise SystemExit("ECHEC verification post-ecriture : titre ou collections ne correspondent pas")
    print("\nrelu et verifie : la remise couvre exactement les trois collections attendues")
    return 0


if __name__ == "__main__":
    sys.exit(main())
