#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ajoute la collection sol-plafond au pied de page, qui est ecrit en dur dans le theme.

Constat du 2026-11-05, inspection d'URL Search Console : `/collections/arbre-a-chat-sol-plafond`
est « Google ne reconnait pas cette URL », dernier crawl jamais. Les sept autres collections sont
liees depuis `sections/ch-footer.liquid`, rendu sur toutes les pages ; elle non. Le menu
`footer-boutique` de l'admin ne sert a rien ici : le theme n'en lit aucun, les liens sont ecrits
a la main, en deux blocs (ordinateur puis mobile).

Ancre au format fixe le 03/09, comme « Griffoirs pour chat » et « Arbres a chat muraux ».

Usage : python3 footer_sol_plafond.py            (a blanc, montre le diff)
        python3 footer_sol_plafond.py --ecrire
        python3 footer_sol_plafond.py --retour
"""
import json
import os
import sys
import urllib.request

FICHIER = "sections/ch-footer.liquid"
APRES = '<a href="/collections/arbres-muraux" style="color: inherit;">Arbres à chat muraux</a>'
LIGNE = '<a href="/collections/arbre-a-chat-sol-plafond" style="color: inherit;">Arbres à chat sol-plafond</a>'


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


def theme_main():
    return gql("{themes(first:5,roles:[MAIN]){nodes{id name}}}")["themes"]["nodes"][0]


def lire(tid):
    d = gql("""query($id:ID!,$f:[String!]){theme(id:$id){files(first:3,filenames:$f){
             nodes{filename body{... on OnlineStoreThemeFileBodyText{content}}}}}}""",
            {"id": tid, "f": [FICHIER]})
    n = d["theme"]["files"]["nodes"]
    if not n:
        raise SystemExit(f"{FICHIER} absent du theme")
    return n[0]["body"]["content"]


def main():
    ecrire = "--ecrire" in sys.argv
    retour = "--retour" in sys.argv
    th = theme_main()
    print("theme MAIN :", th["name"])
    avant = lire(th["id"])

    if retour:
        if LIGNE not in avant:
            print("ligne absente, rien a retirer")
            return 0
        apres = avant.replace("\n" + LIGNE, "").replace(LIGNE, "")
        n = avant.count(LIGNE)
    else:
        if LIGNE in avant:
            print(f"deja presente {avant.count(LIGNE)} fois, rien a faire")
            return 0
        n = avant.count(APRES)
        if n != 2:
            raise SystemExit(f"ancre trouvee {n} fois, attendu 2 (bloc ordinateur et bloc mobile)")
        apres = avant.replace(APRES, APRES + "\n" + LIGNE)

    print(f"{'retrait' if retour else 'ajout'} de {n} occurrence(s)")
    print(f"  {LIGNE}")
    if not (ecrire or retour) or (retour and "--ecrire" not in sys.argv):
        print("a blanc : relancer avec --ecrire")
        return 0

    d = gql("""mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
             themeFilesUpsert(themeId:$id,files:$f){
               upsertedThemeFiles{filename} userErrors{filename message}}}""",
            {"id": th["id"], "f": [{"filename": FICHIER, "body": {"type": "TEXT", "value": apres}}]})
    err = d["themeFilesUpsert"]["userErrors"]
    if err:
        raise SystemExit(err)
    relu = lire(th["id"])
    attendu = 0 if retour else 2
    assert relu.count(LIGNE) == attendu, f"relu : {relu.count(LIGNE)} occurrence(s), attendu {attendu}"
    print(f"relu : {relu.count(LIGNE)} occurrence(s) dans {FICHIER}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
