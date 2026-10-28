"""Trio naissance : une peluche kawaii au choix, le doudou plat lapin têtes d'ours, le lange oursons.

Décisions de Raji le 23/10 : composition kawaii + B1 + B6, prix 59,90 € (64,70 € à l'unité), nom « Trio »
et pas « coffret » : trois fournisseurs AliExpress = trois colis, sans boîte, et la fiche le dit.
Produit créé par productSet (pas d'import DSERS) ; le mapping DSERS en lot est à faire à la main.
Il entre dans la collection coffret-naissance par son type « Coffret » (collection automatique).
Usage : python3 donnees/trio_naissance.py [carre.png paysage.png]   (produit laissé en DRAFT)
carre = couverture de la fiche ; paysage (4:3) = image de boutique shop_images/cal-trio-naissance.png pour les sections.   (produit laissé en DRAFT)
"""
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import fiches_peluches as fp  # noqa: E402
from fiches_couleurs import VALEURS, slug  # noqa: E402

ANIMAUX = VALEURS["kawaii-16"]
PRIX = "59.90"
PORT = 1.99               # port inconnu = 1,99 (règle du plan du 23/10)
COUT_KAWAII_MAX = 5.63    # lapin, relevé Shopify du 23/10
HANDLE = "trio-naissance-peluche-doudou-plat-lange"
B1 = ("doudou-plat-lapin-tetes-d-ours", "Têtes d'ours")  # seul imprimé qui a sa propre photo (couverture du carrousel)
B6 = ("lange-bebe-mousseline-oursons", None)
ALT = "Trio naissance : une petite peluche ours kawaii, un doudou plat lapin imprimé têtes d'ours et un lange imprimé oursons"

FICHE = {
    "titre": "Trio naissance : peluche au choix, doudou plat et lange",
    "seo_titre": "Trio naissance : peluche, doudou plat et lange | Calinuage",
    "seo_desc": "Une peluche kawaii au choix, un doudou plat lapin en gaze de coton et un lange en mousseline, "
                "tous deux imprimés ours. En trois colis, livraison offerte.",
    "tags": ["cadeau", "coffret", "trio"],
    "accroche": "Trois douceurs à offrir, choisies pour aller ensemble.",
    "benefices": ["Une peluche kawaii 16 cm au choix", "Un doudou plat lapin en gaze de coton",
                  "Un lange en mousseline imprimé oursons"],
    "pourquoi": {"titre": "Trois pièces qui vont ensemble", "cartes": [
        {"titre": "Assorties", "texte": "Le doudou plat et le lange sont tous deux imprimés d'ours. La peluche, vous la "
                                        "choisissez parmi quatorze animaux."},
        {"titre": "Moins cher qu'à l'unité", "texte": "Le trio coûte moins cher que les trois pièces achetées une à une, "
                                                     "et la livraison est offerte."},
        {"titre": "Dit franchement", "texte": "Les trois pièces viennent de trois fournisseurs différents : elles arrivent "
                                             "en trois colis, sans boîte cadeau."}]},
    "histoire": ["Un trio pour accueillir bébé : une petite peluche kawaii de 16 cm, un doudou plat lapin en gaze de coton "
                 "et un lange en mousseline, tous deux imprimés d'ours.",
                 "Chaque pièce est la même que sur sa propre fiche. Elles sont expédiées séparément, en trois colis, "
                 "sans boîte cadeau."],
    "details": ["Peluche kawaii : 16 cm de haut, animal au choix", "Doudou plat lapin : 30 x 30 cm, gaze de coton, imprimé têtes d'ours",
                "Lange : 80 x 65 cm, mousseline coton et polyester, imprimé oursons",
                "Livraison : trois colis séparés, sans boîte cadeau"],
    "dimensions": "", "matiere": "", "format": "trio",
    "photos": [("trio", ALT)],
}


def entree(couts_kawaii, cout_b1_b6, pid=None, fichiers=()):
    """Entrée productSet. couts_kawaii : {animal: coût} ; fichiers : [(url, alt)].
    pid obligatoire au second passage (sinon doublon)."""
    f = FICHE
    e = {"title": f["titre"], "handle": HANDLE, "descriptionHtml": fp.sj.description_fiche(HANDLE, fp._description(f)), "productType": "Coffret",
         "vendor": "Calinuage", "status": "DRAFT", "tags": f["tags"],
         "seo": fp.sj.seo(HANDLE, f["seo_titre"], f["seo_desc"]), "metafields": fp.metachamps(f),
         "productOptions": [{"name": "Peluche", "values": [{"name": a} for a in ANIMAUX]}],
         "variants": [{"optionValues": [{"optionName": "Peluche", "name": a}], "price": PRIX, "taxable": False,
                       "inventoryPolicy": "CONTINUE",
                       "inventoryItem": {"cost": round(couts_kawaii[a] + cout_b1_b6, 2), "tracked": False,
                                         "requiresShipping": True}} for a in ANIMAUX]}
    if pid:
        e["id"] = pid
    if fichiers:
        e["files"] = [{"originalSource": u, "alt": a, "contentType": "IMAGE"} for u, a in fichiers]
    return e


