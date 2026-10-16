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


def _pied():
    return [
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
    ]


def _c(titre, handle):
    return _l(titre, f"/collections/{handle}")


def menus_attendus():
    """Structure cible complète. Le menu en ligne (main-menu) en est la version élaguée : voir elaguer()."""
    return {
        "main-menu": [
            _l("Doudous", "/collections/doudou", [
                _l("Doudous", "/collections/doudou", [
                    _c("Doudou bébé", "doudou"), _c("Doudou plat", "doudou-plat"),
                    _c("Doudou personnalisé", "doudou-personnalise")]),
                _l("Par animal", "/collections/doudou", [
                    _c("Doudou lapin", "doudou-lapin"), _c("Doudou ours", "doudou-ours"),
                    _c("Doudou renard", "doudou-renard"), _c("Doudou vache", "doudou-vache"),
                    _c("Doudou girafe", "doudou-girafe"), _c("Doudou éléphant", "doudou-elephant"),
                    _c("Doudou souris", "doudou-souris"), _c("Doudou mouton", "doudou-mouton"),
                    _c("Doudou lion", "doudou-lion"), _c("Doudou dinosaure", "doudou-dinosaure"),
                    _c("Doudou hippopotame", "doudou-hippopotame"), _c("Doudou panda", "doudou-panda"),
                    _c("Doudou tortue", "doudou-tortue")]),
            ]),
            _l("Peluches", "/collections/peluche", [
                _l("Forêt", "/collections/peluche", [
                    _c("Ours en peluche", "ours-en-peluche"), _c("Peluche lapin", "peluche-lapin"),
                    _c("Peluche renard", "peluche-renard"), _c("Peluche hérisson", "peluche-herisson")]),
                _l("Ferme", "/collections/peluche", [
                    _c("Peluche cheval", "peluche-cheval"), _c("Peluche mouton", "peluche-mouton"),
                    _c("Peluche cochon", "peluche-cochon"), _c("Peluche poule", "peluche-poule")]),
                _l("Savane et banquise", "/collections/peluche", [
                    _c("Peluche koala", "peluche-koala"), _c("Peluche singe", "peluche-singe"),
                    _c("Peluche panda", "peluche-panda"), _c("Peluche girafe", "peluche-girafe"),
                    _c("Peluche hippopotame", "peluche-hippopotame")]),
                _l("Fantastiques", "/collections/peluche", [
                    _c("Peluche dinosaure", "peluche-dinosaure"), _c("Peluche licorne", "peluche-licorne")]),
                _l("Domestiques", "/collections/peluche", [_c("Peluche chien", "peluche-chien")]),
                _l("Pour dormir", "/collections/peluche", [
                    _c("Peluche musicale bébé", "peluche-musicale-bebe"), _c("Peluche veilleuse", "peluche-veilleuse")]),
            ]),
            _c("Doudou personnalisé", "doudou-personnalise"),
            _l("Cadeau de naissance", "/collections/cadeau-naissance", [
                _l("Cadeau de naissance", "/collections/cadeau-naissance", [
                    _c("Idées de cadeau de naissance", "cadeau-naissance"),
                    _c("Cadeau de naissance garçon", "cadeau-naissance-garcon"),
                    _c("Coffret naissance", "coffret-naissance")]),
                _l("Conseils", "/blogs/conseils", [
                    _l("Choisir le premier doudou", "/blogs/conseils/choisir-premier-doudou"),
                    _l("Laver un doudou", "/blogs/conseils/laver-un-doudou"),
                    _l("Sécurité de nos doudous", "/pages/securite-doudou")]),
            ]),
            _l("Conseils", "/blogs/conseils"),
        ],
        "footer": _pied(),
    }


SEUIL = 4  # règle 4 de la carte SEO : une collection entre au menu à 4 produits actifs


def _garder(url, comptes, articles_publies):
    if url.startswith("/collections/"):
        return comptes.get(url.split("/")[2], 0) >= SEUIL
    if url.startswith("/blogs/conseils/"):
        return url.split("/")[3] in articles_publies
    return True


def elaguer(arbre, comptes, articles_publies):
    """Retire les liens vers une collection de moins de SEUIL produits actifs ou un article non publié,
    puis les colonnes et les entrées de niveau 1 restées vides."""
    sortie = []
    for t, u, enfants in arbre:
        if not enfants:
            if _garder(u, comptes, articles_publies):
                sortie.append((t, u, []))
            continue
        cols = []
        for tt, uu, petits in enfants:
            if petits:
                gardes = [x for x in petits if _garder(x[1], comptes, articles_publies)]
                if gardes:
                    cols.append((tt, uu, gardes))
            elif _garder(uu, comptes, articles_publies):
                cols.append((tt, uu, []))
        if cols and _garder(u, comptes, articles_publies):
            sortie.append((t, u, cols))
    return sortie


TITRES = {"main-menu": "Menu principal", "footer": "Pied de page",
          "menu-apercu": "Menu complet (aperçu du thème)", "pied-apercu": "Pied de page complet (aperçu du thème)"}


def _items(liens):
    return [{"title": t, "type": "HTTP", "url": u, "items": _items(e)} for t, u, e in liens]


def etat_catalogue(env, transport=None):
    """Produits actifs par collection et handles des articles publiés du blog Conseils."""
    cols = graphql(env, "{ collections(first: 100) { nodes { handle products(first: 250) { nodes { status } } } } }",
                   transport=transport)["data"]["collections"]["nodes"]
    comptes = {c["handle"]: sum(p["status"] == "ACTIVE" for p in c["products"]["nodes"]) for c in cols}
    blogs = graphql(env, "{ blogs(first: 10) { nodes { handle articles(first: 100) { nodes { handle isPublished } } } } }",
                    transport=transport)["data"]["blogs"]["nodes"]
    publies = {a["handle"] for b in blogs if b["handle"] == "conseils" for a in b["articles"]["nodes"] if a["isPublished"]}
    return comptes, publies


def _poser_menu(env, handle, liens, par_handle, transport):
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
    print("menu pose :", handle, len(liens), "entrées de niveau 1")


def poser(env, transport=None):
    """main-menu et footer = version élaguée (ce que voit le public) ;
    menu-apercu et pied-apercu = structure complète, lue par le thème Calinuage tant qu'il est en aperçu."""
    verifier_boutique(env, BOUTIQUE, transport=transport)
    existants = graphql(env, "{ menus(first: 50) { nodes { id handle } } }", transport=transport)
    par_handle = {m["handle"]: m["id"] for m in existants["data"]["menus"]["nodes"]}
    comptes, publies = etat_catalogue(env, transport)
    cible = menus_attendus()
    _poser_menu(env, "menu-apercu", cible["main-menu"], par_handle, transport)
    _poser_menu(env, "pied-apercu", cible["footer"], par_handle, transport)
    _poser_menu(env, "main-menu", elaguer(cible["main-menu"], comptes, publies), par_handle, transport)
    _poser_menu(env, "footer", elaguer(cible["footer"], comptes, publies), par_handle, transport)


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
