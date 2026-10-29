#!/usr/bin/env python3
"""Publie la passe SEO format Jotaro (plan du 28/10) : fiches, collections ou pages, derrière le gate.

  python3 outils/poser_seo.py fiches|collections|pages            a blanc : gate sur tout, rien n'est ecrit
  python3 outils/poser_seo.py fiches --ecrire [--seul h1,h2]      sauvegarde, ecrit, relit

Une seule faute de gate et rien n'est ecrit. Les fiches gardent statut et medias (relus apres).
"""
import json
import re
import sys
import time
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI / "donnees"))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import seo_jotaro as sj  # noqa: E402
from seo_jotaro_pages import PAGES  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
SAUVEGARDE = ICI / "backup-seo-2026-10-28"

LIRE_FICHE = """query($h: String!) { productByIdentifier(identifier: {handle: $h}) { id title status mediaCount { count }
  descriptionHtml seo { title description } metafields(first: 30, namespace: "cal") { nodes { key value } } } }"""
LIRE_COLL = """query($h: String!) { collectionByIdentifier(identifier: {handle: $h}) { id title productsCount { count }
  seo { title description } texte: metafield(namespace: "cal", key: "seo_texte") { value } } }"""
LIRE_PAGE = """query($h: String!) { pages(first: 1, query: $h) { nodes { id handle title
  t: metafield(namespace: "global", key: "title_tag") { value } d: metafield(namespace: "global", key: "description_tag") { value } } } }"""
MAJ_FICHE = """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { id } userErrors { field message } } }"""
MAJ_COLL = """mutation($c: CollectionInput!) { collectionUpdate(input: $c) { collection { id } userErrors { field message } } }"""
MFS = """mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { userErrors { field message } } }"""


def _ok(rep, quoi):
    corps = next(iter((rep.get("data") or {}).values()), None) if rep.get("data") else None
    if rep.get("errors") or not corps or corps.get("userErrors"):
        raise SystemExit(f"{quoi} : {rep.get('errors') or (corps or {}).get('userErrors')}")


def _source_fiche(p):
    """Tout ce que la fiche affirme deja : le gate refuse un chiffre qui n'y figure pas."""
    meta = " ".join(m["value"] for m in p["metafields"]["nodes"] if not m["value"].startswith(("gid:", "[\"gid")))
    return " ".join([p["title"], re.sub(r"<[^>]+>", " ", p["descriptionHtml"]), meta, p["seo"]["description"] or ""])


def _lire(env, quoi, handles, transport=None):
    out = {}
    for h in handles:
        if quoi == "fiches":
            out[h] = graphql(env, LIRE_FICHE, {"h": h}, transport=transport)["data"]["productByIdentifier"]
        elif quoi == "collections":
            out[h] = graphql(env, LIRE_COLL, {"h": h}, transport=transport)["data"]["collectionByIdentifier"]
        else:
            n = [x for x in graphql(env, LIRE_PAGE, {"h": f"handle:{h}"}, transport=transport)["data"]["pages"]["nodes"] if x["handle"] == h]
            out[h] = n[0] if n else None
    return out


def gate(quoi, donnees, avant):
    fautes, vues = {}, set()
    for h, d in donnees.items():
        a = avant[h]
        if not a:
            fautes[h] = ["introuvable sur la boutique"]
            continue
        d.setdefault("title", (a.get("seo") or {}).get("title") or (a.get("t") or {}).get("value"))
        f = sj.gate_meta(d["title"] or "", d["desc"])
        if quoi == "fiches":
            f += sj.gate_fiche(d["blocs"], _source_fiche(a), a["title"])
        elif quoi == "collections":
            f += sj.gate_collection(d["blocs"], vues, *d.get("bornes", (250, 600)))
        if f:
            fautes[h] = f
    return fautes


def ecrire(env, quoi, donnees, avant, transport=None):
    for h, d in donnees.items():
        a = avant[h]
        if quoi == "fiches":
            _ok(graphql(env, MAJ_FICHE, {"p": {"id": a["id"], "descriptionHtml": sj.html(d["blocs"]),
                                               "seo": {"title": d["title"], "description": d["desc"]}}}, transport=transport), h)
        elif quoi == "collections":
            _ok(graphql(env, MAJ_COLL, {"c": {"id": a["id"], "seo": {"title": d["title"], "description": d["desc"]}}}, transport=transport), h)
            m = [{"ownerId": a["id"], "namespace": "cal", "key": "seo_texte", "type": "rich_text_field", "value": sj.rich(d["blocs"])}]
            m += [{"ownerId": a["id"], "namespace": "cal", "key": k, "type": "single_line_text_field", "value": d[c]}
                  for c, k in (("h2", "seo_h2"), ("intro", "intro")) if d.get(c)]
            _ok(graphql(env, MFS, {"m": m}, transport=transport), h + " metachamps")
        else:
            _ok(graphql(env, MFS, {"m": [
                {"ownerId": a["id"], "namespace": "global", "key": "title_tag", "type": "single_line_text_field", "value": d["title"]},
                {"ownerId": a["id"], "namespace": "global", "key": "description_tag", "type": "multi_line_text_field", "value": d["desc"]}]},
                transport=transport), h)


def relire(quoi, donnees, avant, apres):
    for h, d in donnees.items():
        a, b = avant[h], apres[h]
        if quoi == "fiches":
            if (a["status"], a["mediaCount"]["count"]) != (b["status"], b["mediaCount"]["count"]):
                raise SystemExit(f"{h} : statut ou medias changes")
            if b["seo"] != {"title": d["title"], "description": d["desc"]} or "<h2>" not in b["descriptionHtml"]:
                raise SystemExit(f"{h} : relu different de l'ecrit")
        elif quoi == "collections":
            if b["seo"] != {"title": d["title"], "description": d["desc"]} or json.loads(b["texte"]["value"]) != json.loads(sj.rich(d["blocs"])):
                raise SystemExit(f"{h} : relu different de l'ecrit")
        elif (b["t"] or {}).get("value") != d["title"] or (b["d"] or {}).get("value") != d["desc"]:
            raise SystemExit(f"{h} : relu different de l'ecrit")


def main(argv, env=None, transport=None):
    quoi = argv[0]
    donnees = {"fiches": sj.FICHES, "collections": sj.COLLECTIONS, "pages": PAGES}[quoi]
    if "--seul" in argv:
        garder = argv[argv.index("--seul") + 1].split(",")
        donnees = {h: d for h, d in donnees.items() if h in garder}
    env = env or charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, BOUTIQUE, transport=transport)
    avant = _lire(env, quoi, donnees, transport)
    fautes = gate(quoi, donnees, avant)
    for h, f in fautes.items():
        print(f"FAUTE {h} : " + " | ".join(f))
    if fautes:
        raise SystemExit(f"{len(fautes)}/{len(donnees)} en faute, rien n'est ecrit")
    if "--ecrire" not in argv:
        print(f"{len(donnees)} {quoi} passent le gate, a blanc")
        return
    SAUVEGARDE.mkdir(exist_ok=True)
    (SAUVEGARDE / f"{quoi}-{time.strftime('%Y%m%d-%H%M%S')}.json").write_text(json.dumps(avant, ensure_ascii=False, indent=1))
    ecrire(env, quoi, donnees, avant, transport)
    relire(quoi, donnees, avant, _lire(env, quoi, donnees, transport))
    print(f"{len(donnees)} {quoi} ecrits et relus")


if __name__ == "__main__":
    main(sys.argv[1:])
