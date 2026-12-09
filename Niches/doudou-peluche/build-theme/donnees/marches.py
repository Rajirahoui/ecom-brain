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
BROUILLON = set()  # AU ouverte le 09/12 par Raji, à 8 à 15 jours ouvrés (note « Australie, port et délai »)
# Acheminement en jours ouvrés, affiché au paiement ; la préparation (1 à 2 jours) s'y ajoute, comme sur la page livraison.
ACHEMINEMENT = {"au": (7, 13)}


def acheminement(handle):
    return ACHEMINEMENT.get(handle, (5, 8))


def transit_en_secondes(jours):
    return tuple(j * 86400 for j in jours)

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
             "currencySettings": {"baseCurrency": m["devise"], "localCurrencies": False, "roundingEnabled": m["devise"] != "EUR"},
             "delivery": {"shipping": {"isEnabled": True, "optionDefinitions": _definitions(france, m["devise"])}}}
            for m in MARCHES if m["handle"] not in existants]


def presences():
    """Un sous-dossier par marché : /<langue>-<suffixe> ; la 1re langue du marché par défaut, les autres en bascule."""
    return [{"handle": m["handle"], "suffixe": m["suffixe"], "langue_defaut": m["langues"][0], "autres": m["langues"][1:]}
            for m in MARCHES]


def langues_a_publier():
    """Langues des marchés ouverts : l'anglais attend que l'Australie sorte du brouillon."""
    return sorted({l for p in presences() if p["handle"] not in BROUILLON for l in [p["langue_defaut"], *p["autres"]]} - {"fr"})


Q_WEB = """{ markets(first: 20) { nodes { id handle status currencySettings { baseCurrency { currencyCode } roundingEnabled } webPresences(first: 5) { nodes { id subfolderSuffix } }
  delivery { shipping { optionDefinitions(first: 5) { nodes { ... on DeliveryFlatRateOptionDefinition { id name
  rateGroups(first: 5) { nodes { id rate { transitTimeMinSeconds transitTimeMaxSeconds } } } } } } } } } }
  shopLocales { locale published } }"""


def _ok(r, nom):
    p = next(iter((r.get("data") or {}).values()), None) or {}
    if r.get("errors") or p.get("userErrors"):
        sys.exit(f"Échec {nom} : {r.get('errors') or p.get('userErrors')}")
    return p


def main_web(ecrire):
    """Publie les langues, crée les sous-dossiers et les rattache aux marchés ouverts. Relançable."""
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, BOUTIQUE)
    etat = graphql(env, Q_WEB)["data"]
    publiees = {l["locale"] for l in etat["shopLocales"] if l["published"]}
    marches = {m["handle"]: m for m in etat["markets"]["nodes"]}
    for h, m in marches.items():
        mini, maxi = transit_en_secondes(acheminement(h))
        maj = [{"flatRate": {"id": d["id"], "rateGroupsToUpdate": [
                    {"id": g["id"], "rate": {"transitTimeMinSeconds": mini, "transitTimeMaxSeconds": maxi}}
                    for g in d["rateGroups"]["nodes"]
                    if (g["rate"]["transitTimeMinSeconds"], g["rate"]["transitTimeMaxSeconds"]) != (mini, maxi)]}}
               for d in ((m.get("delivery") or {}).get("shipping") or {}).get("optionDefinitions", {}).get("nodes", [])
               if d.get("name") == "Standard"]
        maj = [x for x in maj if x["flatRate"]["rateGroupsToUpdate"]]
        activer = m["status"] == "DRAFT" and h not in BROUILLON and any(x["handle"] == h for x in MARCHES)
        cs = m.get("currencySettings") or {}
        arrondir = bool(cs) and cs["baseCurrency"]["currencyCode"] != "EUR" and not cs["roundingEnabled"]  # AUD en ,95
        if not maj and not activer and not arrondir:
            continue
        print(("" if ecrire else "simulation : ") + h, "acheminement", acheminement(h) if maj else "inchangé",
              "ACTIVE" if activer else "", "arrondi" if arrondir else "")
        if ecrire:
            i = {"delivery": {"shipping": {"optionDefinitionsToUpdate": maj}}} if maj else {}
            if activer:
                i["status"] = "ACTIVE"
            if arrondir:
                i["currencySettings"] = {"roundingEnabled": True}
            _ok(graphql(env, """mutation($id: ID!, $i: MarketUpdateInput!) { marketUpdate(id: $id, input: $i) {
              market { id status } userErrors { field message } } }""", {"id": m["id"], "i": i}), f"marché {h}")
    for l in langues_a_publier():
        if l in publiees:
            continue
        print(("publie" if ecrire else "simulation : publier"), l)
        if ecrire:
            _ok(graphql(env, """mutation($l: String!) { shopLocaleUpdate(locale: $l, shopLocale: {published: true}) {
              shopLocale { locale published } userErrors { field message } } }""", {"l": l}), f"publication {l}")
    for p in presences():
        if p["handle"] in BROUILLON:
            print("brouillon, sous-dossier différé :", p["handle"])
            continue
        m = marches[p["handle"]]
        if any(w["subfolderSuffix"] == p["suffixe"] for w in m["webPresences"]["nodes"]):
            continue
        print(("crée" if ecrire else "simulation : créer"), f"/{p['langue_defaut']}-{p['suffixe']}", p["autres"])
        if not ecrire:
            continue
        w = _ok(graphql(env, """mutation($i: WebPresenceCreateInput!) { webPresenceCreate(input: $i) {
          webPresence { id } userErrors { field message } } }""", {"i": {"defaultLocale": p["langue_defaut"],
          "alternateLocales": p["autres"], "subfolderSuffix": p["suffixe"]}}), f"présence {p['handle']}")
        _ok(graphql(env, """mutation($id: ID!, $i: MarketUpdateInput!) { marketUpdate(id: $id, input: $i) {
          market { id } userErrors { field message } } }""", {"id": m["id"], "i": {"webPresencesToAdd": [w["webPresence"]["id"]]}}),
            f"rattachement {p['handle']}")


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
    (main_web if "--web" in sys.argv else main)("--ecrire" in sys.argv)
