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
import urllib.error
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"}
BASE = "https://chateliers.com"
# Vides depuis le 14/09 : les delais sont ecrits, donc les deux pages que GMC
# crawle sont sorties du noindex (voir `Audit GMC - 2026-09-14` paragraphe 7).
NOINDEX = []
INDEX_PROPRES = [
    "/pages/contact", "/pages/cgv", "/pages/cgu", "/pages/mentions-legales", "/pages/retours",
    "/pages/confidentialite", "/pages/questions-frequentes", "/pages/guide-7-premiers-jours",
    "/pages/suivi-de-commande", "/pages/notre-histoire",
    "/pages/livraison",
    "/policies/refund-policy", "/policies/terms-of-service", "/policies/legal-notice",
    "/policies/contact-information", "/policies/privacy-policy",
    "/policies/shipping-policy",
]
# Identite litterale (00_CERVEAU_MERE/01_Constantes_Operateur paragraphe 1) : les memes chaines,
# au caractere pres, partout ou une coordonnee apparait. Le pied de page en porte une copie sur
# chaque page ; les pages listees ici doivent en porter une seconde dans leur corps.
COORDONNEES = {
    "telephone": "+33 7 81 23 36 28",
    "adresse": "178 Chemin des Postes, 59120 Loos, France",
    "horaires": "du lundi au vendredi, de 9 h à 18 h (heure de Paris)",
    "siren": "SIREN : 109 561 860",
}
CORPS_AVEC_COORDONNEES = ["/pages/contact", "/pages/mentions-legales", "/pages/suivi-de-commande",
                          "/policies/contact-information", "/policies/legal-notice"]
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
    for p in CORPS_AVEC_COORDONNEES:
        h, _, _ = page(p)
        texte = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)))
        manques = [k for k, v in COORDONNEES.items() if texte.count(v) < 2]
        ok = not manques
        rate += not ok
        print(f"  {'ok  ' if ok else 'RATE'} {p:<32} coordonnees x2 (corps + pied) manques={manques}")
    h, _, _ = page("/")
    org = [b for b in blocs(h) if b.get("@type") == "Organization"][0]
    ok = org.get("telephone") == COORDONNEES["telephone"] and org.get("address", {}).get("streetAddress") == "178 Chemin des Postes" \
        and org.get("contactPoint", {}).get("hoursAvailable", {}).get("opens") == "09:00"
    rate += not ok
    print(f"  {'ok  ' if ok else 'RATE'} accueil : Organization telephone/adresse/horaires = {ok}")
    for p in ["/pages/informations-legales"]:
        try:
            page(p); ok = False
        except urllib.error.HTTPError as e:
            ok = e.code == 404
        rate += not ok
        print(f"  {'ok  ' if ok else 'RATE'} {p:<32} depublie (404) = {ok}")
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
