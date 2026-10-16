"""Produits de travail Calinuage, toujours en DRAFT, poses par productSet.

Aucune preuve inventee : certificat, fabricant, matiere exacte, dimensions, entretien et
« tous ages » restent vides tant que le fournisseur ne les a pas transmis (la fiche masque
ce qui manque). Pas d'option « En double » tant que l'avantage du second n'est pas fixe,
pas de coffret tant que son prix n'est pas decide.
Usage : python3 donnees/produits_dev.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"


def _mf(cle, valeur, type_="single_line_text_field"):
    return {"namespace": "cal", "key": cle, "type": type_, "value": valeur}


def _produit(titre, handle, type_, tags, description, prix, coloris, metas, gabarit=""):
    return {
        "title": titre, "handle": handle, "status": "DRAFT", "productType": type_, "vendor": "Calinuage",
        "tags": tags, "descriptionHtml": description, "templateSuffix": gabarit, "prix": prix,
        "coloris": coloris, "metafields": metas,
    }


PERSO = [
    ("Plume, doudou lapin brodé au prénom", "doudou-lapin-brode-prenom", "lapin", "Lapin",
     "Elle écoute tout avec ses grandes oreilles, surtout les berceuses.", ["Crème", "Rose poudré", "Bleu ciel", "Sauge"]),
    ("Sacha, doudou lion brodé au prénom", "doudou-lion-brode-prenom", "lion", "Lion",
     "Il rugit tout bas pour ne réveiller personne.", ["Crème", "Moutarde", "Sauge"]),
    ("Bambou, doudou panda brodé au prénom", "doudou-panda-brode-prenom", "panda", "Panda",
     "Il fait la sieste n’importe où, surtout dans les bras.", ["Bleu ciel", "Rose poudré", "Crème"]),
    ("Georgette, doudou oie brodée au prénom", "doudou-oie-brode-prenom", "oie", "Oie",
     "Elle se dandine du berceau au parc, sans jamais se perdre.", ["Blanc", "Bleu ciel", "Rose poudré", "Terracotta"]),
]


def produits_attendus():
    sortie = [_produit(
        "Plume, doudou lapin plat", "plume-doudou-lapin-plat", "Doudou",
        ["animal:lapin", "format:plat", "cadeau"],
        "<p>Plume est un doudou plat tout doux, avec une tête de lapin. Léger, il se glisse dans la petite main.</p>",
        "29.90", ["Crème"],
        [_mf("trait", "Elle écoute tout avec ses grandes oreilles, surtout les berceuses."), _mf("animal", "Lapin"), _mf("format", "plat")])]
    for titre, handle, cle, animal, trait, coloris in PERSO:
        sortie.append(_produit(
            titre, handle, "Doudou personnalisé", [f"animal:{cle}", "format:perso", "cadeau"],
            "<p>Un doudou plat tout doux, brodé au prénom de bébé. Le cadeau qui n’appartient qu’à lui.</p>",
            "29.90", coloris, [_mf("trait", trait), _mf("animal", animal), _mf("format", "perso")], gabarit="perso"))
    return sortie


def _entree(p, existant_id=None):
    e = {k: p[k] for k in ("title", "handle", "status", "productType", "vendor", "tags", "descriptionHtml", "metafields")}
    e["templateSuffix"] = p["templateSuffix"] or None
    e["productOptions"] = [{"name": "Coloris", "values": [{"name": c} for c in p["coloris"]]}]
    e["variants"] = [{"optionValues": [{"optionName": "Coloris", "name": c}], "price": p["prix"],
                      "inventoryItem": {"tracked": False}} for c in p["coloris"]]
    if existant_id:
        e["id"] = existant_id
    return e


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    for p in produits_attendus():
        trouve = graphql(env, "query($q: String!) { products(first: 1, query: $q) { nodes { id handle status } } }",
                         {"q": f"handle:{p['handle']}"}, transport=transport)["data"]["products"]["nodes"]
        existant = trouve[0] if trouve and trouve[0]["handle"] == p["handle"] else None
        if existant and existant["status"] != "DRAFT":
            print("ignore (deja", existant["status"], "par Raji) :", p["handle"])
            continue
        rep = graphql(env, """mutation($p: ProductSetInput!) {
          productSet(synchronous: true, input: $p) { product { id handle status } userErrors { field message } } }""",
                      {"p": _entree(p, existant and existant["id"])}, transport=transport)["data"]["productSet"]
        if rep["userErrors"]:
            raise RuntimeError(f"{p['handle']} : {rep['userErrors']}")
        print("produit pose :", rep["product"]["handle"], rep["product"]["status"], "(mis a jour)" if existant else "(cree)")


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
