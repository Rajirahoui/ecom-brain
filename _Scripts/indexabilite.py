#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ce qu'une boutique Shopify offre a l'index, vu depuis l'Admin API.

Repond a « qu'est-ce qui ne peut pas etre indexe, et pourquoi », sans Search Console :
  - produit ACTIVE mais hors canal Boutique en ligne : `onlineStoreUrl` nul, la page rend 404 ;
  - produit ACTIVE sans title SEO ou sans meta description : Google ecrit a notre place ;
  - collection publiee et vide, ou non publiee mais liee ;
  - page et article non publies, ou programmes dans le futur ;
  - ecart entre le catalogue et le sitemap.

Limite a connaitre : cet audit lit l'Admin API, pas le Liquid. Il ne voit donc pas
les regles `noindex` du theme, et il signale comme defaut ce que le theme a deja
traite. Verifie, au 2026-11-05 : chateliers met `noindex, follow` sur
`/collections/frontpage`, `/blogs/actualites` et `/pages/informations-legales`
(`snippets/ch-schema.liquid`) ; calinuage le met sur toute collection a zero produit
et sur `/pages/guide-7-premiers-jours` (`snippets/cl-meta.liquid`). Avant de corriger
un defaut rendu ici, chercher le motif dans le theme servi.

Prerequis : ~/.shopify-<niche>.env charge dans l'environnement (shopify_token.sh <niche>).

Usage : python3 _Scripts/indexabilite.py            (la boutique du .env charge)
        python3 _Scripts/indexabilite.py --json s.json
"""
import json
import os
import re
import sys
import urllib.request

API = "2025-07"


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/{API}/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


def pages(q, chemin, **v):
    """Toutes les pages d'une connexion GraphQL."""
    out, curseur = [], None
    while True:
        d = gql(q, dict(v, a=curseur))
        for k in chemin:
            d = d[k]
        out += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            return out
        curseur = d["pageInfo"]["endCursor"]


def sitemap_urls(domaine):
    ua = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"}
    def get(u):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=ua), timeout=30) as f:
                return f.read().decode("utf-8", "replace")
        except Exception as e:
            print(f"  sitemap {u} : {e}", file=sys.stderr)
            return ""
    idx = get(f"https://{domaine}/sitemap.xml")
    out = []
    for sm in re.findall(r"<loc>([^<]*sitemap_[^<]*)</loc>", idx):
        if "agentic" in sm:
            continue
        out += re.findall(r"<loc>([^<]+)</loc>", get(sm.replace("&amp;", "&")))
    return out


Q_PROD = """query($a:String){products(first:250,after:$a){nodes{
  handle status onlineStoreUrl publishedAt
  seo{title description} } pageInfo{hasNextPage endCursor}}}"""
Q_COL = """query($a:String){collections(first:250,after:$a){nodes{
  handle productsCount{count} seo{title description}
  publications:resourcePublicationsV2(first:5){nodes{isPublished publication{name}}}
  } pageInfo{hasNextPage endCursor}}}"""
Q_PAGE = """query($a:String){pages(first:250,after:$a){nodes{handle isPublished publishedAt
  } pageInfo{hasNextPage endCursor}}}"""
Q_ART = """query($a:String){articles(first:250,after:$a){nodes{handle isPublished publishedAt
  } pageInfo{hasNextPage endCursor}}}"""


def main():
    shop = os.environ["SHOPIFY_SHOP"]
    boutique = gql("{shop{primaryDomain{host}}}")["shop"]["primaryDomain"]["host"]
    prods = pages(Q_PROD, ["products"])
    cols = pages(Q_COL, ["collections"])
    pgs = pages(Q_PAGE, ["pages"])
    arts = pages(Q_ART, ["articles"])
    print(f"{boutique} ({shop}) : {len(prods)} produits, {len(cols)} collections, "
          f"{len(pgs)} pages, {len(arts)} articles")

    actifs = [p for p in prods if p["status"] == "ACTIVE"]
    fails = []
    for p in actifs:
        if not p["onlineStoreUrl"]:
            fails.append(("produit hors canal (404 servi)", p["handle"]))
        if not (p["seo"]["title"] or "").strip():
            fails.append(("produit sans title SEO", p["handle"]))
        if not (p["seo"]["description"] or "").strip():
            fails.append(("produit sans meta description", p["handle"]))
    for c in cols:
        pub = {n["publication"]["name"]: n["isPublished"] for n in c["publications"]["nodes"]}
        en_ligne = pub.get("Online Store", pub.get("Boutique en ligne", False))
        vide = c["productsCount"]["count"] == 0
        if en_ligne and vide:
            fails.append(("collection publiee et vide (voir si le theme la noindex deja)",
                          c["handle"]))
        if not en_ligne and not vide:
            # une collection vide hors canal est un choix ; une collection remplie hors canal est un oubli
            fails.append(("collection remplie mais hors canal", c["handle"]))
        if not en_ligne:
            continue          # hors canal : son SEO ne sert a rien tant qu'elle n'est pas servie
        if not (c["seo"]["title"] or "").strip():
            fails.append(("collection sans title SEO", c["handle"]))
        if not (c["seo"]["description"] or "").strip():
            fails.append(("collection sans meta description", c["handle"]))
    for p in pgs:
        if not p["isPublished"]:
            fails.append(("page non publiee", p["handle"]))
    # une page ou un article programme n'est pas un defaut, mais son lien est un 404 jusqu'a sa bascule
    import datetime as _dt
    maintenant = _dt.datetime.now(_dt.timezone.utc)
    for a in arts:
        if a["isPublished"]:
            continue
        quand = a.get("publishedAt")
        if quand and _dt.datetime.fromisoformat(quand.replace("Z", "+00:00")) > maintenant:
            continue          # programme : normal, pas un defaut
        fails.append(("article en brouillon, sans date de publication" if not quand
                      else "article a date passee mais non publie", a["handle"]))

    urls = sitemap_urls(boutique)
    au_sitemap = {u.rsplit("/", 1)[-1].split("?")[0] for u in urls}
    for p in actifs:
        if p["onlineStoreUrl"] and p["handle"] not in au_sitemap:
            fails.append(("produit actif absent du sitemap", p["handle"]))
    print(f"sitemap : {len(urls)} URL")

    par_motif = {}
    for motif, h in fails:
        par_motif.setdefault(motif, []).append(h)
    if not fails:
        print("aucun defaut d'indexabilite")
    for motif, hs in sorted(par_motif.items(), key=lambda kv: -len(kv[1])):
        print(f"\n{len(hs):3d} x {motif}")
        for h in sorted(hs)[:40]:
            print(f"      {h}")
        if len(hs) > 40:
            print(f"      ... et {len(hs) - 40} de plus")
    if "--json" in sys.argv:
        json.dump({"boutique": boutique, "defauts": fails, "sitemap": urls},
                  open(sys.argv[sys.argv.index("--json") + 1], "w"), ensure_ascii=False, indent=1)
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
