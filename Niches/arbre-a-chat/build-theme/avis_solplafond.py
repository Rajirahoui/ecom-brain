#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la note et six avis fournisseur sur les trois fiches sol-plafond.

  python3 avis_solplafond.py             essai a blanc
  python3 avis_solplafond.py --recadrer  produit la photo a06 recadree
  python3 avis_solplafond.py --ecrire    televerse les photos puis pose les metachamps

Releve du 2026-09-29 sur l'annonce 1005009936581189, qui porte les trois
coloris : 42 notes (41 a cinq etoiles, une a quatre), 14 avis ecrits. Six sont
retenus, mot pour mot. Les huit autres sont ecartes pour une raison ecrite
ci-dessous, jamais coupes : un avis qui freine se remplace, il ne se tronque pas.

Les photos : trois cartes portent la photo de leur propre auteur. Les trois
autres recoivent la photo d'un autre acheteur du meme article, et aucune de ces
trois ne parle de « sa » photo. Le theme ecrit sous les cartes que le coloris
photographie n'est pas toujours celui vendu.
"""
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

RACINE = Path(__file__).parent
PHOTOS_DIR = RACINE.parent / "refs" / "solplafond-avis"
RELEVE = "avis/releve-solplafond-2026-09-29.json"
URLS = RACINE / "urls_avis_solplafond.json"

RELEVE_LE = "2026-09-29"
NOTE = 5.0
NOTES = 42
ECRITS = 14
VENTILATION = {"5": 41, "4": 1, "3": 0, "12": 0}

# texte exact du releve -> photo servie sur sa carte, dans l'ordre des cartes
# (les plus nettes d'abord, et les trois coloris dans les trois premieres).
CARTES = {
    "Facile et assez rapide à assembler. Je n'ai même pas fini, mon chaton était déjà accro 😸":
        "a07-p0.jpg",
    "L'aspect et la sensation sont d'une robustesse à toute épreuve. Mon chat l'adore aussi":
        "a06-p0-recadre.jpg",
    "Parfait 😉":
        "a12-p0.jpg",
    ("superbe article, robuste,mon chaton adore le dernier étage surtout le hamac et de plus "
     "ce fond bien dans le décor de la pièce"):
        "a03-p4.jpg",
    "J'ai adoré... c'est magnifique !!!":
        "a03-p3.jpg",
    "mon Felipe est super content":
        "a11-p0.jpg",
}
PHOTOS = list(CARTES.values())

# Les cartes qui portent la photo de leur propre auteur.
PROPRES = {
    "L'aspect et la sensation sont d'une robustesse à toute épreuve. Mon chat l'adore aussi":
        "a06-p0-recadre.jpg",
    "Parfait 😉": "a12-p0.jpg",
    "mon Felipe est super content": "a11-p0.jpg",
}

# 540 px utiles pour 560 demandes : l'ecart est de 4 %, et c'est la photo de
# l'auteur de la carte. On la garde plutot que de lui en preter une autre.
SOUS_LE_SEUIL = {"a11-p0.jpg"}

# a06 montre au fond des affiches a personnages dessines, dont une silhouette
# qui peut etre feminine. Elles occupent x >= 925 et y >= 1140. Recadree sur le
# chat, tete comprise, et le plateau : 855 x 1140 depuis (400, 0), en 3/4, le
# bas du cadre s'arretant juste au-dessus des affiches.
RECADRAGE = {"a06-p0.jpg": ("a06-p0-recadre.jpg", (400, 0, 1255, 1140))}

AVIS_ECARTES = {
    "avis 0 (PL)": "reserves (matiere qui se detache, arbre plus court qu'annonce) et livraison vers la Pologne",
    "avis 2 (FR)": "« merci pour le super prix » : le prix fournisseur, pas le notre",
    "avis 3 (FR)": "reserve sur les etiquettes de numerotation",
    "avis 4 (IT)": "reserve sur la longueur des supports de plafond",
    "avis 7 (ES)": "livraison vers l'Espagne, hors de notre marche",
    "avis 9 (UA)": "« il vacille un peu » et renvoi a la photo",
    "avis 10 (PL)": "traduction incomprehensible (« le manteau »)",
    "avis 13 (FR)": "un emoji seul, aucun texte",
}

ECARTEES = {
    "a02-p0.jpg": "pieces en vrac au deballage, 267 px utiles",
    "a02-p1.jpg": "visserie en sachet, 267 px utiles",
    "a03-p0.jpg": "une jambe de personne dans le coin bas gauche",
    "a03-p1.jpg": "carton ouvert, pas l'article monte",
    "a03-p2.jpg": "une tete et un bras de personne au premier plan",
    "a08-p0.jpg": "246 px utiles, sa carte recoit une autre photo",
    "a09-p0.jpg": "375 px utiles",
    "a09-p1.jpg": "un enfant dans le cadre",
    "a10-p0.jpg": "282 px utiles",
    "a00-p0.jpg": "540 px utiles, de l'avis 0 ecarte, six photos plus nettes suffisent",
    "a00-p1.jpg": "idem",
    "a00-p2.jpg": "idem",
    "a00-p3.jpg": "idem",
    "a00-p4.jpg": "idem",
    "a06-p0.jpg": "remplacee par sa version recadree (affiches a personnages au fond)",
    "a07-p1.jpg": "meme scene que a07-p0",
}

ALT = "Photo d'un acheteur du même article chez notre fournisseur"

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }"""
M_CIBLE = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""
M_CREER = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){
  files{ id fileStatus } userErrors{ message } } }"""
Q_FICHIERS = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage {
  id fileStatus image{ url } } } }"""


