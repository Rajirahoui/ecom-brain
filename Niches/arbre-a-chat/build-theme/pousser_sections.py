#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pousse des sections vers un theme, en refusant d'ecraser une modification tierce.

Cible le theme live par defaut. Pour viser un autre theme (un apercu, par exemple),
passer --theme <id numerique ou gid complet> ou poser la variable d'environnement
SHOPIFY_THEME_ID. Un theme different a son propre instantane .live/<id>/, pour
qu'un push sur l'apercu ne fasse jamais croire au live qu'il porte deja le patch,
et inversement.

Usage : python3 pousser_sections.py sections/ch-header.liquid [autres...]
        python3 pousser_sections.py --theme 199961215359 sections/ch-header.liquid
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

# Plus d'id de theme en dur : il devient faux a chaque publication, et un push
# sur un ancien theme ne rate pas, il ecrit dans le vide. Le defaut est le theme
# reellement MAIN, lu au moment du push (`theme_live()`).
RACINE = Path(__file__).parent
sys.path.insert(0, str(RACINE))
from garde_gmc import fichiers_interdits  # noqa: E402  refuse toute phrase retiree du site
LIMITE_FICHIERS = 20  # plafond de la requete LIRE (parametre first)


def theme_gid(brut):
    """Accepte un id numerique nu ou un gid deja complet."""
    return brut if brut.startswith("gid://") else f"gid://shopify/OnlineStoreTheme/{brut}"


def extraire_creer(argv):
    """Rend (creer, chemins) en retirant --creer de argv."""
    reste = [a for a in argv if a != "--creer"]
    return len(reste) != len(argv), reste


def theme_live():
    """L'id du theme MAIN, lu chez Shopify. Un id fige dans le fichier survit a
    la publication suivante et fait pousser dans un theme que plus personne ne
    sert : l'ecriture reussit, elle ne change rien de visible."""
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    print(f"theme live : {n['name']} ({n['id'].rsplit('/', 1)[-1]})")
    return n["id"]


def extraire_theme(argv):
    """Rend (theme_gid, chemins) en retirant --theme/--theme=<id> de argv.

    Priorite : --theme explicite > SHOPIFY_THEME_ID > theme MAIN lu en direct."""
    # Resolu en dernier : inutile d'appeler Shopify quand --theme est passe.
    brut = os.environ.get("SHOPIFY_THEME_ID")
    reste = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--theme" and i + 1 < len(argv):
            brut = argv[i + 1]; i += 2; continue
        if a.startswith("--theme="):
            brut = a.split("=", 1)[1]; i += 1; continue
        reste.append(a); i += 1
    return theme_gid(brut or theme_live()), reste


def gql(q, v=None):
    req = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


LIRE = '''query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f,first:20){
  nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }'''
POUSSER = '''mutation($id:ID!,$files:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$files){
    upsertedThemeFiles{ filename } userErrors{ filename code message } } }'''


def main(argv):
    creer, argv = extraire_creer(argv)
    forcer = "--forcer" in argv
    argv = [a for a in argv if a != "--forcer"]
    theme, chemins = extraire_theme(argv)
    if not chemins:
        print("Usage : python3 pousser_sections.py [--theme <id>] [--creer] <chemin> [<chemin>...]")
        return 1
    if len(chemins) > LIMITE_FICHIERS:
        print(f"ARRET : {len(chemins)} fichiers demandes, la requete de lecture "
              f"est plafonnee a {LIMITE_FICHIERS}. Scinder l'appel.")
        return 1

    reponse = gql(LIRE, {"id": theme, "f": chemins})
    live = {x["filename"]: x["body"]["content"]
            for x in reponse["data"]["theme"]["files"]["nodes"]}

    absents = [ch for ch in chemins if ch not in live]
    if absents and not creer:
        print("ARRET : fichier absent du theme cible, rien n'est cree ni pousse :", absents)
        print("Si la creation est voulue, la demander explicitement avec --creer.")
        return 1
    if absents:
        # La garde existe pour qu'une faute de frappe ne fabrique pas un fichier
        # fantome. Une premiere publication est legitime, mais elle se demande.
        print("CREATION demandee pour :", absents)

    # Un instantane par theme : le meme fichier vit potentiellement sur plusieurs
    # themes a la fois (live + un ou plusieurs apercus) avec un contenu different.
    # Un instantane partage aurait fait croire au live qu'il portait deja un patch
    # pousse seulement sur l'apercu, ou l'inverse.
    id_theme = theme.rsplit("/", 1)[-1]
    instantane = RACINE / ".live" / id_theme
    instantane.mkdir(parents=True, exist_ok=True)
    bloque = []
    for ch in chemins:
        garde = instantane / ch.replace("/", "__")
        if garde.exists() and garde.read_text(encoding="utf-8") != live[ch]:
            bloque.append(ch)
    if bloque:
        print("ARRET : le theme cible a change depuis la derniere lecture :", bloque)
        print("Relire le theme cible, refaire le patch dessus, puis repousser.")
        return 1

    nom = gql("query($id:ID!){ theme(id:$id){ name } }", {"id": theme})["data"]["theme"]["name"]
    interdits = fichiers_interdits(nom, [(ch, (RACINE / ch).read_text(encoding="utf-8")) for ch in chemins])
    if interdits and not forcer:
        print(f"ARRET : le theme {nom!r} est un theme GMC minimal, ces fichiers y remettraient "
              f"une phrase retiree du site : {interdits}. Relire garde_gmc.py, ou --forcer en connaissance de cause.")
        return 1

    files = [{"filename": ch, "body": {"type": "TEXT",
              "value": (RACINE / ch).read_text(encoding="utf-8")}} for ch in chemins]
    r = gql(POUSSER, {"id": theme, "files": files})["data"]["themeFilesUpsert"]
    if r["userErrors"]:
        print("ERREURS :", r["userErrors"])
        return 1
    confirmes = {x["filename"] for x in r["upsertedThemeFiles"]}
    for ch in chemins:
        if ch in confirmes:                 # l'instantane ne suit QUE ce qui est confirme pousse
            (instantane / ch.replace("/", "__")).write_text(
                (RACINE / ch).read_text(encoding="utf-8"), encoding="utf-8")
    non_confirmes = [ch for ch in chemins if ch not in confirmes]
    if non_confirmes:
        print("ATTENTION : accepte sans erreur mais non confirme, instantane inchange pour :", non_confirmes)
        return 1
    print(f"pousses sur {theme} :", [ch for ch in chemins if ch in confirmes])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
