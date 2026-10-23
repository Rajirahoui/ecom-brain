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
        _l("Boutique", "/collections/peluche", [
            _l("Toutes les peluches", "/collections/peluche"),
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
            _l("Livraison", "/pages/livraison"),
            _l("Retours", "/pages/retours"),
            _l("Suivi de commande", "/pages/suivi-de-commande"),
            _l("Questions fréquentes", "/pages/aide"),
            _l("Contact", "/pages/aide#contact"),
            _l("Conseils", "/blogs/conseils"),
        ]),
        _l("Informations", "/pages/mentions-legales", [
            _l("Mentions légales", "/pages/mentions-legales"),
            _l("CGV", "/pages/cgv"),
            _l("CGU", "/pages/cgu"),
            _l("Confidentialité", "/pages/confidentialite"),
            _l("Plan du site", "/pages/plan-du-site"),
        ]),
    ]


def _c(titre, handle):
    return _l(titre, f"/collections/{handle}")


def menus_attendus():
    """Structure complete, derivee de arborescence.py (source unique de l'arbre, 21/10)."""
    import arborescence as ar
    noeuds = ar.arbre()

    def colonnes(racine):
        familles = []
        for n in noeuds:
            if n["racine"] == racine and n["parent"]:
                if not familles or familles[-1][0] != n["famille"]:
                    familles.append((n["famille"], []))
                familles[-1][1].append(_c(n["menu"], n["handle"]))
        return [_l(f, f"/collections/{racine}", liens) for f, liens in familles]

    cadeau = colonnes("cadeau-naissance")
    cadeau.append(_l("Conseils", "/blogs/conseils", [
        _l("Choisir le premier doudou", "/blogs/conseils/choisir-premier-doudou"),
        _l("Laver un doudou", "/blogs/conseils/laver-un-doudou")]))
    return {
        "main-menu": [
            _l("Peluches", "/collections/peluche", colonnes("peluche")),
            _l("Doudous", "/collections/doudou", colonnes("doudou")),
            _l("Bébé", "/collections/bebe", [(t, u, liens + [_c("Coffret naissance", "coffret-naissance")])
                                             for t, u, liens in colonnes("bebe")]),
            _l("Cadeau de naissance", "/collections/cadeau-naissance", cadeau),
            _l("Conseils", "/blogs/conseils"),
        ],
        "footer": _pied(),
    }


SEUIL = 4  # règle 4 de la carte SEO : une collection entre au menu à 4 produits actifs


def _garder(url, comptes, articles_publies, seuil=SEUIL):
    if url.startswith("/collections/"):
        return comptes.get(url.split("/")[2], 0) >= seuil
    if url.startswith("/blogs/conseils/"):
        return url.split("/")[3] in articles_publies
    return True


def elaguer(arbre, comptes, articles_publies, seuil=SEUIL):
    """Retire les liens vers une collection de moins de SEUIL produits actifs ou un article non publié,
    puis les colonnes restées vides ; une entrée de niveau 1 reste tant que sa propre page passe le seuil."""
    sortie = []
    for t, u, enfants in arbre:
        if not enfants:
            if _garder(u, comptes, articles_publies, seuil):
                sortie.append((t, u, []))
            continue
        cols = []
        for tt, uu, petits in enfants:
            if petits:
                gardes = [x for x in petits if _garder(x[1], comptes, articles_publies, seuil)]
                if gardes:
                    cols.append((tt, uu, gardes))
            elif _garder(uu, comptes, articles_publies, seuil):
                cols.append((tt, uu, []))
        if _garder(u, comptes, articles_publies, seuil):
            # sans colonne restante, l'entrée reste un lien simple vers sa propre page
            sortie.append((t, u, cols))
    return sortie


TITRES = {"main-menu": "Menu principal", "menu-v2": "Menu principal (thème v3)", "footer": "Pied de page",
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


def menu_v2(comptes, articles_publies):
    """Menu du thème v3 (Raji, 23/10) : arbre complet sans aucune collection vide ; main-menu reste intact jusqu'à la bascule."""
    return elaguer(menus_attendus()["main-menu"], comptes, articles_publies, seuil=1)


def poser_v2(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    par_handle = {m["handle"]: m["id"] for m in graphql(env, "{ menus(first: 50) { nodes { id handle } } }",
                                                         transport=transport)["data"]["menus"]["nodes"]}
    _poser_menu(env, "menu-v2", menu_v2(*etat_catalogue(env, transport)), par_handle, transport)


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
    # Raji, 21/10 : le menu public montre toute l'arborescence, meme vide (les collections vides sont en noindex).
    _poser_menu(env, "main-menu", cible["main-menu"], par_handle, transport)
    _poser_menu(env, "footer", elaguer(cible["footer"], comptes, publies), par_handle, transport)


if __name__ == "__main__":
    (poser_v2 if sys.argv[1:] == ["--v2"] else poser)(charger_env("~/.shopify-calinuage.env"))
