"""Envoie les articles de blog Calinuage sur la boutique, après le gate.

Pour chaque entrée du manifeste : image à la une téléversée (staged upload), puis articleUpdate avec
le corps, le résumé, les tags, l'auteur et les métachamps (cal.faq pour le FAQPage, global.title_tag
et global.description_tag pour les balises). La FAQ est reconstruite depuis les H3 de la section PAA
du corps, jamais saisie à la main : le balisage ne peut donc pas se décaler du texte.

Une fiche qui porte `publier_le` (date ISO future) est PROGRAMMÉE, pas publiée : un article par jour.

Usage : python3 outils/envoyer_articles.py --brouillon        # écrit sans publier, programme ceux qui ont une date
        python3 outils/envoyer_articles.py --publier          # écrit et publie
        python3 outils/envoyer_articles.py --publier --un laver-un-doudou
        python3 outils/envoyer_articles.py --publier --langue de   # article natif, blog ratgeber
Le gate doit passer avant : ce script le relance et refuse de partir s'il échoue.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
from gate_articles import H2_PAA, LANGUES, chemins, sections_h2, texte  # noqa: E402

ENV = "~/.shopify-calinuage.env"
DOMAINE = "016bth-kb.myshopify.com"


def faq_du_corps(html, h2_paa=H2_PAA):
    """[{q, a}] : les H3 de la section PAA et le paragraphe qui suit chacun."""
    for titre, corps in sections_h2(html):
        if h2_paa in titre:
            paires = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", corps, flags=re.S)
            return [{"q": texte(q), "a": texte(a)} for q, a in paires]
    return []


def televerser(env, chemin):
    """Staged upload d'une image, rend l'URL à passer à articleUpdate."""
    requete = """mutation($input:[StagedUploadInput!]!){
      stagedUploadsCreate(input:$input){
        stagedTargets{ url resourceUrl parameters{ name value } }
        userErrors{ message } } }"""
    cible = graphql(env, requete, {"input": [{
        "filename": chemin.name, "mimeType": "image/png",
        "resource": "IMAGE", "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if cible["userErrors"]:
        raise RuntimeError(cible["userErrors"])
    cible = cible["stagedTargets"][0]
    commande = ["curl", "-sS", "-X", "POST", cible["url"]]
    for p in cible["parameters"]:
        commande += ["-F", f"{p['name']}={p['value']}"]
    commande += ["-F", f"file=@{chemin}"]
    subprocess.run(commande, check=True, capture_output=True)
    return cible["resourceUrl"]


def article_ids(env, blog_handle, blog_titre=None):
    """(id du blog, {handle: article}). Le blog est créé s'il manque et qu'un titre est donné."""
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ id handle
      articles(first:250){ nodes{ id handle isPublished } } } } }"""
    noeuds = graphql(env, requete, {"q": f"handle:{blog_handle}"})["data"]["blogs"]["nodes"]
    # La recherche est floue : seul un handle exact compte.
    blog = next((b for b in noeuds if b["handle"] == blog_handle), None)
    if blog:
        return blog["id"], {a["handle"]: a for a in blog["articles"]["nodes"]}
    if not blog_titre:
        raise RuntimeError(f"blog {blog_handle} absent et aucun blog_titre pour le créer")
    r = graphql(env, """mutation($b:BlogCreateInput!){ blogCreate(blog:$b){
      blog{ id handle } userErrors{ field message } } }""",
                {"b": {"title": blog_titre, "handle": blog_handle}})["data"]["blogCreate"]
    if r["userErrors"] or r["blog"]["handle"] != blog_handle:
        raise RuntimeError(f"blogCreate {blog_handle} : {r['userErrors'] or r['blog']}")
    print(f"blog {blog_handle} créé")
    return r["blog"]["id"], {}


def entree_creation(blog_id, fiche, auteur):
    """L'entree d'articleCreate : brouillon, SANS date.

    `isPublished: False` est obligatoire, sinon articleCreate publie sur-le-champ.
    `publishDate` est volontairement ABSENT : la poser ici programmerait un article
    dont le corps est encore le placeholder. Si `envoyer` echoue juste apres, l'article
    partirait en ligne a sa date avec « En cours. » Sans date, il reste un brouillon
    muet qui ne peut jamais surfacer. C'est `envoyer` qui pose la date, une fois le
    corps rempli.
    """
    return {"blogId": blog_id, "title": fiche["titre"], "handle": fiche["handle"],
            "author": {"name": auteur}, "body": "<p>En cours.</p>", "isPublished": False}


def creer_vide(env, blog_id, fiche, auteur):
    """Cree l'article en brouillon, sans corps : `envoyer` le remplit juste apres.

    `isPublished: False` est OBLIGATOIRE ici : sans lui, articleCreate publie
    immediatement. Constate le 2026-11-02, treize articles partis en ligne d'un coup
    au lieu d'etre etales, et remis en programmation dans la foulee.
    """
    requete = """mutation($article: ArticleCreateInput!){
      articleCreate(article: $article){
        article{ id handle isPublished } userErrors{ field message } } }"""
    r = graphql(env, requete,
                {"article": entree_creation(blog_id, fiche, auteur)})["data"]["articleCreate"]
    if r["userErrors"]:
        raise RuntimeError(f"{fiche['handle']} : {r['userErrors']}")
    return r["article"]


