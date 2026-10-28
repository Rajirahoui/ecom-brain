"""Collections Calinuage (handles, SEO, textes, regles automatiques), posees par l'Admin API.

Source unique des textes : maquette-v2/cats_seo.py. Les FAQ qui contiennent encore un
crochet (donnee fournisseur manquante) sont omises et reviennent quand la donnee existe.
Usage : python3 donnees/catalogue.py
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI / "maquette-v2"))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import cats_seo  # noqa: E402
import seo_jotaro as sj  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"

REGLES = {
    "peluche": [("TYPE", "EQUALS", "Peluche")],
    "doudou": [("TYPE", "CONTAINS", "Doudou")],
    "doudou-personnalise": [("TAG", "EQUALS", "format:perso")],
    "doudou-lapin": [("TAG", "EQUALS", "animal:lapin")],
    "ours-en-peluche": [("TAG", "EQUALS", "animal:ours")],
    "doudou-plat": [("TAG", "EQUALS", "format:plat")],
    "cadeau-naissance": [("TAG", "EQUALS", "cadeau")],
    "cadeau-naissance-garcon": [("TAG", "EQUALS", "cadeau-garcon")],
    "coffret-naissance": [("TYPE", "EQUALS", "Coffret")],
}

COFFRET = {
    "title": "Coffret naissance",
    "intro": "Le trio naissance : une peluche kawaii au choix, un doudou plat lapin et un lange, tous deux imprimés d'ours. "
             "Livré en trois colis, sans boîte cadeau.",
    "seo": {"title": "Coffret naissance : peluche, doudou et lange | Calinuage",
            "description": "Cadeau de naissance : une peluche kawaii au choix, un doudou plat lapin et un lange assortis, "
                           "livrés en trois colis. Livraison offerte."},
    "seo_h2": "", "seo_texte": [], "faq": [],
}


def collections_attendues():
    sortie = {}
    for k in cats_seo.ORDRE:
        c = cats_seo.CATS[k]
        handle = c["url"].rsplit("/", 1)[1]
        sortie[handle] = {
            "title": c["h1"],
            "intro": c["sous"],
            "seo": {"title": c["title"], "description": c["meta"]},
            "seo_h2": c["h2"],
            "seo_texte": list(c["texte"]),
            "faq": [(q, a) for q, a in c["faq"] if "[" not in q + a],
        }
    sortie["coffret-naissance"] = COFFRET
    return sortie


def _rich(paragraphes):
    return json.dumps({"type": "root", "children": [
        {"type": "paragraph", "children": [{"type": "text", "value": p}]} for p in paragraphes]}, ensure_ascii=False)


def _metachamps(x, handle):
    m = [{"namespace": "cal", "key": "intro", "type": "single_line_text_field", "value": x["intro"]}]
    if x["seo_h2"]:
        m.append({"namespace": "cal", "key": "seo_h2", "type": "single_line_text_field", "value": x["seo_h2"]})
    if x["seo_texte"]:
        m.append({"namespace": "cal", "key": "seo_texte", "type": "rich_text_field", "value": sj.seo_texte_collection(handle, _rich(x["seo_texte"]))})
    if x["faq"]:
        m.append({"namespace": "cal", "key": "faq", "type": "json",
                  "value": json.dumps([{"q": q, "a": a} for q, a in x["faq"]], ensure_ascii=False)})
    return m


def _verifier(rep, quoi):
    if rep["userErrors"]:
        raise RuntimeError(f"{quoi} : {rep['userErrors']}")
    return rep


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    pubs = graphql(env, "{ publications(first: 20) { nodes { id name } } }", transport=transport)
    boutique_en_ligne = next(p["id"] for p in pubs["data"]["publications"]["nodes"] if p["name"] == "Online Store")
    for handle, x in collections_attendues().items():
        existante = graphql(env, "query($h: String!) { collectionByHandle(handle: $h) { id } }",
                            {"h": handle}, transport=transport)["data"]["collectionByHandle"]
        entree = {"title": x["title"], "handle": handle, "descriptionHtml": f"<p>{x['intro']}</p>",
                  "seo": sj.seo(handle, x["seo"]["title"], x["seo"]["description"]), "metafields": _metachamps(x, handle)}
        if existante:
            entree["id"] = existante["id"]
            rep = _verifier(graphql(env, """mutation($c: CollectionInput!) {
              collectionUpdate(input: $c) { collection { id handle } userErrors { field message } } }""",
                                    {"c": entree}, transport=transport)["data"]["collectionUpdate"], handle)
        else:
            entree["ruleSet"] = {"appliedDisjunctively": False, "rules": [
                {"column": col, "relation": rel, "condition": cond} for col, rel, cond in REGLES[handle]]}
            rep = _verifier(graphql(env, """mutation($c: CollectionInput!) {
              collectionCreate(input: $c) { collection { id handle } userErrors { field message } } }""",
                                    {"c": entree}, transport=transport)["data"]["collectionCreate"], handle)
        cid = rep["collection"]["id"]
        _verifier(graphql(env, """mutation($id: ID!, $p: [PublicationInput!]!) {
          publishablePublish(id: $id, input: $p) { userErrors { field message } } }""",
                          {"id": cid, "p": [{"publicationId": boutique_en_ligne}]},
                          transport=transport)["data"]["publishablePublish"], handle + " publication")
        print("collection posee :", handle, "(mise a jour)" if existante else "(creee)")


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"))
