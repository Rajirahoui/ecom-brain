"""Menus Shopify de Calinuage (main-menu et footer), poses par l'Admin API.

Source : SEO menu et collections.md, section Menu. Une URL par groupe de requetes.
Usage : python3 donnees/navigation.py   (pose reelle, apres verifier_boutique)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"


def _l(titre, url, enfants=()):
    return (titre, url, list(enfants))


def menus_attendus():
    return {
        "main-menu": [
            _l("Doudous", "/collections/doudou", [
                _l("Doudou bébé", "/collections/doudou"),
                _l("Doudou personnalisé", "/collections/doudou-personnalise"),
                _l("Doudou lapin", "/collections/doudou-lapin"),
                _l("Ours en peluche", "/collections/ours-en-peluche"),
                _l("Doudou plat", "/collections/doudou-plat"),
            ]),
            _l("Doudou lapin", "/collections/doudou-lapin"),
            _l("Ours en peluche", "/collections/ours-en-peluche"),
            _l("Cadeau de naissance", "/collections/cadeau-naissance", [
                _l("Idées de cadeau de naissance", "/collections/cadeau-naissance"),
                _l("Cadeau de naissance garçon", "/collections/cadeau-naissance-garcon"),
                _l("Coffret naissance", "/collections/coffret-naissance"),
            ]),
            _l("Doudou personnalisé", "/collections/doudou-personnalise"),
            _l("Conseils", "/blogs/conseils", [
                _l("Choisir le premier doudou", "/blogs/conseils/choisir-premier-doudou"),
                _l("Laver un doudou", "/blogs/conseils/laver-un-doudou"),
                _l("Sécurité de nos doudous", "/pages/securite-doudou"),
            ]),
        ],
        "footer": [
            _l("Boutique", "/collections/doudou", [
                _l("Doudou bébé", "/collections/doudou"),
                _l("Doudou personnalisé", "/collections/doudou-personnalise"),
                _l("Doudou lapin", "/collections/doudou-lapin"),
                _l("Ours en peluche", "/collections/ours-en-peluche"),
                _l("Doudou plat", "/collections/doudou-plat"),
                _l("Cadeau de naissance", "/collections/cadeau-naissance"),
                _l("Cadeau de naissance garçon", "/collections/cadeau-naissance-garcon"),
                _l("Coffret naissance", "/collections/coffret-naissance"),
            ]),
            _l("Aide", "/pages/aide", [
                _l("Livraison", "/pages/aide#livraison"),
                _l("Retours", "/pages/aide#retours"),
                _l("Sécurité de nos doudous", "/pages/securite-doudou"),
                _l("Conseils", "/blogs/conseils"),
                _l("Contact", "/pages/aide#contact"),
            ]),
            _l("Informations", "/policies/legal-notice", [
                _l("Mentions légales", "/policies/legal-notice"),
                _l("CGV", "/policies/terms-of-service"),
                _l("Confidentialité", "/policies/privacy-policy"),
                _l("Droit de rétractation", "/policies/refund-policy"),
            ]),
        ],
    }


TITRES = {"main-menu": "Menu principal", "footer": "Pied de page"}


def _items(liens):
    return [{"title": t, "type": "HTTP", "url": u, "items": _items(e)} for t, u, e in liens]


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    existants = graphql(env, "{ menus(first: 50) { nodes { id handle } } }", transport=transport)
    par_handle = {m["handle"]: m["id"] for m in existants["data"]["menus"]["nodes"]}
    for handle, liens in menus_attendus().items():
        items = _items(liens)
        if handle in par_handle:
            rep = graphql(env, """mutation($id: ID!, $title: String!, $handle: String, $items: [MenuItemUpdateInput!]!) {
              menuUpdate(id: $id, title: $title, handle: $handle, items: $items) { menu { handle } userErrors { field message } } }""",
                          {"id": par_handle[handle], "title": TITRES[handle], "handle": handle, "items": items},
                          transport=transport)["data"]["menuUpdate"]
        else:
            rep = graphql(env, """mutation($title: String!, $handle: String!, $items: [MenuItemCreateInput!]!) {
              menuCreate(title: $title, handle: $handle, items: $items) { menu { handle } userErrors { field message } } }""",
                          {"title": TITRES[handle], "handle": handle, "items": items},
                          transport=transport)["data"]["menuCreate"]
        if rep["userErrors"]:
            raise RuntimeError(f"{handle} : {rep['userErrors']}")
        print("menu pose :", rep["menu"]["handle"], len(liens), "liens de niveau 1")


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
