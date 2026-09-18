#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rattache les cinq visuels « Livraison offerte en France » a leurs arbres.

Ces cinq images avaient ete detachees le 14/09 (registre § 10.4) avant la revue
Merchant Center. Elles n'ont jamais ete retirees pour mensonge : la livraison
EST offerte en France metropolitaine, sans minimum. Elles l'ont ete parce que
Google n'aime pas le texte promotionnel incruste sur une image produit, et que
les 27 offres n'etaient pas encore approuvees. Decision de Raji du 17/09 : elles
reviennent.

Ne reviennent PAS, et chacune pour sa raison :
  - le carton du Massif, « Expedie de France, recu en 2 a 7 jours » : faux sur
    les deux moities. Le fournisseur expedie, et aucune commande n'a encore ete
    recue, donc aucun delai n'est constate. La phrase est dans `interdits.py`.
  - le jouet, « Offert des qu'un arbre est au panier » : le jouet n'est offert
    que sur les paliers PACK, pas sur l'arbre seul. La phrase promet plus que la
    mecanique ne donne.
  - les trois visuels du kit du Massif : affirmations que personne n'a
    constatees.

APRES CE SCRIPT : surveiller le flux Merchant Center pendant deux jours. Le
canal Google & YouTube envoie TOUTES les images d'un produit, sans exclusion ;
si Google refuse une de ces cinq fiches, relancer avec --detacher.

Usage : python3 gmc_images_rattacher.py            essai a blanc
        python3 gmc_images_rattacher.py --ecrire   rattache
        python3 gmc_images_rattacher.py --detacher retour arriere
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "images-detachees.json"
HORS_JEU = {"le-massif", "jouet-a-macher-a-lherbe-a-chat"}

MAJ = """mutation($input:[FileUpdateInput!]!){ fileUpdate(files:$input){
  files{ id } userErrors{ field message } } }"""
ORDRE = """mutation($id:ID!,$moves:[MoveInput!]!){ productReorderMedia(id:$id, moves:$moves){
  job{ id } userErrors{ field message } } }"""
LIRE = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on Product { id handle
  media(first:30){ nodes{ id ... on MediaImage { alt } } } } } }"""


def cibles():
    return [x for x in json.loads(SAUVEGARDE.read_text()) if x["handle"] not in HORS_JEU]


def main():
    ecrire = "--ecrire" in sys.argv
    detacher = "--detacher" in sys.argv
    lot = cibles()
    print(f"{len(lot)} visuel(s) « Livraison offerte en France »")
    for x in lot:
        print(f"  {x['handle']} : position {x['position']}")
    if not ecrire and not detacher:
        print("Essai a blanc. --ecrire pour rattacher, --detacher pour revenir.")
        return 0

    cle = "referencesToRemove" if detacher else "referencesToAdd"
    entrees = [{"id": x["mediaId"], cle: [x["productId"]]} for x in lot]
    r = gql(MAJ, {"input": entrees})
    err = r["data"]["fileUpdate"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET : {err}")
    print("detache." if detacher else "rattache.")

    if not detacher:
        # Rattachee, l'image arrive en derniere position : on la remet a la
        # sienne, sinon elle passe devant des visuels qui portent le produit.
        for x in lot:
            r = gql(ORDRE, {"id": x["productId"],
                            "moves": [{"id": x["mediaId"], "newPosition": str(x["position"] - 1)}]})
            err = r["data"]["productReorderMedia"]["userErrors"]
            if err:
                print(f"  ordre {x['handle']} : {err}")

    ids = [x["productId"] for x in lot]
    relu = gql(LIRE, {"ids": ids})
    manques = []
    for n in relu["data"]["nodes"]:
        if not n:
            continue
        porte = any("ivraison offerte" in (m.get("alt") or "")
                    or m["id"] in [x["mediaId"] for x in lot]
                    for m in n["media"]["nodes"])
        attendu = not detacher
        if porte != attendu:
            manques.append(f"{n['handle']} porte={porte} attendu={attendu}")
        print(f"  {n['handle']} : {len(n['media']['nodes'])} media(s)")
    print("Relecture :", "conforme" if not manques else f"ECHEC {manques}")
    return 1 if manques else 0


sys.exit(main())