def taille(nom):
    r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(PHOTOS_DIR / nom)],
                       capture_output=True, text=True)
    w = h = 0
    for ligne in r.stdout.splitlines():
        if "pixelWidth" in ligne:
            w = int(ligne.split()[-1])
        if "pixelHeight" in ligne:
            h = int(ligne.split()[-1])
    return w, h


def utile(nom):
    """min(largeur, hauteur x 3/4) : la largeur servie dans le cadre 3/4 de la carte."""
    w, h = taille(nom)
    return min(w, h * 3 // 4)


def recadrer():
    from PIL import Image
    for src, (dst, boite) in RECADRAGE.items():
        Image.open(PHOTOS_DIR / src).crop(boite).save(PHOTOS_DIR / dst, "JPEG", quality=92)
        print(f"  {dst}  {taille(dst)}")


def releve():
    from avis_source import avis_utiles
    r = json.loads((RACINE / RELEVE).read_text(encoding="utf-8"))
    return {u["texte"]: u for u in avis_utiles(r)}


def charge(urls=None):
    table = urls if urls is not None else (
        json.loads(URLS.read_text(encoding="utf-8")) if URLS.exists() else {})
    par_texte = releve()
    cartes = []
    for texte, photo in CARTES.items():
        r = par_texte[texte]
        c = {"texte": texte, "pays": r["pays"], "date": r["date"],
             "etoiles": r["etoiles"], "traduit": r["traduit"]}
        if photo in table:
            c["photo"] = table[photo]
        cartes.append(c)
    return {"releve_le": RELEVE_LE, "ecrits": ECRITS, "ventilation": dict(VENTILATION),
            "avis": cartes, "photos": [table[p] for p in PHOTOS if p in table]}


def deposer(cible, chemin):
    """POST multipart vers la cible signee, comme `avis_televerser`."""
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


def televerser_photos():
    from shopify import gql
    table = json.loads(URLS.read_text(encoding="utf-8")) if URLS.exists() else {}
    a_faire = [n for n in PHOTOS if n not in table]
    ids = {}
    for nom in a_faire:
        w, _h = taille(nom)
        distant = f"ch-avis-solplafond-{Path(nom).stem}-{w}.jpg"
        r = gql(M_CIBLE, {"input": [{"filename": distant, "mimeType": "image/jpeg",
                                     "httpMethod": "POST", "resource": "FILE"}]})
        err = r["data"]["stagedUploadsCreate"]["userErrors"]
        if err:
            sys.exit(f"cible de {distant} : {err}")
        cible = r["data"]["stagedUploadsCreate"]["stagedTargets"][0]
        deposer(cible, PHOTOS_DIR / nom)
        r2 = gql(M_CREER, {"files": [{"originalSource": cible["resourceUrl"],
                                      "contentType": "IMAGE", "alt": ALT}]})
        err = r2["data"]["fileCreate"]["userErrors"]
        if err:
            sys.exit(f"{distant} : {err}")
        ids[nom] = r2["data"]["fileCreate"]["files"][0]["id"]
        print(f"  depose {distant}  utile={utile(nom)} px", flush=True)
    if ids:
        for _ in range(40):
            time.sleep(3)
            noeuds = {n["id"]: n for n in gql(Q_FICHIERS, {"ids": list(ids.values())})
                      ["data"]["nodes"] if n}
            if all(noeuds.get(i, {}).get("fileStatus") == "READY" for i in ids.values()):
                break
        else:
            sys.exit("des fichiers ne sont pas passes READY en 2 min")
        for nom, i in ids.items():
            table[nom] = noeuds[i]["image"]["url"]
        URLS.write_text(json.dumps(table, ensure_ascii=False, indent=1), encoding="utf-8")
    return table


def ecrire():
    from shopify import gql
    from fiches_solplafond import IDS
    table = televerser_photos()
    manquantes = [p for p in PHOTOS if p not in table]
    if manquantes:
        sys.exit(f"photos sans URL : {manquantes}")
    p = charge(table)
    lot = []
    for oid in IDS.values():
        lot += [
            {"ownerId": oid, "namespace": "fiche", "key": "note",
             "type": "number_decimal", "value": str(NOTE)},
            {"ownerId": oid, "namespace": "fiche", "key": "avis_n",
             "type": "number_integer", "value": str(NOTES)},
            {"ownerId": oid, "namespace": "fiche", "key": "avis",
             "type": "json", "value": json.dumps(p, ensure_ascii=False)},
        ]
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"avis : {r['userErrors']}")
    print(f"  {len(lot)} metachamps poses : {NOTE} sur {NOTES} notes, "
          f"{len(p['avis'])} cartes, {len(p['photos'])} photos")


def blanc():
    for texte, photo in CARTES.items():
        print(f"  {photo:22s} utile={utile(photo):5d}  {texte[:60]}")
    for nom, raison in AVIS_ECARTES.items():
        print(f"  ecarte  {nom}  {raison}")


if __name__ == "__main__":
    if "--recadrer" in sys.argv:
        recadrer()
    elif "--ecrire" in sys.argv:
        ecrire()
    else:
        blanc()