def _cout(env, handle, variante=None):
    p = graphql(env, """query($h: String!) { productByIdentifier(identifier: {handle: $h}) {
      variants(first: 30) { nodes { title inventoryItem { unitCost { amount } } } } } }""", {"h": handle})["data"]["productByIdentifier"]
    if not p:
        raise RuntimeError(f"{handle} introuvable")
    v = next(v for v in p["variants"]["nodes"] if variante in (None, v["title"]))
    return float(v["inventoryItem"]["unitCost"]["amount"])


def televerser(env, chemin, nom):
    """Image locale -> resourceUrl de staged upload (PNG : le CDN ne sert jamais le webp en webp)."""
    from images import _multipart
    cible = graphql(env, """mutation($i: [StagedUploadInput!]!) { stagedUploadsCreate(input: $i) {
      stagedTargets { url resourceUrl parameters { name value } } userErrors { message } } }""",
                    {"i": [{"filename": nom, "mimeType": "image/png", "resource": "IMAGE",
                            "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]["stagedTargets"][0]
    corps, ctype = _multipart([(p["name"], p["value"]) for p in cible["parameters"]], nom,
                              Path(chemin).read_bytes(), "image/png")
    urllib.request.urlopen(urllib.request.Request(cible["url"], data=corps, headers={"Content-Type": ctype}), timeout=120).read()
    return cible["resourceUrl"]


def _couverture(env, handle):
    m = graphql(env, """query($h: String!) { productByIdentifier(identifier: {handle: $h}) {
      featuredMedia { alt preview { image { url } } } } }""", {"h": handle})["data"]["productByIdentifier"]["featuredMedia"]
    return m["preview"]["image"]["url"].split("?")[0], m["alt"]


def poser(env, carre=None, paysage=None):
    verifier_boutique(env, fp.BOUTIQUE)
    couts = {a: _cout(env, f"peluche-{slug(a)}-kawaii-16-cm") for a in ANIMAUX}
    b1_b6 = _cout(env, *B1) + _cout(env, *B6)
    existant = graphql(env, "query($h: String!) { productByIdentifier(identifier: {handle: $h}) { id } }",
                       {"h": HANDLE})["data"]["productByIdentifier"]
    # Galerie : le montage, puis la vraie couverture de chaque pièce (photos du site, aucune photo fournisseur).
    fichiers = [(televerser(env, carre, "cal-trio-naissance-carre.png"), ALT)] + [
        _couverture(env, h) for h in ("peluche-ours-kawaii-16-cm", B1[0], B6[0])] if carre else ()
    corps = fp._ok(graphql(env, """mutation($p: ProductSetInput!) { productSet(synchronous: true, input: $p) {
      product { id status } userErrors { field message } } }""",
                        {"p": entree(couts, b1_b6, (existant or {}).get("id"), fichiers)}), "productSet")
    pid = corps["product"]["id"]
    # Canal Boutique en ligne : sans lui, un produit ACTIVE rend 404 (mémoire « ACTIVE n'est pas en ligne »).
    pub = next(n["id"] for n in graphql(env, "{ publications(first: 10) { nodes { id name } } }")["data"]["publications"]["nodes"]
               if n["name"] == "Online Store")
    fp._ok(graphql(env, """mutation($id: ID!, $p: [PublicationInput!]!) { publishablePublish(id: $id, input: $p) {
      userErrors { field message } } }""", {"id": pid, "p": [{"publicationId": pub}]}), "publication")
    if paysage:
        fp._ok(graphql(env, """mutation($f: [FileCreateInput!]!) { fileCreate(files: $f) { files { id } userErrors { field message } } }""",
                       {"f": [{"originalSource": televerser(env, paysage, "cal-trio-naissance.png"), "alt": ALT,
                               "contentType": "IMAGE"}]}), "image de boutique")
    print(f"trio pose : {pid} {corps['product']['status']} ; coût max {max(couts.values()) + b1_b6:.2f} € hors port")
    return pid


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"), *sys.argv[1:3])
