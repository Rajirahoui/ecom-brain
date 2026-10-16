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


def _q(env, requete, variables=None, transport=None):
    return graphql(env, requete, variables, transport=transport)["data"]


def _ids(env, transport=None):
    sortie = {}
    for h in HANDLES:
        n = _q(env, "query($q: String!) { products(first: 1, query: $q) { nodes { id handle status } } }", {"q": f"handle:{h}"}, transport)["products"]["nodes"]
        if n and n[0]["handle"] == h:
            sortie[h] = n[0]["id"]
    return sortie


def _boutique_en_ligne(env, transport=None):
    pubs = _q(env, "{ publications(first: 20) { nodes { id name } } }", None, transport)["publications"]["nodes"]
    return next(p["id"] for p in pubs if p["name"] == "Online Store")


def _sans_erreur(rep, quoi):
    if rep.get("userErrors"):
        raise RuntimeError(f"{quoi} : {rep['userErrors']}")
    return rep


def ouvrir(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    pub = _boutique_en_ligne(env, transport)
    for h, pid in _ids(env, transport).items():
        _sans_erreur(_q(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { status } userErrors { message } } }""",
                        {"p": {"id": pid, "status": "ACTIVE", "tags": [], "productType": ""}}, transport)["productUpdate"], h)
        _sans_erreur(_q(env, """mutation($id: ID!, $p: [PublicationInput!]!) { publishablePublish(id: $id, input: $p) { userErrors { message } } }""",
                        {"id": pid, "p": [{"publicationId": pub}]}, transport)["publishablePublish"], h)
        print("ouvert :", h)


def fermer(env, transport=None):
    """Retire les produits de la vitrine et les repasse en DRAFT ; lève si l'un des deux échoue."""
    verifier_boutique(env, BOUTIQUE, transport=transport)
    pub = _boutique_en_ligne(env, transport)
    for h, pid in _ids(env, transport).items():
        _sans_erreur(_q(env, """mutation($id: ID!, $p: [PublicationInput!]!) { publishableUnpublish(id: $id, input: $p) { userErrors { message } } }""",
                        {"id": pid, "p": [{"publicationId": pub}]}, transport)["publishableUnpublish"], h + " retrait vitrine")
        rep = _sans_erreur(_q(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { status } userErrors { message } } }""",
                              {"p": {"id": pid, "status": "DRAFT"}}, transport)["productUpdate"], h + " retour DRAFT")
        if rep["product"]["status"] != "DRAFT":
            raise RuntimeError(f"{h} : statut {rep['product']['status']} après fermeture")
        print("referme :", h)
    produits_dev.poser(env, transport=transport)
    restants = [h for h in HANDLES if _q(env, "query($q: String!) { products(first: 1, query: $q) { nodes { status onlineStoreUrl } } }",
                                         {"q": f"handle:{h}"}, transport)["products"]["nodes"][0]["status"] != "DRAFT"]
    if restants:
        raise RuntimeError(f"encore actifs après fermeture : {restants}")


if __name__ == "__main__":
    env = charger_env("~/.shopify-calinuage.env")
    {"ouvrir": ouvrir, "fermer": fermer}[sys.argv[1]](env)
    print("fenetre", sys.argv[1], ": OK")
