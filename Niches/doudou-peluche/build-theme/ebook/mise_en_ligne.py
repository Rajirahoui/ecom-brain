#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Met le guide en ligne : le PDF, son lien stable, la page, et l'image de la carte produit.

Quatre gestes, rejouables, dans cet ordre :
  1. depose le PDF et l'apercu dans Fichiers Shopify (rien si un fichier du meme nom est deja en
     ligne, sauf --remplacer). Le PDF porte un nom tire au hasard : il est reserve aux clientes
     (Raji, 03/11), et un fichier Shopify reste servi a qui connait son URL. Introuvable, pas
     protege : sans app, on ne sait pas faire mieux ;
  2. pointe le lien stable `diffusion.CHEMIN_PDF`, qui porte un jeton, sur le PDF. Seuls les deux
     e-mails de commande le citent. Il remplace `/guide-pdf`, devine en une seconde, que ce
     script supprime avec le PDF depose sous ce nom-la ;
  3. cree ou met a jour la page `/pages/guide-7-premiers-jours`, qui presente le guide sans le
     donner. Le noindex est pose dans le head par `snippets/cl-meta.liquid` ;
  4. depose `guide-couverture.png` dans les assets du theme MAIN : c'est l'image de la carte
     `cl-guide-offert`, qui ne doit pas afficher un carre vide le jour ou la fiche part.

L'ancien PDF reste en ligne apres un --remplacer, expres : la redirection Shopify est une 301 que
le navigateur d'une cliente garde en cache.

Usage : python3 ebook/mise_en_ligne.py [--remplacer]
"""
import sys
import time
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(ICI))

from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import diffusion  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
PDF = RACINE / "assets" / "guide-7-premiers-jours.pdf"
NOM_DISTANT_PDF = "guide-7-premiers-jours-e397518fac9b08f7.pdf"   # jamais le nom local, trop devinable
APERCU = RACINE / "theme" / "assets" / "guide-apercu.png"
COUVERTURE = RACINE / "theme" / "assets" / "guide-couverture.png"
THEME_ID = (RACINE / "theme" / ".theme_id").read_text().strip()

CHEMIN_PDF = diffusion.CHEMIN_PDF
ANCIEN_CHEMIN = "/guide-pdf"                       # public pendant 40 minutes le 03/11, supprime
ANCIEN_PDF = "guide-7-premiers-jours.pdf"          # depose sous ce nom le meme jour, supprime
HANDLE = "guide-7-premiers-jours"
TITRE = "Les 7 premiers jours"

CHERCHER = """query($q:String!){ files(first:20, query:$q, sortKey:CREATED_AT, reverse:true){ nodes{
  __typename
  ... on GenericFile { id url fileStatus createdAt }
  ... on MediaImage { id fileStatus createdAt image { url } } } } }"""
CIBLE = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""
CREER = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){
  files{ __typename ... on GenericFile { id fileStatus } ... on MediaImage { id fileStatus } }
  userErrors{ message } } }"""
LIRE = """query($id:ID!){ node(id:$id){ __typename
  ... on GenericFile { id url fileStatus }
  ... on MediaImage { id fileStatus image { url } } } }"""
REDIRECTIONS = """query($q:String!){ urlRedirects(first:5, query:$q){ nodes{ id path target } } }"""
REDIRIGER = """mutation($r:UrlRedirectInput!){ urlRedirectCreate(urlRedirect:$r){
  urlRedirect{ id path target } userErrors{ message } } }"""
REPOINTER = """mutation($id:ID!,$r:UrlRedirectInput!){ urlRedirectUpdate(id:$id, urlRedirect:$r){
  urlRedirect{ id path target } userErrors{ message } } }"""
FICHIER_SUPPR = """mutation($ids:[ID!]!){ fileDelete(fileIds:$ids){ deletedFileIds userErrors{ message } } }"""
REDIR_SUPPR = """mutation($id:ID!){ urlRedirectDelete(id:$id){ deletedUrlRedirectId userErrors{ message } } }"""
PAGES = """query($q:String!){ pages(first:5, query:$q){ nodes{ id handle title isPublished } } }"""
PAGE_CREER = """mutation($page:PageCreateInput!){ pageCreate(page:$page){
  page{ id handle } userErrors{ field message } } }"""
