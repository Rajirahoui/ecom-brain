#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Heberge le guide PDF dans Fichiers Shopify et pose son lien stable.

L'e-mail de confirmation pointe sur `https://chateliers.com/guide-pdf`, jamais
sur l'url du CDN : le jour ou le PDF est remplace, les e-mails deja partis
continuent de mener au bon fichier, et le gabarit de notification (modifiable
dans l'admin seulement) n'a pas a etre retouche.

Rejouable. Sans option, il ne depose rien si le fichier est deja en ligne et se
contente de verifier la redirection. `--remplacer` depose la copie locale et
repointe la redirection. L'ancien fichier reste en ligne, expres : la
redirection Shopify est une 301, que le navigateur d'une cliente garde en
cache. Le retirer lui servirait une page morte au deuxieme clic.

Le PDF vient de `guide_pdf.py`, qui le produit dans `assets/`.

Usage : python3 guide_heberger.py [--remplacer]
"""
import sys
import time
import urllib.request
from pathlib import Path

from shopify import gql

PDF = Path(__file__).resolve().parent.parent / "assets" / "guide-7-premiers-jours.pdf"
CHEMIN = "/guide-pdf"
LIEN = "https://chateliers.com" + CHEMIN

CHERCHER = """query($q:String!){ files(first:10, query:$q){ nodes{ __typename
  ... on GenericFile { id url fileStatus originalFileSize createdAt } } } }"""
CIBLE = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""
CREER = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){
  files{ id fileStatus } userErrors{ message } } }"""
LIRE = """query($id:ID!){ node(id:$id){ ... on GenericFile { id url fileStatus originalFileSize } } }"""
REDIRECTIONS = """query($q:String!){ urlRedirects(first:5, query:$q){ nodes{ id path target } } }"""
REDIRIGER = """mutation($r:UrlRedirectInput!){ urlRedirectCreate(urlRedirect:$r){
  urlRedirect{ id path target } userErrors{ message } } }"""
REPOINTER = """mutation($id:ID!,$r:UrlRedirectInput!){ urlRedirectUpdate(id:$id, urlRedirect:$r){
  urlRedirect{ id path target } userErrors{ message } } }"""


def arret(quoi, reponse):
    raise SystemExit(f"ARRET sur {quoi} : {reponse}")


def donnees(reponse, quoi):
    if reponse.get("errors"):
        arret(quoi, reponse["errors"])
    return reponse["data"]


def en_ligne():
    d = donnees(gql(CHERCHER, {"q": f"filename:{PDF.stem}*"}), "la recherche du fichier")
    # Apres un --remplacer il y en a plusieurs : le plus recent fait foi.
    return sorted((n for n in d["files"]["nodes"] if n.get("id")),
                  key=lambda n: n["createdAt"], reverse=True)


def deposer(cible):
    limite = "----chateliers"
    corps = b""
    for p in cible["parameters"]:
        corps += (f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"'
                  f'\r\n\r\n{p["value"]}\r\n').encode()
    corps += (f'--{limite}\r\nContent-Disposition: form-data; name="file"; '
              f'filename="{PDF.name}"\r\nContent-Type: application/pdf\r\n\r\n').encode()
    corps += PDF.read_bytes() + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(cible["url"], data=corps, headers={
        "Content-Type": f"multipart/form-data; boundary={limite}"})
    urllib.request.urlopen(req, timeout=120).read()


def televerser():
    d = donnees(gql(CIBLE, {"input": [{"filename": PDF.name, "mimeType": "application/pdf",
                                       "httpMethod": "POST", "resource": "FILE",
                                       "fileSize": str(PDF.stat().st_size)}]}), "la cible")
    if d["stagedUploadsCreate"]["userErrors"]:
        arret("la cible", d["stagedUploadsCreate"]["userErrors"])
    cible = d["stagedUploadsCreate"]["stagedTargets"][0]
    deposer(cible)
    d = donnees(gql(CREER, {"files": [{"originalSource": cible["resourceUrl"],
                                       "contentType": "FILE", "filename": PDF.name}]}), "fileCreate")
    if d["fileCreate"]["userErrors"]:
        arret("fileCreate", d["fileCreate"]["userErrors"])
    ident = d["fileCreate"]["files"][0]["id"]
    # fileCreate rend le fichier en UPLOADED : son url n'existe qu'une fois READY.
    for _ in range(40):
        time.sleep(3)
        n = donnees(gql(LIRE, {"id": ident}), "la relecture")["node"]
        if n and n["fileStatus"] == "READY" and n["url"]:
            return n
        if n and n["fileStatus"] == "FAILED":
            arret("le traitement du fichier", n)
    arret("le traitement du fichier", "pas READY en 2 min")


def rediriger(url):
    d = donnees(gql(REDIRECTIONS, {"q": f"path:{CHEMIN}"}), "la lecture des redirections")
    exact = [n for n in d["urlRedirects"]["nodes"] if n["path"] == CHEMIN]
    if exact and exact[0]["target"] == url:
        return "inchangee"
    if exact:
        r = donnees(gql(REPOINTER, {"id": exact[0]["id"], "r": {"path": CHEMIN, "target": url}}),
                    "urlRedirectUpdate")["urlRedirectUpdate"]
        etat = "repointee"
    else:
        r = donnees(gql(REDIRIGER, {"r": {"path": CHEMIN, "target": url}}),
                    "urlRedirectCreate")["urlRedirectCreate"]
        etat = "creee"
    if r["userErrors"]:
        arret("la redirection", r["userErrors"])
    return etat


def main():
    remplacer = "--remplacer" in sys.argv
    if not PDF.exists():
        raise SystemExit(f"Absent : {PDF}. Lancer guide_pdf.py d'abord.")
    anciens = en_ligne()
    if anciens and not remplacer:
        fichier = anciens[0]
        print(f"deja en ligne : {fichier['url']}")
    else:
        fichier = televerser()
        print(f"depose : {fichier['url']} ({int(fichier['originalFileSize']) / 1e6:.2f} Mo)")
    print(f"redirection {CHEMIN} : {rediriger(fichier['url'])}")
    if remplacer and anciens:
        print(f"ancien(s) fichier(s) laisse(s) en ligne : {len(anciens)}")
    print(f"lien stable : {LIEN}")


if __name__ == "__main__":
    main()
