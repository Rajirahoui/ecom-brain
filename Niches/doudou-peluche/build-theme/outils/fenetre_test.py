"""Fenetre de test des fiches : deux produits de travail visibles quelques minutes, sans tag ni type
(donc hors de toute collection automatique), puis retour en DRAFT avec leurs tags et leur type.

Accord de Raji du 16/10 : fenetre de 15 minutes, boutique sans mot de passe.
Usage : python3 outils/fenetre_test.py ouvrir | fermer
"""
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI / "donnees"))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import produits_dev  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
HANDLES = ["plume-doudou-lapin-plat", "doudou-lapin-brode-prenom"]


def _ids(env):
    sortie = {}
    for h in HANDLES:
        n = graphql(env, "query($q: String!) { products(first: 1, query: $q) { nodes { id handle } } }", {"q": f"handle:{h}"})["data"]["products"]["nodes"]
        if n and n[0]["handle"] == h:
            sortie[h] = n[0]["id"]
    return sortie


def _boutique_en_ligne(env):
    pubs = graphql(env, "{ publications(first: 20) { nodes { id name } } }")["data"]["publications"]["nodes"]
    return next(p["id"] for p in pubs if p["name"] == "Online Store")


def ouvrir(env):
    verifier_boutique(env, BOUTIQUE)
    pub = _boutique_en_ligne(env)
    for h, pid in _ids(env).items():
        r = graphql(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { status } userErrors { message } } }""",
                    {"p": {"id": pid, "status": "ACTIVE", "tags": [], "productType": ""}})["data"]["productUpdate"]
        assert not r["userErrors"], r
        r = graphql(env, """mutation($id: ID!, $p: [PublicationInput!]!) { publishablePublish(id: $id, input: $p) { userErrors { message } } }""",
                    {"id": pid, "p": [{"publicationId": pub}]})["data"]["publishablePublish"]
        assert not r["userErrors"], r
        print("ouvert :", h)


def fermer(env):
    verifier_boutique(env, BOUTIQUE)
    pub = _boutique_en_ligne(env)
    for h, pid in _ids(env).items():
        graphql(env, """mutation($id: ID!, $p: [PublicationInput!]!) { publishableUnpublish(id: $id, input: $p) { userErrors { message } } }""",
                {"id": pid, "p": [{"publicationId": pub}]})
        graphql(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { status } userErrors { message } } }""",
                {"p": {"id": pid, "status": "DRAFT"}})
        print("referme :", h)
    produits_dev.poser(env)


if __name__ == "__main__":
    env = charger_env("~/.shopify-calinuage.env")
    {"ouvrir": ouvrir, "fermer": fermer}[sys.argv[1]](env)