PAGE_MAJ = """mutation($id:ID!,$page:PageUpdateInput!){ pageUpdate(id:$id, page:$page){
  page{ id handle } userErrors{ field message } } }"""
ASSET = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }"""
ASSET_LIRE = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:5, filenames:$f){ nodes{ filename size } } } }"""


def arret(quoi, detail):
    raise SystemExit(f"ARRET sur {quoi} : {detail}")


def donnees(reponse, quoi):
    if reponse.get("errors"):
        arret(quoi, reponse["errors"])
    return reponse["data"]


def erreurs(bloc, quoi):
    if bloc.get("userErrors"):
        arret(quoi, bloc["userErrors"])
    return bloc


def url_du_noeud(noeud):
    return noeud.get("url") or (noeud.get("image") or {}).get("url")


def deja_en_ligne(env, fichier):
    d = donnees(graphql(env, CHERCHER, {"q": f"filename:{fichier.stem}*"}), f"la recherche de {fichier.name}")
    for n in d["files"]["nodes"]:
        if n.get("id") and url_du_noeud(n):
            return n
    return None


def deposer(cible, fichier, mime, nom):
    """POST multipart vers la cible signee. urllib ne sait pas le faire tout seul."""
    limite = "----calinuage"
    corps = b""
    for p in cible["parameters"]:
        corps += (f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"'
                  f'\r\n\r\n{p["value"]}\r\n').encode()
    corps += (f'--{limite}\r\nContent-Disposition: form-data; name="file"; '
              f'filename="{nom}"\r\nContent-Type: {mime}\r\n\r\n').encode()
    corps += fichier.read_bytes() + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(cible["url"], data=corps, headers={
        "Content-Type": f"multipart/form-data; boundary={limite}"})
    with urllib.request.urlopen(req, timeout=180) as r:
        if r.status not in (200, 201, 204):
            arret(f"le depot de {fichier.name}", r.status)


def televerser(env, fichier, resource, mime, alt=None, nom=None):
    """Depose le fichier et attend qu'il soit READY : son URL n'existe pas avant."""
    nom = nom or fichier.name
    d = donnees(graphql(env, CIBLE, {"input": [{
        "resource": resource, "filename": nom, "mimeType": mime,
        "httpMethod": "POST", "fileSize": str(fichier.stat().st_size)}]}), "la cible de depot")
    cible = erreurs(d["stagedUploadsCreate"], "la cible de depot")["stagedTargets"][0]
    deposer(cible, fichier, mime, nom)
    entree = {"originalSource": cible["resourceUrl"], "contentType": resource, "filename": nom}
    if alt:
        entree["alt"] = alt
    d = donnees(graphql(env, CREER, {"files": [entree]}), f"la creation de {fichier.name}")
    noeud = erreurs(d["fileCreate"], f"la creation de {fichier.name}")["files"][0]
    for _ in range(40):
        n = donnees(graphql(env, LIRE, {"id": noeud["id"]}), "la lecture du fichier")["node"]
        if n["fileStatus"] == "READY" and url_du_noeud(n):
            return url_du_noeud(n)
        if n["fileStatus"] == "FAILED":
            arret(f"le traitement de {fichier.name}", n)
        time.sleep(3)
    arret(f"l'attente de {fichier.name}", "toujours pas READY apres deux minutes")


def fichier(env, chemin, resource, mime, remplacer, alt=None, nom=None):
    if not chemin.exists():
        arret("les fichiers locaux", f"{chemin} est absent")
    existant = None if remplacer else deja_en_ligne(env, Path(nom or chemin.name))
    if existant:
        print(f"deja en ligne  {nom or chemin.name}")
        return url_du_noeud(existant)
    url = televerser(env, chemin, resource, mime, alt, nom)
    print(f"depose         {nom or chemin.name}")
    return url


