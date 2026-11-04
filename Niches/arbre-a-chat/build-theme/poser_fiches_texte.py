#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ajoute les blocs manquants aux descriptions de fiche, sans toucher au thème.

Constat du 2026-11-04 : `sections/ch-fiche-produit.liquid` ne rend ni FAQ, ni bloc
colis, ni lien vers une fiche soeur. Seule `le-massif` a sa propre section qui les
porte en dur. Les 37 autres fiches reçoivent donc ces blocs dans leur description.

Source : `fiches_blocs.py`, un dict `BLOCS[handle] = html`. Le HTML est AJOUTE a la
fin de la description en ligne, jamais substitue : on relit d'abord, on concatene
ensuite. Idempotent : une fiche qui porte deja un h2 « Questions frequentes » est
sautee.

Usage : python3 poser_fiches_texte.py            (a blanc)
        python3 poser_fiches_texte.py --ecrire    (ecrit, puis relit chaque fiche)
        python3 poser_fiches_texte.py --retour    (retire les blocs ajoutes, par marqueur)
"""
import json
import os
import re
import sys
import urllib.request

MARQUEUR = "<!-- blocs 2026-11-04 -->"


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


def en_ligne():
    p = gql('{products(first:100,query:"status:active"){nodes{id handle descriptionHtml}}}')
    return {x["handle"]: x for x in p["products"]["nodes"]}


def mots(h):
    return len(re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", h or "")).split())


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from fiches_blocs import BLOCS
    ecrire = "--ecrire" in sys.argv
    retour = "--retour" in sys.argv
    fiches = en_ligne()
    inconnus = [h for h in BLOCS if h not in fiches]
    if inconnus:
        raise SystemExit(f"handles absents du catalogue actif : {inconnus}")
    seul = sys.argv[sys.argv.index("--seul") + 1] if "--seul" in sys.argv else None
    for handle, bloc in BLOCS.items():
        if seul and handle != seul:
            continue
        x = fiches[handle]
        avant = x["descriptionHtml"] or ""
        if retour:
            if MARQUEUR not in avant:
                print(f"{handle:46} rien a retirer")
                continue
            apres = avant.split(MARQUEUR)[0].rstrip()
        else:
            if MARQUEUR in avant:
                print(f"{handle:46} deja pose, saute")
                continue
            if re.search(r"(?is)<h2[^>]*>\s*questions? fr[eé]quentes?", avant):
                print(f"{handle:46} porte deja une FAQ, saute")
                continue
            apres = avant.rstrip() + "\n" + MARQUEUR + "\n" + bloc.strip()
        print(f"{handle:46} {mots(avant):4d} -> {mots(apres):4d} mots")
        if not (ecrire or retour):
            continue
        d = gql("mutation($p:ProductUpdateInput!){productUpdate(product:$p){product{id} userErrors{field message}}}",
                {"p": {"id": x["id"], "descriptionHtml": apres}})
        err = d["productUpdate"]["userErrors"]
        if err:
            raise SystemExit(f"{handle} : {err}")
        relu = gql("query($id:ID!){product(id:$id){descriptionHtml}}", {"id": x["id"]})
        servi = relu["product"]["descriptionHtml"] or ""
        if retour:
            assert MARQUEUR not in servi, f"{handle} : le marqueur est encore la apres --retour"
        else:
            assert MARQUEUR in servi, f"{handle} : marqueur absent apres ecriture"
            noyau = re.sub(r"\s+", " ", bloc.strip())[:60]
            assert re.sub(r"\s+", " ", servi)[-400:].find(noyau[:40]) >= 0 or noyau[:40] in re.sub(r"\s+", " ", servi), \
                f"{handle} : bloc absent de la description relue"
        print(f"{'':46} relu {mots(servi)} mots, marqueur controle")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
