#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Redirige le lien de suivi des commandes vers notre propre page.

Le probleme repare ici : DSERS pousse dans Shopify le numero de suivi ET le
nom du transporteur d'origine. Shopify en deduit tout seul une URL vers le
site de ce transporteur, et la sert dans l'e-mail "commande expediee", dans
la page de statut de commande et dans l'historique client. Le filtrage
Track123 ne protege que /apps/track123 : ces trois endroits le contournent,
et renvoient la cliente sur le site du transporteur, en anglais ou en
chinois.

Le geste : reecrire company et url du fulfillment, en gardant le numero
reel intact. Le numero reste vrai et verifiable, seul le lien change de
destination.

ORDRE D'EXECUTION, il compte :
  1. DSERS pousse le fulfillment avec le vrai transporteur.
  2. Track123 ingere la commande et detecte le transporteur (sinon il perd
     le fil du colis).
  3. SEULEMENT ENSUITE, ce script reecrit company et url.
Lancer le script trop tot peut empecher Track123 de reconnaitre le
transporteur. Verifier sur /apps/track123 que le colis est suivi avant de
lancer --ecrire.

notifyCustomer : Shopify a deja envoye son e-mail d'expedition au moment ou
DSERS a cree le fulfillment. --notifier renvoie donc un second e-mail, avec
le bon lien cette fois. A n'utiliser que si le premier est parti avec le
mauvais lien, et jamais deux fois.

Usage :
    python3 suivi_lien_fulfillment.py --verifier
    python3 suivi_lien_fulfillment.py --ecrire [--notifier]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

NOTRE_URL = "https://chateliers.com/apps/track123"
NOTRE_NOM = "Chateliers"

LIRE = """
query {
  orders(first: 50, sortKey: CREATED_AT, reverse: true, query: "fulfillment_status:shipped OR fulfillment_status:partial") {
    nodes {
      name
      fulfillments(first: 10) {
        id
        status
        trackingInfo { company number url }
      }
    }
  }
}
"""

ECRIRE = """
mutation($id: ID!, $info: FulfillmentTrackingInput!, $notify: Boolean!) {
  fulfillmentTrackingInfoUpdate(fulfillmentId: $id, trackingInfoInput: $info, notifyCustomer: $notify) {
    fulfillment { id trackingInfo { company number url } }
    userErrors { field message }
  }
}
"""


def a_reecrire():
    """Rend la liste des fulfillments dont le lien ne pointe pas chez nous."""
    r = gql(LIRE)
    if "errors" in r:
        raise SystemExit(f"Lecture refusee : {r['errors']}")
    cibles = []
    for o in r["data"]["orders"]["nodes"]:
        for f in o["fulfillments"]:
            for t in f["trackingInfo"]:
                if not t.get("number"):
                    continue
                if (t.get("url") or "").startswith(NOTRE_URL):
                    continue
                cibles.append({
                    "commande": o["name"],
                    "fulfillment": f["id"],
                    "numero": t["number"],
                    "transporteur_origine": t.get("company"),
                    "url_origine": t.get("url"),
                })
    return cibles


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("--verifier", "--ecrire"):
        raise SystemExit(__doc__)
    ecrire = sys.argv[1] == "--ecrire"
    notifier = "--notifier" in sys.argv

    cibles = a_reecrire()
    if not cibles:
        print("Aucun fulfillment a reecrire : tous les liens pointent deja chez nous,")
        print("ou aucune commande n'est encore expediee.")
        return

    for c in cibles:
        print(f"{c['commande']}  n°{c['numero']}")
        print(f"   transporteur servi : {c['transporteur_origine']}")
        print(f"   lien servi         : {c['url_origine']}")
        print(f"   deviendra          : {NOTRE_NOM} / {NOTRE_URL}")

    if not ecrire:
        print(f"\n--verifier : aucune ecriture. {len(cibles)} fulfillment(s) concerne(s).")
        return

    for c in cibles:
        info = {"company": NOTRE_NOM, "number": c["numero"], "url": NOTRE_URL}
        r = gql(ECRIRE, {"id": c["fulfillment"], "info": info, "notify": notifier})
        bloc = r.get("data", {}).get("fulfillmentTrackingInfoUpdate") or {}
        erreurs = bloc.get("userErrors") or r.get("errors")
        if erreurs:
            print(f"\n{c['commande']} : ecriture refusee : {erreurs}")
            continue
        servi = bloc["fulfillment"]["trackingInfo"]
        print(f"\n{c['commande']} : relu {servi}")

    print(f"\nTermine. E-mail client : {'envoye' if notifier else 'non envoye'}.")


if __name__ == "__main__":
    main()
