"""Marchés Calinuage hors France : BE, LU, DE, NL, AU (design du 08/12/2026, validé par Raji).

Chaque marché reçoit la livraison du marché France à l'identique (Standard offerte, Express inactive,
mêmes délais, mêmes origines dont l'emplacement DSERS) dans sa propre devise. AU naît en brouillon :
il s'ouvre après le contrôle port et délai (tâche 2). Les marchés naissent sans sous-dossier, ils servent
le site français à la racine jusqu'à la mise en ligne des langues. La France n'est jamais modifiée.
Relancer ne recrée rien.
Usage : python3 donnees/marches.py          (simulation)
        python3 donnees/marches.py --ecrire
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
FRANCE_ID = "gid://shopify/Market/116593230155"
SAUVEGARDE = Path(__file__).resolve().parents[1] / "backup-marches-2026-12-08" / "france.json"

MARCHES = [
    {"handle": "be", "nom": "Belgique", "pays": "BE", "devise": "EUR", "langues": ["fr", "nl"], "suffixe": "be"},
    {"handle": "lu", "nom": "Luxembourg", "pays": "LU", "devise": "EUR", "langues": ["fr", "de"], "suffixe": "lu"},
    {"handle": "de", "nom": "Allemagne", "pays": "DE", "devise": "EUR", "langues": ["de"], "suffixe": "de"},
    {"handle": "nl", "nom": "Pays-Bas", "pays": "NL", "devise": "EUR", "langues": ["nl"], "suffixe": "nl"},
    {"handle": "au", "nom": "Australie", "pays": "AU", "devise": "AUD", "langues": ["en"], "suffixe": "au"},
]
BROUILLON = {"au"}

Q_FRANCE = """{ market(id: "%s") { id name handle status delivery { shipping { isEnabled
  optionDefinitions(first: 10) { nodes { __typename ... on DeliveryFlatRateOptionDefinition { id name description
  isActive currency rateGroups(first: 10) { nodes { id rate { price { amount currencyCode }
  transitTimeMinSeconds transitTimeMaxSeconds } conditions { originLocations(first: 10) { nodes { id name } } } } } } } } } } } }""" % FRANCE_ID
Q_HANDLES = "{ markets(first: 50) { nodes { handle } } }"
M_CREER = """mutation($input: MarketCreateInput!) { marketCreate(input: $input) {
  market { id handle status } userErrors { field message code } } }"""


def options_livraison(france):
    """Vue normalisée des options du marché France : nom, prix, actif, délais, origines."""
    out = []
    for d in france["delivery"]["shipping"]["optionDefinitions"]["nodes"]:
        if d["__typename"] != "DeliveryFlatRateOptionDefinition":
            raise ValueError(f"Option non forfaitaire inattendue : {d['__typename']}")
        for g in d["rateGroups"]["nodes"]:
            out.append({"nom": d["name"], "actif": d["isActive"], "prix": g["rate"]["price"]["amount"],
                        "transit_min": g["rate"]["transitTimeMinSeconds"],
                        "transit_max": g["rate"]["transitTimeMaxSeconds"],
                        "origines": [o["id"] for o in g["conditions"]["originLocations"]["nodes"]]})
    return {"options": out}


def _definitions(france, devise):
    return [{"flatRate": {
        "name": o["nom"], "isActive": o["actif"], "currency": devise,
        "rateGroups": [{"rate": {"price": {"amount": o["prix"], "currencyCode": devise},
                                 "transitTimeMinSeconds": o["transit_min"], "transitTimeMaxSeconds": o["transit_max"]},
                        "conditions": {"originLocationsToAdd": o["origines"]}}]}}
        for o in options_livraison(france)["options"]]


def entrees_creation(france, existants):
    """Inputs marketCreate des marchés dont le handle n'existe pas encore."""
    return [{"name": m["nom"], "handle": m["handle"],
             "status": "DRAFT" if m["handle"] in BROUILLON else "ACTIVE",
             "conditions": {"regionsCondition": {"regions": [{"countryCode": m["pays"]}]}},
             "currencySettings": {"baseCurrency": m["devise"], "localCurrencies": False},
             "delivery": {"shipping": {"isEnabled": True, "optionDefinitions": _definitions(france, m["devise"])}}}
            for m in MARCHES if m["handle"] not in existants]


def main(ecrire):
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, BOUTIQUE)
    france = graphql(env, Q_FRANCE)["data"]["market"]
    SAUVEGARDE.parent.mkdir(exist_ok=True)
    SAUVEGARDE.write_text(json.dumps(france, ensure_ascii=False, indent=1))
    existants = {n["handle"] for n in graphql(env, Q_HANDLES)["data"]["markets"]["nodes"]}
    a_creer = entrees_creation(france, existants)
    if not a_creer:
        print("Rien à faire : les 5 marchés existent.")
        return
    for e in a_creer:
        if not ecrire:
            print("simulation :", e["handle"], e["status"], e["currencySettings"]["baseCurrency"])
            continue
        r = graphql(env, M_CREER, {"input": e})
        p = (r.get("data") or {}).get("marketCreate") or {}
        if r.get("errors") or p.get("userErrors"):
            sys.exit(f"Échec {e['handle']} : {r.get('errors') or p.get('userErrors')}")
        print("créé :", p["market"])


if __name__ == "__main__":
    main("--ecrire" in sys.argv)
