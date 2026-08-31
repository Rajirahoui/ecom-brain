# -*- coding: utf-8 -*-
"""Fiches par catégorie (30/08) : sections ch-fiche-griffoir/mural/piece + templates,
bundles DRAFT (composition griffoirs, mur complet), poteau de rechange à formules,
ménage vendor/collections/titres. Purge gate/GMC : zéro avis, zéro barré, zéro promesse."""
import json, os, sys
from shopify import gql

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = "gid://shopify/OnlineStoreTheme/199195394431"
PUB_ONLINE = "gid://shopify/Publication/350565990783"

COL = {
    "arbres": "gid://shopify/Collection/703664423295",
    "griffoirs": "gid://shopify/Collection/703664456063",
    "muraux": "gid://shopify/Collection/703664488831",
    "pieces": "gid://shopify/Collection/703664521599",
}
P = {
    "parcours5": "gid://shopify/Product/15867447705983",
    "doublon": "gid://shopify/Product/15867447640447",
    "herbe": "gid://shopify/Product/15867447869823",
    "jouet": "gid://shopify/Product/15867837088127",
    "g_poteau42": "gid://shopify/Product/15867447247231",
    "g_feuille": "gid://shopify/Product/15867447345535",
    "g_souris": "gid://shopify/Product/15867447411071",
    "g_planche": "gid://shopify/Product/15867447542143",
    "hamac": "gid://shopify/Product/15867447804287",
}

def run(label, query, variables=None, path=None):
    r = gql(query, variables)
    if "errors" in r:
        sys.exit(f"[{label}] ERREURS GraphQL : {json.dumps(r['errors'], ensure_ascii=False)}")
    d = r["data"]
    if path:
        node = d
        for k in path.split("."):
            node = node[k]
        errs = node.get("userErrors") or []
        if errs:
            sys.exit(f"[{label}] userErrors : {json.dumps(errs, ensure_ascii=False)}")
    print(f"ok  {label}")
    return d

# ---------- 1. Sections (AVANT les templates) ----------
UPSERT = """mutation($themeId: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $themeId, files: $files) {
    upsertedThemeFiles { filename }
    userErrors { field message }
  }
}"""

sections = []
for name in ["ch-fiche-griffoir", "ch-fiche-mural", "ch-fiche-piece"]:
    body = open(f"{HERE}/sections/{name}.liquid", encoding="utf-8").read()
    sections.append({"filename": f"sections/{name}.liquid",
                     "body": {"type": "TEXT", "value": body}})
run("sections x3", UPSERT, {"themeId": THEME, "files": sections}, "themeFilesUpsert")

# ---------- 2. Templates ----------
templates = []
for suffix, sec in [("ch-griffoir", "ch-fiche-griffoir"), ("ch-mural", "ch-fiche-mural"), ("ch-piece", "ch-fiche-piece")]:
    tpl = json.dumps({"sections": {"main": {"type": sec, "settings": {}}}, "order": ["main"]})
    templates.append({"filename": f"templates/product.{suffix}.json",
                      "body": {"type": "TEXT", "value": tpl}})
run("templates x3", UPSERT, {"themeId": THEME, "files": templates}, "themeFilesUpsert")


# ---------- Garde-fou descriptions (regle Raji du 2026-08-31) ----------
# Deux blocs sont bannis de toute description produit, definitivement :
#   « Ce qu'il a »                      titre creux, la liste se lit seule
#   « Ce que nous ne savons pas encore » aveu d'ignorance juste avant l'achat
# Ils ne se reecrivent pas : ils se suppriment a la source.
BLOCS_INTERDITS = ("Ce que nous ne savons pas encore", "Ce qu'il a")


def verifie_description(html, ou=""):
    for bloc in BLOCS_INTERDITS:
        if bloc.lower() in html.lower():
            raise SystemExit(f"REFUS : bloc interdit « {bloc} » dans la description {ou}")
    return html

# ---------- 3. Ménage produits existants ----------
PUPDATE = """mutation($input: ProductUpdateInput!) {
  productUpdate(product: $input) { product { id } userErrors { field message } }
}"""

