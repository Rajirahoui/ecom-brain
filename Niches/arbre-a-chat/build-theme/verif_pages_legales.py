#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle live des pages legales et du JSON-LD, apres le push du 2026-09-09.

Quatre choses, telles que Google les voit :
  1. les pages encore en variables de gabarit portent `noindex, follow` ;
  2. les pages laissees dans l'index n'affichent aucune variable `{...}` ou `[...]` ;
  3. le JSON-LD Product du Massif pousse au moins deux images ;
  4. l'ItemList des collections ne contient que des URL, plus de Product imbrique.

Usage : python3 verif_pages_legales.py
"""
import html
import json
import re
import sys
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"}
BASE = "https://chateliers.com"
NOINDEX = [
    "/pages/contact", "/pages/cgv", "/pages/cgu", "/pages/mentions-legales", "/pages/livraison",
    "/pages/retours", "/policies/shipping-policy", "/policies/refund-policy",
    "/policies/terms-of-service", "/policies/legal-notice",
]
INDEX_PROPRES = [
    "/pages/confidentialite", "/pages/questions-frequentes", "/pages/guide-7-premiers-jours",
    "/policies/privacy-policy", "/pages/suivi-de-commande", "/pages/notre-histoire",
]
JETON = re.compile(r"\{[A-Z][A-Z0-9_]{2,}\}|\[[A-ZÀ-Ü][A-ZÀ-Ü _]{3,}\]")


def page(path):
    req = urllib.request.Request(BASE + path, headers=UA)
    h = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
    robots = re.search(r'<meta name="robots" content="([^"]+)"', h)
    texte = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    texte = html.unescape(re.sub(r"<[^>]+>", " ", texte))
    return h, (robots.group(1) if robots else None), sorted(set(JETON.findall(texte)))


def blocs(h):
    return [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]


def main():
    rate = 0
    for p in NOINDEX:
        _, robots, _ = page(p)
        ok = robots == "noindex, follow"
        rate += not ok
        print(f"  {'ok  ' if ok else 'RATE'} {p:<32} robots={robots}")
    for p in INDEX_PROPRES:
        _, robots, jetons = page(p)
        ok = robots == "index, follow" and not jetons
        rate += not ok
        print(f"  {'ok  ' if ok else 'RATE'} {p:<32} robots={robots} jetons={jetons}")
    h, _, _ = page("/products/le-massif")
    prod = [b for b in blocs(h) if b.get("@type") == "Product"][0]
    n_img = len(prod["image"]) if isinstance(prod["image"], list) else 1
    ok = n_img >= 2
    rate += not ok
    print(f"  {'ok  ' if ok else 'RATE'} le-massif : {n_img} images dans le JSON-LD")
    h, _, _ = page("/collections/griffoirs")
    items = [b for b in blocs(h) if b.get("@type") == "CollectionPage"][0]["mainEntity"]["itemListElement"]
    ok = all("url" in i and "item" not in i for i in items)
    rate += not ok
    print(f"  {'ok  ' if ok else 'RATE'} griffoirs : {len(items)} items, URL seule = {ok}")
    print(f"{'ECHEC' if rate else 'OK'} : {rate} controle(s) en echec")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