def retirer_public(env):
    """Le PDF et le lien courts, exposes publiquement le 03/11 : on les retire."""
    d = donnees(graphql(env, REDIRECTIONS, {"q": f"path:{ANCIEN_CHEMIN}"}), "la lecture des redirections")
    vieilles = [n["id"] for n in d["urlRedirects"]["nodes"] if n["path"] == ANCIEN_CHEMIN]
    for rid in vieilles:
        erreurs(donnees(graphql(env, REDIR_SUPPR, {"id": rid}), "la suppression du lien public")
                ["urlRedirectDelete"], "la suppression du lien public")
        print(f"supprime       {ANCIEN_CHEMIN}")
    d = donnees(graphql(env, CHERCHER, {"q": f"filename:{Path(ANCIEN_PDF).stem}"}), "la recherche du vieux PDF")
    vieux = [n["id"] for n in d["files"]["nodes"]
             if n.get("id") and (url_du_noeud(n) or "").split("/")[-1].split("?")[0] == ANCIEN_PDF]
    if vieux:
        erreurs(donnees(graphql(env, FICHIER_SUPPR, {"ids": vieux}), "la suppression du vieux PDF")["fileDelete"],
                "la suppression du vieux PDF")
        print(f"supprime       {ANCIEN_PDF}")


def redirection(env, cible):
    d = donnees(graphql(env, REDIRECTIONS, {"q": f"path:{CHEMIN_PDF}"}), "la lecture des redirections")
    for n in d["urlRedirects"]["nodes"]:
        if n["path"] == CHEMIN_PDF:
            if n["target"] == cible:
                print(f"deja pointee   {CHEMIN_PDF}")
                return
            d = donnees(graphql(env, REPOINTER, {"id": n["id"], "r": {"path": CHEMIN_PDF, "target": cible}}),
                        "le repointage")
            erreurs(d["urlRedirectUpdate"], "le repointage")
            print(f"repointee      {CHEMIN_PDF}")
            return
    d = donnees(graphql(env, REDIRIGER, {"r": {"path": CHEMIN_PDF, "target": cible}}), "la redirection")
    erreurs(d["urlRedirectCreate"], "la redirection")
    print(f"creee          {CHEMIN_PDF}")


def page(env, url_apercu):
    corps = diffusion.page_html(url_apercu)
    d = donnees(graphql(env, PAGES, {"q": f"handle:{HANDLE}"}), "la lecture des pages")
    for n in d["pages"]["nodes"]:
        if n["handle"] == HANDLE:
            r = donnees(graphql(env, PAGE_MAJ, {"id": n["id"], "page": {
                "title": TITRE, "body": corps, "isPublished": True}}), "la page")
            erreurs(r["pageUpdate"], "la page")
            print(f"mise a jour    /pages/{HANDLE}")
            return
    r = donnees(graphql(env, PAGE_CREER, {"page": {
        "title": TITRE, "handle": HANDLE, "body": corps, "isPublished": True}}), "la page")
    erreurs(r["pageCreate"], "la page")
    print(f"creee          /pages/{HANDLE}")


def asset_couverture(env, remplacer):
    """L'image de la carte produit. upsert.py ne pousse que du texte, le binaire passe en base64."""
    import base64
    gid = f"gid://shopify/OnlineStoreTheme/{THEME_ID}"
    nom = f"assets/{COUVERTURE.name}"
    d = donnees(graphql(env, ASSET_LIRE, {"id": gid, "f": [nom]}), "la lecture du theme")
    present = d["theme"]["files"]["nodes"]
    if present and not remplacer:
        print(f"deja en ligne  {nom} ({present[0]['size']} octets)")
        return
    d = donnees(graphql(env, ASSET, {"id": gid, "f": [{"filename": nom, "body": {
        "type": "BASE64", "value": base64.b64encode(COUVERTURE.read_bytes()).decode()}}]}), "le depot de l'image")
    erreurs(d["themeFilesUpsert"], "le depot de l'image")
    print(f"depose         {nom}")


def main(args):
    remplacer = "--remplacer" in args
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, BOUTIQUE)
    retirer_public(env)
    url_pdf = fichier(env, PDF, "FILE", "application/pdf", remplacer, nom=NOM_DISTANT_PDF)
    url_apercu = fichier(env, APERCU, "IMAGE", "image/png", remplacer,
                         alt="Deux pages du guide Les 7 premiers jours")
    redirection(env, url_pdf)
    page(env, url_apercu)
    asset_couverture(env, remplacer)
    print()
    print("PDF    ", url_pdf)
    print("apercu ", url_apercu)
    print("page    https://calinuage.com/pages/" + HANDLE)
    print("lien des e-mails, a ne pas publier :", diffusion.LIEN_PDF)
    print()
    print("Reste a coller a la main, admin > Parametres > Notifications :")
    for nom in diffusion.GABARITS:
        print(f"  ebook/sortie/bloc-email-{nom}.liquid  ->  {diffusion.ou_coller(nom)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
