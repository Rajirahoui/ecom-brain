"""Photos avec enfant (22/10) : remplacent le CONTENU des fichiers d'ambiance existants, meme nom, meme id.

fileUpdate + originalSource garde le nom du fichier, donc toutes les references shopify://shop_images/<nom>
(accueil, collection, fiche, page securite, menu) basculent sans toucher au theme.
La photo papa devient l'image a la une du guide « Comment choisir le premier doudou de bebe ».
La photo rire est un fichier neuf, pour la section Preuves de l'accueil.
Usage : python3 donnees/images_humaines.py [--nouveaux]
"""
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
from donnees.images import AMBIANCE, BOUTIQUE, _multipart  # noqa: E402

REMPLACEMENTS = [
    ("cal-emotion-calin.png", "cal-castelet.jpg", "Un bébé serre contre sa joue un doudou ourson crème, dans un berceau blanc devant un mur bleu ciel"),
    ("cal-emotion-sommeil.png", "cal-compagnon-sieste.jpg", "Un petit garçon endormi dans son lit, la joue contre un doudou ourson crème"),
    ("cal-humain-poche.png", "cal-premiers-calins.jpg", "Un bébé serre un doudou plat lapin contre sa joue, sur une couverture tricotée blanche"),
    ("cal-humain-aventures.png", "cal-ami-aventures.jpg", "Un petit garçon lit une histoire à son ourson en peluche, à l’entrée d’une tente de jeu"),
    ("cal-humain-coffret.png", "cal-coffret.jpg", "Un bébé pose la main sur le doudou ourson d’un coffret ouvert, avec un plaid bébé bleu ciel et une carte"),
    ("cal-humain-double.png", "cal-double.jpg", "Un petit garçon, un doudou ourson dans son sac à dos, tend la main vers l’ourson posé dans son lit"),
    ("cal-humain-securite.png", "cal-chambre.jpg", "Un petit garçon serre un ourson en peluche sur le tapis de sa chambre, son père à côté de lui"),
]
NOUVEAUX = [
    ("cal-emotion-rire.png", "cal-preuves-rire.jpg", "Un petit garçon rit debout dans son lit, un doudou ourson crème sous le bras"),
    ("cal-emotion-papa.png", "cal-hero-papa.jpg", "Un père assis contre un berceau blanc tient son bébé qui serre un doudou ourson crème"),
]
GUIDE = ("cal-emotion-papa.png", "cal-guide-premier-doudou.jpg",
         "Un père assis contre un berceau tient son bébé qui serre un doudou ourson crème",
         "gid://shopify/Article/1005487128907")


def en_jpeg(png):
    """JPG d'origine, jamais webp ni png lourd : le CDN negocie le format a partir du jpg."""
    sortie = Path(tempfile.mkdtemp()) / (png.stem + ".jpg")
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", str(png), "--out", str(sortie)],
                   check=True, capture_output=True)
    return sortie.read_bytes()


def deposer(env, nom, contenu):
    cible = graphql(env, """mutation($i: [StagedUploadInput!]!) { stagedUploadsCreate(input: $i) {
      stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }""",
                    {"i": [{"filename": nom, "mimeType": "image/jpeg", "resource": "FILE", "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if cible["userErrors"]:
        raise RuntimeError(cible["userErrors"])
    t = cible["stagedTargets"][0]
    corps, ctype = _multipart([(p["name"], p["value"]) for p in t["parameters"]], nom, contenu, "image/jpeg")
    urllib.request.urlopen(urllib.request.Request(t["url"], data=corps, headers={"Content-Type": ctype}), timeout=120).read()
    return t["resourceUrl"]


def fichier(env, nom):
    nodes = graphql(env, """query($q: String!) { files(first: 5, query: $q) { nodes { id fileStatus
      ... on MediaImage { image { url } } } } }""", {"q": f"filename:{nom}"})["data"]["files"]["nodes"]
    nodes = [n for n in nodes if (n.get("image") or {}).get("url", "").split("?")[0].endswith("/" + nom)]
    return nodes[0] if nodes else None


def attendre_pret(env, nom):
    for _ in range(30):
        f = fichier(env, nom)
        if f and f["fileStatus"] == "READY" and f.get("image"):
            return f
        time.sleep(2)
    raise RuntimeError(f"{nom} jamais READY")


def creer(env, src, nom, alt):
    """Cree le fichier s'il manque (idempotent), rend son URL CDN."""
    if not fichier(env, nom):
        source = deposer(env, nom, en_jpeg(AMBIANCE / src))
        rep = graphql(env, """mutation($f: [FileCreateInput!]!) { fileCreate(files: $f) {
          files { id } userErrors { field message } } }""",
                      {"f": [{"originalSource": source, "alt": alt, "contentType": "IMAGE", "filename": nom}]})["data"]["fileCreate"]
        if rep["userErrors"]:
            raise RuntimeError(f"{nom} : {rep['userErrors']}")
    return attendre_pret(env, nom)["image"]["url"]


def poser(env, remplacer=True):
    verifier_boutique(env, BOUTIQUE)
    for src, nom, alt in REMPLACEMENTS if remplacer else []:
        f = fichier(env, nom)
        if not f:
            raise RuntimeError(f"{nom} absent des Fichiers : rien remplace")
        source = deposer(env, nom, en_jpeg(AMBIANCE / src))
        rep = graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) {
          files { id fileStatus } userErrors { field message } } }""",
                      {"f": [{"id": f["id"], "originalSource": source, "alt": alt}]})["data"]["fileUpdate"]
        if rep["userErrors"]:
            raise RuntimeError(f"{nom} : {rep['userErrors']}")
        print("remplacee :", nom, attendre_pret(env, nom)["image"]["url"])

    for src, nom, alt in NOUVEAUX:
        print("nouvelle :", creer(env, src, nom, alt))

    src, nom, alt, article = GUIDE
    deja = graphql(env, "query($id: ID!) { article(id: $id) { image { altText } } }", {"id": article})["data"]["article"]["image"]
    if deja and deja["altText"] == alt:
        return  # l'article re-televerse l'image a chaque articleUpdate : on ne le refait pas
    url = creer(env, src, nom, alt)
    rep = graphql(env, """mutation($id: ID!, $a: ArticleUpdateInput!) { articleUpdate(id: $id, article: $a) {
      article { image { url altText } } userErrors { field message } } }""",
                  {"id": article, "a": {"image": {"url": url, "altText": alt}}})["data"]["articleUpdate"]
    if rep["userErrors"]:
        raise RuntimeError(f"article : {rep['userErrors']}")
    print("guide :", rep["article"]["image"])


if __name__ == "__main__":
    # --nouveaux : ne cree que les fichiers manquants, sans retéléverser les remplacements deja poses.
    poser(charger_env("~/.shopify-calinuage.env"), remplacer="--nouveaux" not in sys.argv)
