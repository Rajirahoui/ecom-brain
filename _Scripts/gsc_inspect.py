#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inspection d'URL Search Console : verdict d'indexation et problemes de donnees structurees.

L'interface GSC envoie un e-mail « nouveaux problemes detectes » sans en donner le
libelle ; l'URL Inspection API le rend, avec la severite, URL par URL.

Prerequis : ADC gcloud (`gcloud auth application-default login`) dont le compte
figure sur la propriete, et le projet quota `rajiseo` (header x-goog-user-project).

Usage :
    python3 gsc_inspect.py sc-domain:chateliers.com https://chateliers.com/products/le-massif ...
    python3 gsc_inspect.py sc-domain:chateliers.com --sitemap https://chateliers.com/sitemap.xml [--filtre /products/]
    python3 gsc_inspect.py ... --json sortie.json

Quota : 2 000 inspections par jour et par propriete.
"""
import html
import json
import re
import subprocess
import sys
import time
import urllib.request

QUOTA_PROJECT = "rajiseo"
ENDPOINT = "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect"
UA = {"User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"}


def token():
    return subprocess.check_output(["gcloud", "auth", "application-default", "print-access-token"], text=True).strip()


def urls_du_sitemap(url, filtre=None):
    def locs(u):
        return [html.unescape(x) for x in re.findall(r"<loc>(.*?)</loc>", urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read().decode())]
    out = []
    for sm in locs(url):
        if sm.endswith(".xml") or "sitemap_" in sm:
            try:
                out += locs(sm)
            except Exception:
                pass
        else:
            out.append(sm)
    if filtre:
        out = [u for u in out if filtre in u]
    return out


def inspecter(site, url, tok):
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps({"inspectionUrl": url, "siteUrl": site, "languageCode": "fr"}).encode(),
        headers={"Authorization": f"Bearer {tok}", "x-goog-user-project": QUOTA_PROJECT, "Content-Type": "application/json"},
    )
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return {"erreur": e.code, "detail": e.read().decode()[:400]}


def resume(url, r):
    if "erreur" in r:
        return f"!! {url}\n     HTTP {r['erreur']} {r['detail']}"
    res = r.get("inspectionResult", {})
    idx = res.get("indexStatusResult", {})
    ligne = [f"{url}", f"     index : {idx.get('verdict')} | {idx.get('coverageState')} | robots {idx.get('robotsTxtState')} | indexing {idx.get('indexingState')} | dernier crawl {str(idx.get('lastCrawlTime'))[:10]}"]
    canon = idx.get("googleCanonical")
    if canon and canon != url:
        ligne.append(f"     canonique Google : {canon}")
    rr = res.get("richResultsResult")
    if rr:
        ligne.append(f"     rich results : {rr.get('verdict')}")
        for item in rr.get("detectedItems", []):
            for it in item.get("items", []):
                issues = it.get("issues", [])
                if not issues:
                    ligne.append(f"       {item.get('richResultType')} / {it.get('name')} : aucun probleme")
                for iss in issues:
                    ligne.append(f"       {item.get('richResultType')} / {it.get('name')} : [{iss.get('severity')}] {iss.get('issueMessage')}")
    else:
        ligne.append("     rich results : aucun element detecte")
    return "\n".join(ligne)


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    site = args[0]
    sortie = None
    filtre = None
    urls = []
    i = 1
    while i < len(args):
        a = args[i]
        if a == "--sitemap":
            urls += urls_du_sitemap(args[i + 1], None)
            i += 2
        elif a == "--filtre":
            filtre = args[i + 1]
            i += 2
        elif a == "--json":
            sortie = args[i + 1]
            i += 2
        else:
            urls.append(a)
            i += 1
    if filtre:
        urls = [u for u in urls if filtre in u]
    urls = list(dict.fromkeys(urls))
    tok = token()
    tout = {}
    print(f"{len(urls)} URL a inspecter sur {site}\n")
    for n, u in enumerate(urls, 1):
        r = inspecter(site, u, tok)
        tout[u] = r
        print(f"[{n}/{len(urls)}] " + resume(u, r))
        if "erreur" in r and r["erreur"] in (401, 403):
            print("\nAcces refuse : le compte ADC n'est pas sur la propriete. Arret.")
            break
        time.sleep(0.3)
    if sortie:
        json.dump(tout, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"\nJSON : {sortie}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