desc_parcours5 = ("<p>Un meuble mural en pin massif : votre chat gagne de la hauteur, vous ne perdez pas un centimètre au sol.</p>"
  "<h3>Ce que vous recevez</h3><ul>\n<li>Une maisonnette fermée, en pin massif</li>\n"
  "<li>Un poteau à gratter habillé de sisal</li>\n<li>Une échelle en bois et les étagères du parcours</li>\n"
  "<li>Un seul colis, monté par vos soins</li>\n</ul>"
  "<h3>D'où il part</h3><p>Cet ensemble est expédié depuis la France. Nous n'annoncerons un délai chiffré qu'une fois une commande réellement reçue et chronométrée.</p>"
  )

run("desc parcours 5 él. (visserie retirée)", PUPDATE, {"input": {"id": P["parcours5"], "descriptionHtml": verifie_description(desc_parcours5, "parcours5")}}, "productUpdate")
run("titre doublon nettoyé", PUPDATE, {"input": {"id": P["doublon"], "title": "Parcours mural bois, 3 éléments"}}, "productUpdate")
run("herbe vendor+template", PUPDATE, {"input": {"id": P["herbe"], "vendor": "CHATELIERS", "templateSuffix": "ch-produit"}}, "productUpdate")
run("jouet vendor+template", PUPDATE, {"input": {"id": P["jouet"], "vendor": "CHATELIERS", "templateSuffix": "ch-produit"}}, "productUpdate")

# ---------- 4. Nouveaux produits ----------
PSET = """mutation($input: ProductSetInput!) {
  productSet(input: $input) { product { id handle } userErrors { field message } }
}"""

def default_variant(price, sku):
    return {"productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
            "variants": [{"optionValues": [{"optionName": "Title", "name": "Default Title"}],
                          "price": price, "sku": sku}]}

d = run("bundle composition griffoirs", PSET, {"input": {
    "title": "La composition · feuille + souris",
    "handle": "composition-feuille-souris",
    "descriptionHtml": ("<p>Les deux motifs, feuille et souris, posés ensemble sur la zone que le chat griffe déjà. "
        "Une composition murale, pas un empilement d'accessoires.</p>"
        "<h3>Ce que contient le pack</h3><ul>\n<li>1 griffoir mural sisal, forme feuille</li>\n"
        "<li>1 griffoir mural sisal, forme souris</li>\n</ul>"
        "<p><em>Chaque motif reste vendu séparément sur la boutique.</em></p>"),
    "vendor": "CHATELIERS", "productType": "Bundle", "status": "DRAFT",
    "templateSuffix": "ch-bundle", **default_variant("71.90", "CHAT-BUNDLE-COMPO"),
}}, "productSet")
bundle_compo = d["productSet"]["product"]["id"]

d = run("bundle mur complet muraux", PSET, {"input": {
    "title": "Le mur complet · parcours + hamac",
    "handle": "mur-complet-parcours-hamac",
    "descriptionHtml": ("<p>Le parcours en pin massif prolongé d'un hamac fixé à hauteur de fenêtre : "
        "le trajet, la griffade et la sieste sur le même mur.</p>"
        "<h3>Ce que contient le pack</h3><ul>\n<li>1 parcours mural en pin massif : maisonnette, poteau sisal, échelle et étagères</li>\n"
        "<li>1 hamac mural</li>\n</ul>"
        "<p><em>Le parcours et le hamac restent vendus séparément sur la boutique.</em></p>"),
    "vendor": "CHATELIERS", "productType": "Bundle", "status": "DRAFT",
    "templateSuffix": "ch-bundle", **default_variant("184.90", "CHAT-BUNDLE-MUR"),
}}, "productSet")
bundle_mur = d["productSet"]["product"]["id"]

