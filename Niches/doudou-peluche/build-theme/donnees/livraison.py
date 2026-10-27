"""Livraison Calinuage : France métropolitaine seule, une méthode Standard offerte sans seuil (Raji, 22/10).

Supprime les zones hors France et toute méthode France payante ou à paliers (« offerte dès 65 € »),
puis crée une méthode Standard à 0 €. Sauvegarde le profil avant écriture. Relancer ne change rien.
Usage : python3 donnees/livraison.py

PÉRIMÉ depuis le 23/10 : l'expédition de la boutique est passée sous Marchés, ce profil n'est plus lu.
La livraison se règle par marketUpdate (delivery.shipping.optionDefinitionsToUpdate).
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
SAUVEGARDE = Path(__file__).resolve().parents[1] / "backup-legal-2026-10-22" / "livraison.json"

Q = """{ deliveryProfiles(first: 5) { nodes { id default profileLocationGroups { locationGroup { id }
  locationGroupZones(first: 20) { nodes { zone { id name countries { code { countryCode } } } methodDefinitions(first: 20) { nodes { id name active
    rateProvider { ... on DeliveryRateDefinition { price { amount } } } methodConditions { id field } } } } } } } } }"""


def _base(gid):
    return gid.split("?")[0]


def changements(profil):
    """Input deliveryProfileUpdate qui ne laisse que France + une méthode Standard à 0 € sans palier, ou None.

    Une méthode à paliers (7,99 € sous 65 €, 0 € au-dessus) remonte en deux lignes au même id de base :
    elle compte comme payante et se remplace par une méthode à prix fixe nul.
    """
    zones, methodes, groupes, france = [], set(), [], 0
    for g in profil["profileLocationGroups"]:
        a_creer = []
        for z in g["locationGroupZones"]["nodes"]:
            # par code pays, pas par nom : une zone renommée dans l'admin reste la zone France
            if [c["code"]["countryCode"] for c in z["zone"]["countries"]] != ["FR"]:
                zones.append(z["zone"]["id"])
                continue
            france += 1
            par_base = {}
            for m in z["methodDefinitions"]["nodes"]:
                par_base.setdefault(_base(m["id"]), []).append(m)
            gardee = next((b for b, ms in par_base.items() if len(ms) == 1 and ms[0]["active"] and not ms[0]["methodConditions"]
                           and float(((ms[0]["rateProvider"] or {}).get("price") or {}).get("amount", -1)) == 0), None)
            methodes |= {b for b in par_base if b != gardee}
            if gardee is None:
                a_creer.append({"id": z["zone"]["id"], "methodDefinitionsToCreate": [
                    {"name": "Standard", "active": True, "rateDefinition": {"price": {"amount": 0, "currencyCode": "EUR"}}}]})
        if a_creer:
            groupes.append({"id": g["locationGroup"]["id"], "zonesToUpdate": a_creer})
    if france == 0:
        raise RuntimeError("Aucune zone limitée à FR dans le profil : on n'écrit rien, la boutique resterait sans livraison.")
    if not (zones or methodes or groupes):
        return None
    return {"zonesToDelete": zones, "methodDefinitionsToDelete": sorted(methodes), "locationGroupsToUpdate": groupes}


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    profil = next(p for p in graphql(env, Q, transport=transport)["data"]["deliveryProfiles"]["nodes"] if p["default"])
    entree = changements(profil)
    if entree is None:
        print("livraison déjà conforme")
        return
    SAUVEGARDE.parent.mkdir(exist_ok=True)
    SAUVEGARDE.with_name(f"livraison-{time.strftime('%Y%m%d-%H%M%S')}.json").write_text(
        json.dumps(profil, ensure_ascii=False, indent=1))
    rep = graphql(env, """mutation($id: ID!, $p: DeliveryProfileInput!) { deliveryProfileUpdate(id: $id, profile: $p) {
      profile { id } userErrors { field message } } }""",
                  {"id": profil["id"], "p": entree}, transport=transport)
    err = (rep.get("data") or {}).get("deliveryProfileUpdate", {}).get("userErrors") or rep.get("errors")
    if err:
        raise RuntimeError(err)
    print("livraison posée :", json.dumps(entree, ensure_ascii=False))


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
