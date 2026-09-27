#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ecrit le numero de suivi d'une commande, avec notre propre lien de suivi.

Pourquoi ne pas laisser DSERS le faire : DSERS pousse le numero ET le nom du
transporteur d'origine. Shopify rend alors, dans l'e-mail d'expedition et dans
la page de statut, "<transporteur> numero de suivi : <numero>" avec un lien
vers le site de ce transporteur. Ni le filtrage Track123 ni la redirection des
liens natifs ne couvrent le NOM affiche.

Le geste : ecrire nous-memes le couple (numero reel, url de notre page). Le
numero reste vrai et verifiable. Le nom du transporteur n'est pas remplace par
un faux : on le laisse vide, et le gabarit rend alors "numero de suivi" tout
court. Ecrire "Chateliers" a la place serait une affirmation fausse, donc un
mensonge au sens du gate, pour un gain nul.

Deux temps voulus :
  --ecrire            pose le numero SANS prevenir la cliente, et relit ce que
                      Shopify a stocke (il peut deviner un transporteur seul).
  --ecrire --notifier envoie l'e-mail d'expedition une fois le contenu verifie.

ORDRE, appris a la dure sur #1002 : apres le premier passage, Track123 reecrit
l'url en y ajoutant le numero (.../apps/track123?nums=<numero>&utm_...), ce qui
fait atterrir la cliente DIRECTEMENT sur son colis au lieu du formulaire. Si on
repasse ensuite avec l'url nue, on efface ce travail juste avant l'envoi et
l'e-mail part avec le mauvais lien. Le script conserve donc l'url deja en place
quand elle pointe vers notre page : il n'ecrase que ce qui pointe ailleurs.

Usage :
    python3 suivi_pousser_numero.py --verifier <#commande>
    python3 suivi_pousser_numero.py --ecrire <#commande> <numero> [--notifier]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

NOTRE_URL = "https://chateliers.com/apps/track123"

LIRE = """
query($q: String!) {
  orders(first: 5, query: $q) {
    nodes {
      id name displayFulfillmentStatus
      customer { firstName lastName email }
      fulfillments(first: 10) { id status trackingInfo { company number url } }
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


def commande(nom):
    r = gql(LIRE, {"q": f"name:{nom}"})
    if "errors" in r:
        raise SystemExit(f"Lecture refusee : {r['errors']}")
    n = r["data"]["orders"]["nodes"]
    if not n:
        raise SystemExit(f"Commande {nom} introuvable.")
    return n[0]


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    action, nom = sys.argv[1], sys.argv[2]
    notifier = "--notifier" in sys.argv

    o = commande(nom)
    cl = o.get("customer") or {}
    print(f"{o['name']}  {o['displayFulfillmentStatus']}  ({cl.get('firstName')} {cl.get('lastName')})")
    for f in o["fulfillments"]:
        print(f"  fulfillment {f['status']} : {f['trackingInfo']}")

    if action == "--verifier":
        return

    if len(sys.argv) < 4 or sys.argv[3].startswith("--"):
        raise SystemExit("Il manque le numero de suivi.")
    numero = sys.argv[3]

    actifs = [f for f in o["fulfillments"] if f["status"] == "SUCCESS"]
    if not actifs:
        raise SystemExit("Aucun fulfillment reussi : rien ou poser le numero.")
    if len(actifs) > 1:
        raise SystemExit(f"{len(actifs)} fulfillments : trancher a la main, le script refuse de choisir.")

    # Si Track123 a deja pose une url vers NOTRE page (avec le numero dedans),
    # on la garde : la reecrire nue renverrait la cliente sur le formulaire.
    deja = next((t.get("url") or "" for t in actifs[0]["trackingInfo"]), "")
    url = deja if deja.startswith(NOTRE_URL) else NOTRE_URL
    if url != NOTRE_URL:
        print(f"  url deja posee par Track123, conservee : {url[:80]}...")

    info = {"number": numero, "url": url}
    print(f"\n-> {numero} + {url[:70]}   e-mail client : {'OUI' if notifier else 'non'}")
    r = gql(ECRIRE, {"id": actifs[0]["id"], "info": info, "notify": notifier})
    bloc = (r.get("data") or {}).get("fulfillmentTrackingInfoUpdate") or {}
    erreurs = bloc.get("userErrors") or r.get("errors")
    if erreurs:
        raise SystemExit(f"Ecriture refusee : {erreurs}")

    # Relecture : Shopify peut deduire un transporteur du format du numero.
    relu = commande(nom)
    for f in relu["fulfillments"]:
        print(f"  relu : {f['trackingInfo']}")


if __name__ == "__main__":
    main()