d = run("poteau de rechange (3 formules)", PSET, {"input": {
    "title": "Poteau sisal de rechange",
    "handle": "poteau-sisal-de-rechange",
    "descriptionHtml": ("<p>Le sisal s'use, l'arbre reste. C'est la pièce que le chat attaque en premier, et la seule qu'on remplace : "
        "deux vis, cinq minutes, et l'arbre repart pour un tour.</p>"
        "<h3>Pourquoi cette pièce existe</h3><p>Un arbre qu'on jette quand le sisal est mangé est un meuble jetable. "
        "Les pièces d'usure vendues à l'unité, c'est la différence entre un achat et un abonnement déguisé.</p>"
        ),
    "vendor": "CHATELIERS", "productType": "Pièce de rechange", "status": "DRAFT",
    "templateSuffix": "ch-piece",
    "productOptions": [{"name": "Formule", "values": [{"name": "À l'unité"}, {"name": "Lot de 2"}, {"name": "Lot de 4"}]}],
    "variants": [
        {"optionValues": [{"optionName": "Formule", "name": "À l'unité"}], "price": "14.90", "sku": "CHAT-P1-POTEAU"},
        {"optionValues": [{"optionName": "Formule", "name": "Lot de 2"}], "price": "27.90", "sku": "CHAT-P1-POTEAU-X2"},
        {"optionValues": [{"optionName": "Formule", "name": "Lot de 4"}], "price": "49.90", "sku": "CHAT-P1-POTEAU-X4"},
    ],
}}, "productSet")
poteau = d["productSet"]["product"]["id"]

# ---------- 5. Collections ----------
CADD = """mutation($id: ID!, $productIds: [ID!]!) {
  collectionAddProducts(id: $id, productIds: $productIds) { collection { id } userErrors { field message } }
}"""
run("compo -> griffoirs", CADD, {"id": COL["griffoirs"], "productIds": [bundle_compo]}, "collectionAddProducts")
run("mur complet -> muraux", CADD, {"id": COL["muraux"], "productIds": [bundle_mur]}, "collectionAddProducts")
run("poteau -> pièces", CADD, {"id": COL["pieces"], "productIds": [poteau]}, "collectionAddProducts")

CCREATE = """mutation($input: CollectionInput!) {
  collectionCreate(input: $input) { collection { id handle } userErrors { field message } }
}"""
d = run("collection Accessoires", CCREATE, {"input": {
    "title": "Accessoires", "handle": "accessoires", "templateSuffix": "ch-collection",
    "descriptionHtml": "<p>L'herbe à chat et les petits compléments qui aident un arbre, un griffoir ou un parcours à être adopté.</p>",
}}, "collectionCreate")
col_acc = d["collectionCreate"]["collection"]["id"]
run("herbe+jouet -> accessoires", CADD, {"id": col_acc, "productIds": [P["herbe"], P["jouet"]]}, "collectionAddProducts")

PPUB = """mutation($id: ID!, $input: [PublicationInput!]!) {
  publishablePublish(id: $id, input: $input) { userErrors { field message } }
}"""
run("publier collection accessoires", PPUB, {"id": col_acc, "input": [{"publicationId": PUB_ONLINE}]}, "publishablePublish")
for pid, lab in [(bundle_compo, "compo"), (bundle_mur, "mur"), (poteau, "poteau")]:
    run(f"publication Online Store {lab}", PPUB, {"id": pid, "input": [{"publicationId": PUB_ONLINE}]}, "publishablePublish")

# ---------- 6. Templates par produit ----------
for pid in [P["g_poteau42"], P["g_feuille"], P["g_souris"], P["g_planche"]]:
    run(f"template ch-griffoir {pid.rsplit('/',1)[1]}", PUPDATE, {"input": {"id": pid, "templateSuffix": "ch-griffoir"}}, "productUpdate")
for pid in [P["doublon"], P["parcours5"], P["hamac"]]:
    run(f"template ch-mural {pid.rsplit('/',1)[1]}", PUPDATE, {"input": {"id": pid, "templateSuffix": "ch-mural"}}, "productUpdate")

# ---------- 7. Collection arbres-a-chat -> dynamique ----------
CUPDATE = """mutation($input: CollectionInput!) {
  collectionUpdate(input: $input) { collection { id templateSuffix } userErrors { field message } }
}"""
run("arbres-a-chat -> ch-collection", CUPDATE, {"input": {"id": COL["arbres"], "templateSuffix": "ch-collection"}}, "collectionUpdate")

print("\nTERMINÉ. Bundles DRAFT :", bundle_compo, bundle_mur, "· poteau :", poteau)
