#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Televerse les photos d'avis RETENUES dans les fichiers Shopify.

Prefixe `ch-avis-` sur chaque nom : les fichiers d'avis se retrouvent et se
suppriment en lot le jour ou les avis clients remplacent ceux du fournisseur.

Le televersement Shopify est en deux temps, et le second est asynchrone :
`stagedUploadsCreate` rend une cible signee, on y depose le binaire, `fileCreate`
enregistre, puis le fichier reste en `UPLOADED` un instant avant de passer
`READY` avec son url. On attend READY, sinon l'url est vide et le metachamp
porte une image morte.

Rejouable : ce qui est deja dans urls.json n'est pas retelever.

Le nom porte la largeur native de la photo, et les photos d'une fiche partent
de la plus large a la plus etroite. Deux raisons, aucune cosmetique :
  - `avis_metachamps.py` pose sur les avis affiches les PREMIERES urls de la
    fiche. Les ranger par largeur decroissante met donc les photos les plus
    nettes sur les trois cartes visibles, sans toucher a la revue a l'oeil :
    l'ordre change, l'ensemble retenu non.
  - la largeur dans le nom distingue un fichier refait d'un fichier deja en
    ligne. Le 18/09, les 91 photos ont ete reprises sans l'agrandissement de
    `sips -Z` ; a nom egal, Shopify aurait garde les anciennes et la page
    n'aurait rien change.

Usage : python3 avis_televerser.py            essai a blanc
        python3 avis_televerser.py --ecrire   televerse
        python3 avis_televerser.py --refaire --ecrire   retelverse TOUT
"""
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
PHOTOS = RACINE / "avis" / "photos"
RETENUES = PHOTOS / "retenues.json"
URLS = PHOTOS / "urls.json"
ALT = "Photo d'un acheteur du meme produit chez notre fournisseur"

CIBLE = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""
CREER = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){
  files{ id fileStatus } userErrors{ message } } }"""
LIRE = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage {
  id fileStatus image { url } } } }"""


def largeur(chemin):
    """Largeur en pixels, par sips. Redefinie ici plutot qu'importee :
    `avis_photos.py` se termine par `sys.exit(main())`, donc l'importer
    l'executerait."""
    r = subprocess.run(["sips", "-g", "pixelWidth", str(chemin)],
                       capture_output=True, text=True)
    for ligne in r.stdout.splitlines():
        if "pixelWidth" in ligne:
            return int(ligne.split()[-1])
    return 0


def definition_utile(chemin):
    """Largeur reellement servie une fois la photo posee dans le cadre 3/4 de
    la carte. Une photo paysage y perd ses cotes : c'est alors sa HAUTEUR qui
    plafonne la definition, pas sa largeur. Trier sur la largeur nue mettrait
    un 1000x783 devant un 750x1000, alors qu'il rend 587 px utiles contre 750.
    Sert au TRI seulement ; le nom du fichier porte toujours la largeur native.
    """
    r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(chemin)],
                       capture_output=True, text=True)
    w = h = 0
    for ligne in r.stdout.splitlines():
        if "pixelWidth" in ligne:
            w = int(ligne.split()[-1])
        if "pixelHeight" in ligne:
            h = int(ligne.split()[-1])
    return min(w, h * 3 // 4)


def deposer(cible, chemin):
    """POST multipart vers la cible signee, sans dependance externe."""
    limite = "----chateliers"
    corps = b""
    for p in cible["parameters"]:
        corps += (f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"'
                  f'\r\n\r\n{p["value"]}\r\n').encode()
    corps += (f'--{limite}\r\nContent-Disposition: form-data; name="file"; '
              f'filename="{chemin.name}"\r\nContent-Type: image/jpeg\r\n\r\n').encode()
    corps += chemin.read_bytes() + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(cible["url"], data=corps, headers={
        "Content-Type": f"multipart/form-data; boundary={limite}"})
    urllib.request.urlopen(req, timeout=120).read()


def main():
    ecrire = "--ecrire" in sys.argv
    refaire = "--refaire" in sys.argv
    retenues = {k: v for k, v in json.loads(RETENUES.read_text()).items()
                if not k.startswith("_")}
    # La plus nette d'abord dans le cadre de la carte, le nom en second pour que
    # deux photos de meme definition gardent un ordre stable d'un passage a
    # l'autre.
    retenues = {h: sorted(fs, key=lambda f: (-definition_utile(PHOTOS / h / f), f))
                for h, fs in retenues.items()}
    deja = {} if refaire else (json.loads(URLS.read_text()) if URLS.exists() else {})
    a_faire = [(h, f) for h, fs in retenues.items() for f in fs
               if f not in deja.get(h, {})]
    print(f"{len(a_faire)} photo(s) a televerser")
    for h, f in a_faire:
        print(f"  {h}/{f}")
    if not ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return 0
    # Pas de sortie anticipee quand il n'y a rien a televerser : RETIRER une
    # photo de la revue ne donne rien a televerser non plus, et c'est pourtant
    # le cas ou urls.json doit etre reecrit. Le 20/09, une photo montrant un
    # autre article est restee en ligne pour cette raison, alors qu'elle avait
    # bien ete sortie de retenues.json.
    ids = {}
    for h, f in a_faire:
        chemin = PHOTOS / h / f
        nom = f"ch-avis-{h}-{Path(f).stem}-{largeur(chemin)}.jpg"
        r = gql(CIBLE, {"input": [{"filename": nom, "mimeType": "image/jpeg",
                                   "httpMethod": "POST", "resource": "FILE"}]})
        err = r["data"]["stagedUploadsCreate"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET sur la cible de {nom} : {err}")
        cible = r["data"]["stagedUploadsCreate"]["stagedTargets"][0]
        deposer(cible, chemin)
        r2 = gql(CREER, {"files": [{"originalSource": cible["resourceUrl"],
                                    "contentType": "IMAGE", "alt": ALT}]})
        err = r2["data"]["fileCreate"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET sur {nom} : {err}")
        ids[(h, f)] = r2["data"]["fileCreate"]["files"][0]["id"]
        print(f"  depose {nom}", flush=True)

    # fileCreate rend le fichier en UPLOADED : son url n'existe qu'une fois READY.
    noeuds = {}
    for _ in range(40 if ids else 0):
        time.sleep(3)
        r = gql(LIRE, {"ids": list(ids.values())})
        noeuds = {n["id"]: n for n in r["data"]["nodes"] if n}
        restants = [i for i in ids.values()
                    if noeuds.get(i, {}).get("fileStatus") != "READY"]
        if not restants:
            break
        print(f"  {len(restants)} fichier(s) pas encore READY", flush=True)
    else:
        if ids:
            raise SystemExit("ARRET : des fichiers ne sont pas passes READY en 2 min")

    for (h, f), i in ids.items():
        deja.setdefault(h, {})[f] = noeuds[i]["image"]["url"]
    # urls.json doit etre le MIROIR de retenues.json, pas son historique :
    # `avis_metachamps.py` publie les urls de ce fichier, pas la liste des
    # retenues. Une photo sortie de la revue mais laissee ici continuerait donc
    # de s'afficher. On le reconstruit dans l'ordre des retenues, deja triees
    # de la plus large a la plus etroite.
    deja = {h: {f: deja[h][f] for f in fs if f in deja.get(h, {})}
            for h, fs in retenues.items()}
    URLS.write_text(json.dumps(deja, ensure_ascii=False, indent=1))
    total = sum(len(v) for v in deja.values())
    print(f"Ecrit : {URLS} ({total} url(s))")
    return 0


sys.exit(main())
