"""Délai de retour affiché par Calinuage : une seule valeur pour tout le site.

Raji, 22/10 : 14 jours le temps de la validation Merchant Center (les images de synthèse portent
« Retours 14 jours »), retour 30 jours ensuite. Changer JOURS, puis :
  python3 donnees/delai_retour.py     réécrit les fichiers locaux, les FAQ de collection et les alts
  git commit, python3 outils/upsert.py <fichiers listés>, python3 donnees/legal.py
legal.py et outils/verif_legal.py lisent JOURS ici.
"""
import json
import re
import sys
import time
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))

JOURS = 14

# Phrases de confort seulement : « quatorze (14) jours » et « 14 jours au plus » du texte légal ne matchent pas.
CONFORT = [re.compile(r"(?i)((?:retours?|rétractation)\s+(?:sous\s+)?)(\d+)(\s+jours)"),
           re.compile(r"(?i)(\b)(\d+)(\s+jours\s+pour\s+changer)")]
FICHIERS = [*sorted((ICI / "theme").glob("sections/*.liquid")), *sorted((ICI / "theme").glob("snippets/*.liquid")),
            *sorted((ICI / "theme").glob("templates/*.json")), ICI / "donnees" / "arborescence.py",
            ICI / "maquette-v2" / "cats_seo.py", ICI / "carrousel_peluches.py"]


def remplacer(texte, n):
    for rx in CONFORT:
        texte = rx.sub(lambda m: f"{m.group(1)}{n}{m.group(3)}", texte)
    return texte


def ecarts(texte, n):
    """Phrases de confort qui annoncent un autre délai que n."""
    return [m.group(0) for rx in CONFORT for m in rx.finditer(texte) if int(m.group(2)) != n]


def appliquer_local(n):
    modifies = []
    for f in FICHIERS:
        if f.exists():
            avant = f.read_text()
            apres = remplacer(avant, n)
            if apres != avant:
                f.write_text(apres)
                modifies.append(str(f.relative_to(ICI)))
    return modifies


def _pages(env, requete, chemin):
    cur = None
    from boutique import graphql
    while True:
        d = graphql(env, requete, {"c": cur})["data"][chemin]
        yield from d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            return
        cur = d["pageInfo"]["endCursor"]


def appliquer_boutique(env, n):
    from boutique import graphql, verifier_boutique
    verifier_boutique(env, "016bth-kb.myshopify.com")
    faq, alts = [], []
    for c in _pages(env, """query($c: String) { collections(first: 50, after: $c) { pageInfo { hasNextPage endCursor }
                         nodes { id metafield(namespace: "cal", key: "faq") { value } } } }""", "collections"):
        v = (c["metafield"] or {}).get("value")
        if v and ecarts(v, n):
            faq.append({"ownerId": c["id"], "namespace": "cal", "key": "faq", "type": "json", "value": remplacer(v, n), "_avant": v})
    for p in _pages(env, """query($c: String) { products(first: 50, after: $c) { pageInfo { hasNextPage endCursor }
                         nodes { media(first: 50) { nodes { id alt } } } } }""", "products"):
        for m in p["media"]["nodes"]:
            if m["alt"] and ecarts(m["alt"], n):
                alts.append({"id": m["id"], "alt": remplacer(m["alt"], n), "_avant": m["alt"]})
    sauvegarde = ICI / "backup-legal-2026-10-22" / f"delai-retour-{time.strftime('%Y%m%d-%H%M%S')}.json"
    sauvegarde.write_text(json.dumps({"faq": faq, "alts": alts}, ensure_ascii=False, indent=1))
    for i in range(0, len(faq), 25):
        r = graphql(env, "mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { userErrors { field message } } }",
                    {"m": [{k: v for k, v in x.items() if k != "_avant"} for x in faq[i:i + 25]]})
        if r.get("errors") or r["data"]["metafieldsSet"]["userErrors"]:
            raise RuntimeError(r)
    for i in range(0, len(alts), 20):
        r = graphql(env, "mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { userErrors { field message } } }",
                    {"f": [{"id": x["id"], "alt": x["alt"]} for x in alts[i:i + 20]]})
        if r.get("errors") or r["data"]["fileUpdate"]["userErrors"]:
            raise RuntimeError(r)
    return len(faq), len(alts)


if __name__ == "__main__":
    from boutique import charger_env
    print("fichiers locaux modifiés :", *appliquer_local(JOURS), sep="\n  ")
    print("FAQ de collection, alts :", appliquer_boutique(charger_env("~/.shopify-calinuage.env"), JOURS))
