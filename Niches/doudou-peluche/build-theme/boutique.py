"""Acces Admin API Calinuage, avec refus de toute autre boutique.

Le script _Scripts/shopify_token.sh vise par defaut ~/.shopify-ecombrain.env,
c'est-a-dire la boutique Chateliers. Tout script d'ecriture Calinuage charge
son propre fichier (~/.shopify-calinuage.env) et appelle verifier_boutique()
avant la premiere mutation.
"""
import json
import urllib.request
from pathlib import Path

ENV_INTERDIT = Path.home() / ".shopify-ecombrain.env"   # boutique Chateliers


class MauvaiseBoutique(RuntimeError):
    pass


def charger_env(chemin):
    p = Path(chemin).expanduser()
    if p.resolve() == ENV_INTERDIT.resolve():
        raise MauvaiseBoutique("Ce fichier pointe la boutique Chateliers, pas Calinuage.")
    env = {}
    for ligne in p.read_text().splitlines():
        if "=" in ligne and not ligne.lstrip().startswith("#"):
            k, v = ligne.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def _http(env, requete, variables):
    url = f"https://{env['SHOPIFY_SHOP']}/admin/api/{env['SHOPIFY_API_VERSION']}/graphql.json"
    corps = json.dumps({"query": requete, "variables": variables or {}}).encode()
    req = urllib.request.Request(url, data=corps, headers={
        "Content-Type": "application/json",
        "X-Shopify-Access-Token": env["SHOPIFY_ACCESS_TOKEN"]})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def graphql(env, requete, variables=None, transport=None):
    return (transport or _http)(env, requete, variables)


def verifier_boutique(env, domaine_attendu, transport=None):
    rep = graphql(env, "{ shop { name myshopifyDomain } }", transport=transport)
    domaine = ((rep.get("data") or {}).get("shop") or {}).get("myshopifyDomain")
    if domaine != domaine_attendu:
        raise MauvaiseBoutique(f"Boutique servie {domaine}, attendue {domaine_attendu}.")
