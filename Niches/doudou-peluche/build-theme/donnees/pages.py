"""Pages, blog Conseils et articles de Calinuage, poses par l'Admin API.

Les textes des pages vivent dans les sections du theme (cl-page-securite, cl-page-aide) :
le corps de page reste vide, la page sert d'URL et de gabarit. Seul le premier guide est
publie ; les autres restent en brouillon jusqu'a redaction.
Usage : python3 donnees/pages.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"


def pages_attendues():
    return [
        {"handle": "securite-doudou", "title": "Sécurité de nos doudous", "templateSuffix": "securite", "body": ""},
        {"handle": "aide", "title": "Aide et contact", "templateSuffix": "aide", "body": ""},
    ]


GUIDE_CHOISIR = (
    "<h2>1. Un doudou fait pour tous les âges</h2>"
    "<p>Une peluche se fait pour tous les âges : elle ne doit porter ni « ne convient pas aux moins de 3 ans », "
    "ni « dès 10 mois ». Si vous voyez l'une de ces mentions sur un doudou, passez votre chemin. "
    "Cherchez plutôt le marquage CE.</p>"
    "<h2>2. Une taille qui tient dans sa main</h2>"
    "<p>Un premier doudou se serre, se traîne et se mâchouille. Un modèle léger, que bébé attrape seul, "
    "sera plus vite adopté qu'une grande peluche.</p>"
    "<h2>3. Une matière douce, et un entretien simple</h2>"
    "<p>Il passera par la bouche, par terre et par la lessive. Lisez la consigne de lavage du fabricant avant "
    "d'acheter : c'est elle qui dira s'il supporte la machine.</p>"
    "<h2>4. Prévoyez son jumeau</h2>"
    "<p>Le jour où il se perd, ou le jour de la lessive, son jumeau prend le relais. Un même doudou, à l'identique, "
    "un pour la maison et un pour la crèche.</p>"
)


def articles_attendus():
    def a(handle, titre, tag, body="", publie=False):
        return {"handle": handle, "title": titre, "tags": [tag], "body": body or "<p>Article en cours de rédaction.</p>", "publie": publie}
    return [
        a("choisir-premier-doudou", "Comment choisir le premier doudou de bébé", "Bien choisir", GUIDE_CHOISIR, True),
        a("doudou-endormissement", "Le doudou et l’endormissement, ce qui aide vraiment", "Sommeil"),
        a("laver-un-doudou", "Laver un doudou sans l’abîmer", "Entretien"),
        a("cadeau-naissance-filleule", "Cadeau de naissance pour une filleule : nos idées tout douces", "Cadeau"),
        a("cadeau-naissance-original", "Un cadeau de naissance original, qui sert vraiment", "Cadeau"),
        a("doudou-plat-ou-peluche", "Doudou plat ou peluche : lequel pour bébé ?", "Bien choisir"),
    ]


def _ok(rep, quoi):
    if rep["userErrors"]:
        raise RuntimeError(f"{quoi} : {rep['userErrors']}")
    return rep


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    q = lambda req, var=None: graphql(env, req, var, transport=transport)["data"]  # noqa: E731

    for p in pages_attendues():
        trouve = q("query($q: String!) { pages(first: 1, query: $q) { nodes { id handle } } }", {"q": f"handle:{p['handle']}"})["pages"]["nodes"]
        entree = {"title": p["title"], "handle": p["handle"], "body": p["body"], "templateSuffix": p["templateSuffix"], "isPublished": True}
        if trouve and trouve[0]["handle"] == p["handle"]:
            _ok(q("mutation($id: ID!, $p: PageUpdateInput!) { pageUpdate(id: $id, page: $p) { page { id } userErrors { field message } } }",
                  {"id": trouve[0]["id"], "p": entree})["pageUpdate"], p["handle"])
            print("page mise a jour :", p["handle"])
        else:
            _ok(q("mutation($p: PageCreateInput!) { pageCreate(page: $p) { page { id } userErrors { field message } } }",
                  {"p": entree})["pageCreate"], p["handle"])
            print("page creee :", p["handle"])

    blogs = q("{ blogs(first: 20) { nodes { id handle } } }")["blogs"]["nodes"]
    blog = next((b for b in blogs if b["handle"] == "conseils"), None)
    if not blog:
        blog = _ok(q("mutation($b: BlogCreateInput!) { blogCreate(blog: $b) { blog { id handle } userErrors { field message } } }",
                     {"b": {"title": "Conseils", "handle": "conseils"}})["blogCreate"], "blog")["blog"]
        print("blog cree : conseils")
    existants = q("query($id: ID!) { blog(id: $id) { articles(first: 100) { nodes { id handle } } } }", {"id": blog["id"]})["blog"]["articles"]["nodes"]
    par_handle = {x["handle"]: x["id"] for x in existants}
    for a in articles_attendus():
        entree = {"title": a["title"], "handle": a["handle"], "body": a["body"], "tags": a["tags"], "isPublished": a["publie"]}
        if a["handle"] in par_handle:
            _ok(q("mutation($id: ID!, $a: ArticleUpdateInput!) { articleUpdate(id: $id, article: $a) { article { id } userErrors { field message } } }",
                  {"id": par_handle[a["handle"]], "a": entree})["articleUpdate"], a["handle"])
            print("article mis a jour :", a["handle"], "(publie)" if a["publie"] else "(brouillon)")
        else:
            entree.update(blogId=blog["id"], author={"name": "L'équipe Calinuage"})
            _ok(q("mutation($a: ArticleCreateInput!) { articleCreate(article: $a) { article { id } userErrors { field message } } }",
                  {"a": entree})["articleCreate"], a["handle"])
            print("article cree :", a["handle"], "(publie)" if a["publie"] else "(brouillon)")


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
