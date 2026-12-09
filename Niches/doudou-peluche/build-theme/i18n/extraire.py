"""Lit le contenu traduisible de Calinuage → i18n/source.json, et les segments uniques → i18n/a_traduire.json.

Périmètre (design du 08/12) : fiches ACTIVE, collections, pages, politiques, menus et liens, options,
métachamps cal.* des fiches ACTIVE et des collections (sauf cal.format, un code), textes alternatifs,
gabarits et réglages du thème, noms des modes de livraison, filtres.
Usage : python3 i18n/extraire.py
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI.parent))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import enregistrer  # noqa: E402
import mots_cles  # noqa: E402

TYPES = ["PRODUCT", "COLLECTION", "PAGE", "SHOP_POLICY", "LINK", "MENU", "METAFIELD", "MEDIA_IMAGE", "PRODUCT_OPTION",
         "PRODUCT_OPTION_VALUE", "ONLINE_STORE_THEME_JSON_TEMPLATE", "ONLINE_STORE_THEME_SECTION_GROUP",
         "ONLINE_STORE_THEME_SETTINGS_CATEGORY", "DELIVERY_METHOD_DEFINITION", "FILTER"]
TEXTE = {"SINGLE_LINE_TEXT_FIELD", "MULTI_LINE_TEXT_FIELD", "HTML", "RICH_TEXT_FIELD", "STRING", "JSON", "LIST_SINGLE_LINE_TEXT_FIELD", "INLINE_RICH_TEXT"}
MF_EXCLUS = {"format", "avis_agregat"}


def tout(env, t):
    noeuds, apres = [], None
    while True:
        r = graphql(env, """query($t: TranslatableResourceType!, $a: String) { translatableResources(resourceType: $t, first: 250, after: $a) {
          pageInfo { hasNextPage endCursor } nodes { resourceId translatableContent { key value digest type } } } }""", {"t": t, "a": apres})
        d = r["data"]["translatableResources"]
        noeuds += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            return noeuds
        apres = d["pageInfo"]["endCursor"]


def details(env, ids, fragment):
    out = {}
    for i in range(0, len(ids), 200):
        r = graphql(env, f"query($ids: [ID!]!) {{ nodes(ids: $ids) {{ id {fragment} }} }}", {"ids": ids[i:i + 200]})
        out.update({n["id"]: n for n in r["data"]["nodes"] if n})
    return out


def main():
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, "016bth-kb.myshopify.com")
    actifs = set()
    apres = None
    while True:
        r = graphql(env, """query($a: String) { products(first: 250, after: $a, query: "status:active") {
          pageInfo { hasNextPage endCursor } nodes { id } } }""", {"a": apres})
        actifs |= {n["id"] for n in r["data"]["products"]["nodes"]}
        if not r["data"]["products"]["pageInfo"]["hasNextPage"]:
            break
        apres = r["data"]["products"]["pageInfo"]["endCursor"]
    source = []
    for t in TYPES:
        noeuds = tout(env, t)
        info = {}
        if t == "METAFIELD":
            info = details(env, [n["resourceId"] for n in noeuds], """... on Metafield { namespace key type
              owner { __typename ... on Product { id handle } ... on Collection { handle } } }""")
        if t in ("PRODUCT_OPTION", "PRODUCT_OPTION_VALUE"):
            pass  # options des fiches brouillon comprises : quelques mots, et elles passeront ACTIVE un jour
        for n in noeuds:
            contenu = [{"key": c["key"], "value": c["value"], "digest": c["digest"]} for c in n["translatableContent"]
                       if c["value"] and (c["type"] in TEXTE or c["key"] == "handle") and c["key"] != "general.favicon"]  # handle : type URI
            r = {"resourceId": n["resourceId"], "type": t, "contenu": contenu,
                 "handle": next((c["value"] for c in contenu if c["key"] == "handle"), n["resourceId"].rsplit("/", 1)[-1])}
            if t == "PRODUCT" and n["resourceId"] not in actifs:
                continue
            if t == "METAFIELD":
                m = info.get(n["resourceId"])
                proprio = (m or {}).get("owner") or {}
                if (not m or m["namespace"] != "cal" or m["key"] in MF_EXCLUS
                        or proprio.get("__typename") not in ("Product", "Collection")
                        or (proprio["__typename"] == "Product" and proprio["id"] not in actifs)):
                    continue
                r.update(mf=f"cal.{m['key']}", mf_type=m["type"], handle=f"{proprio['handle']}#{m['key']}")
            if contenu:
                source.append(r)
    (ICI / "source.json").write_text(json.dumps(source, ensure_ascii=False, indent=1))
    a_traduire = {}
    for r in source:
        for item in r["contenu"]:
            for s in enregistrer.textes(r, item, mots_cles.SURCHARGES, "de"):
                a_traduire.setdefault(s, f"{r['type']} {r.get('mf') or item['key']} {r['handle']}"[:120])
    (ICI / "a_traduire.json").write_text(json.dumps(a_traduire, ensure_ascii=False, indent=1))
    par_type = {}
    for r in source:
        par_type[r["type"]] = par_type.get(r["type"], 0) + 1
    print(par_type)
    print(f"{len(a_traduire)} segments uniques, {sum(map(len, a_traduire))} caractères")


if __name__ == "__main__":
    main()
