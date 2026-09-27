#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aligne les phrases de /pages/suivi-de-commande sur ce que la page de suivi
montrera vraiment une fois Track123 filtre.

Deux phrases deviennent fausses des qu'on active le mode dropshipping de
Track123 et qu'on redirige le lien de suivi vers /apps/track123 :

  1. "Le suivi affiche la position du colis et l'historique du transporteur."
     La position brute et l'historique du transporteur d'origine sont
     precisement ce que le filtre retire.
  2. "vous recevez un e-mail contenant votre numero de suivi et le lien du
     transporteur" : le lien pousse dans le fulfillment pointera vers notre
     propre page de suivi, pas vers le site du transporteur.

Le gate HALAL n'interdit pas de taire un detail, il interdit d'affirmer un
faux. Ces deux phrases sont des affirmations : elles se corrigent avant le
reglage de l'app, pas apres.

Idempotent : relance sans effet si les phrases cibles sont deja en place.

Usage :
    python3 suivi_phrases.py --verifier   # lit seulement, n'ecrit rien
    python3 suivi_phrases.py --ecrire
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

PAGE_ID = "gid://shopify/Page/711758938495"  # /pages/suivi-de-commande

# (ancien, nouveau) — l'ancien doit matcher au caractere pres, sinon on s'arrete.
REMPLACEMENTS = [
    (
        "Le suivi affiche la position du colis et l'historique du transporteur.",
        "Le suivi affiche les étapes de votre colis, de la préparation à la livraison.",
    ),
    (
        "vous recevez un e-mail contenant votre numéro de suivi et le lien du transporteur.",
        "vous recevez un e-mail contenant votre numéro de suivi et le lien vers cette page.",
    ),
]

LIRE = """
query($id: ID!) { page(id: $id) { id handle title body } }
"""

ECRIRE = """
mutation($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) {
    page { id handle }
    userErrors { field message }
  }
}
"""


def lire_corps():
    r = gql(LIRE, {"id": PAGE_ID})
    if "errors" in r:
        raise SystemExit(f"Lecture refusee : {r['errors']}")
    return r["data"]["page"]["body"]


def appliquer(corps):
    """Rend (nouveau_corps, journal). Journal : une ligne par remplacement."""
    journal = []
    for ancien, nouveau in REMPLACEMENTS:
        if nouveau in corps:
            journal.append(("deja", nouveau))
            continue
        if ancien not in corps:
            journal.append(("introuvable", ancien))
            continue
        corps = corps.replace(ancien, nouveau)
        journal.append(("remplace", nouveau))
    return corps, journal


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("--verifier", "--ecrire"):
        raise SystemExit(__doc__)
    ecrire = sys.argv[1] == "--ecrire"

    corps = lire_corps()
    nouveau, journal = appliquer(corps)

    for etat, texte in journal:
        print(f"[{etat}] {texte[:90]}")

    if any(etat == "introuvable" for etat, _ in journal):
        raise SystemExit(
            "\nUne phrase cible est introuvable : la page a change depuis le releve.\n"
            "Relire le corps servi avant d'ecrire quoi que ce soit."
        )

    if nouveau == corps:
        print("\nRien a ecrire, la page porte deja les deux phrases corrigees.")
        return

    if not ecrire:
        print("\n--verifier : aucune ecriture. Relancer avec --ecrire pour appliquer.")
        return

    r = gql(ECRIRE, {"id": PAGE_ID, "page": {"body": nouveau}})
    erreurs = r.get("data", {}).get("pageUpdate", {}).get("userErrors") or r.get("errors")
    if erreurs:
        raise SystemExit(f"Ecriture refusee : {erreurs}")

    # Relecture : on ne declare rien sur la foi de la mutation.
    relu = lire_corps()
    manquantes = [n for _, n in REMPLACEMENTS if n not in relu]
    if manquantes:
        raise SystemExit(f"Ecrit mais non relu : {manquantes}")
    print("\nEcrit et relu sur la page servie par l'API. Les deux phrases sont en place.")


if __name__ == "__main__":
    main()