def envoyer(env, fiche, auteur, article, publier, forcer=False, langue="fr"):
    """Pousse le corps local sur la boutique.

    Un article DEJA PUBLIE n'est pas touche sans `--forcer` : Raji corrige dans
    l'admin en parallele, et ecraser une page indexee par le fichier local lui ferait
    perdre ses retouches sans que rien ne le signale.
    """
    if article["isPublished"] and not forcer:
        return None, 0
    html = (chemins(langue)[1] / f"{fiche['handle']}.html").read_text()
    faq = faq_du_corps(html, LANGUES[langue]["h2_paa"])
    if len(faq) < 4:
        raise RuntimeError(f"{fiche['handle']} : {len(faq)} questions extraites du corps")
    entree = {
        "title": fiche["titre"],
        "body": html,
        "summary": fiche["resume"],
        "tags": fiche["tags"],
        "author": {"name": auteur},
        "image": {"url": televerser(env, ICI / "articles" / fiche["image"]), "altText": fiche["alt"]},
        "metafields": [
            {"namespace": "cal", "key": "faq", "type": "json", "value": json.dumps(faq, ensure_ascii=False)},
            {"namespace": "cal", "key": "produit_encart", "type": "single_line_text_field", "value": fiche["produit_encart"]},
            {"namespace": "cal", "key": "collection", "type": "single_line_text_field", "value": fiche["collection"]},
            {"namespace": "global", "key": "title_tag", "type": "single_line_text_field", "value": fiche["title_tag"]},
            {"namespace": "global", "key": "description_tag", "type": "single_line_text_field", "value": fiche["description_tag"]},
        ],
    }
    if fiche.get("publier_le") and not article["isPublished"]:
        # Programmation : isPublished false AVEC publishDate futur. L'inverse est refusé par Shopify.
        entree["isPublished"] = False
        entree["publishDate"] = fiche["publier_le"]
    elif publier and not article["isPublished"]:
        entree["isPublished"] = True
    requete = """mutation($id:ID!,$article:ArticleUpdateInput!){
      articleUpdate(id:$id, article:$article){
        article{ handle isPublished publishedAt } userErrors{ field message } } }"""
    r = graphql(env, requete, {"id": article["id"], "article": entree})["data"]["articleUpdate"]
    if r["userErrors"]:
        raise RuntimeError(f"{fiche['handle']} : {r['userErrors']}")
    return r["article"], len(faq)


def autotest():
    rates = []
    e = entree_creation("gid://b/1", {"titre": "T", "handle": "h",
                                      "publier_le": "2099-01-01T08:00:00Z"}, "Raji R.")
    if "publishDate" in e:
        rates.append("entree_creation pose une date : un placeholder pourrait etre programme")
    if e.get("isPublished") is not False:
        rates.append("entree_creation ne force pas isPublished a False")

    vu = {}
    faux = {"id": "gid://a/1", "handle": "deja", "isPublished": True}
    rendu, n = envoyer(vu, {"handle": "deja"}, "Raji R.", faux, True)
    if rendu is not None:
        rates.append("un article deja publie a ete pousse sans --forcer")

    for r in rates:
        print("   -", r)
    print("ECHEC des cas" if rates else "Cas d'envoi : conformes.")
    return 1 if rates else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--publier", action="store_true")
    ap.add_argument("--brouillon", action="store_true")
    ap.add_argument("--un")
    ap.add_argument("--forcer", action="store_true",
                    help="ecrase le corps d'un article deja publie")
    ap.add_argument("--autotest", action="store_true")
    ap.add_argument("--langue", choices=sorted(LANGUES), default="fr")
    args = ap.parse_args()
    if args.autotest:
        return autotest()
    if args.publier == args.brouillon:
        ap.error("choisir --publier ou --brouillon")

    gate = subprocess.run([sys.executable, str(ICI / "outils" / "gate_articles.py"),
                           "--langue", args.langue],
                          capture_output=True, text=True)
    if gate.returncode:
        # stderr aussi : un gate qui plante n'ecrit rien sur stdout, et l'operateur
        # se retrouvait devant un message vide sans savoir pourquoi.
        print(gate.stdout)
        if gate.stderr.strip():
            print(gate.stderr)
        print("Gate en échec : rien n'est envoyé.")
        return 1

    manifeste = json.loads(chemins(args.langue)[0].read_text())
    env = charger_env(ENV)
    verifier_boutique(env, DOMAINE)
    blog_id, existants = article_ids(env, manifeste["blog"], manifeste.get("blog_titre"))

    for fiche in manifeste["articles"]:
        if args.un and fiche["handle"] != args.un:
            continue
        article = existants.get(fiche["handle"])
        if not article:
            article = creer_vide(env, blog_id, fiche, manifeste["auteur"])
            print(f"{fiche['handle']:28} créé en brouillon")
        rendu, n = envoyer(env, fiche, manifeste["auteur"], article, args.publier,
                           args.forcer, args.langue)
        if rendu is None:
            print(f"{fiche['handle']:28} déjà publié, non touché (--forcer pour écraser)")
            continue
        if rendu["isPublished"]:
            etat = "publié"
        elif rendu["publishedAt"]:
            etat = "programmé " + rendu["publishedAt"][:16].replace("T", " ") + " UTC"
        else:
            etat = "brouillon"
        print(f"{fiche['handle']:28} {etat:26} {n} questions FAQ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
