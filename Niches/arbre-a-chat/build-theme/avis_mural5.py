#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la note et l'avis fournisseur sur les deux fiches du mural 5 pieces.

  python3 avis_mural5.py             essai a blanc, montre ce qui sera pose
  python3 avis_mural5.py --ecrire    televerse la photo puis pose les metachamps

Deux notes chez le fournisseur, relevees le 2026-09-27, toutes les deux a cinq
etoiles et toutes les deux laissees sur le coloris noir. Une seule porte un
texte : l'autre compte dans les deux notes et ne remplit pas de carte.

Le texte ne parle que du montage et du type de mur, jamais du coloris : il vaut
pour les deux fiches, et il est repris MOT POUR MOT, forme masquee d'origine
comprise. Le reformuler serait de la fabrication.

La photo retenue montre le meuble noir. Elle va quand meme sur les deux fiches :
`snippets/ch-avis.liquid` rend deja, sous les cartes, la ligne « Photos prises
par des acheteurs du meme article chez notre fournisseur. Le coloris
photographie n'est pas toujours celui vendu sur cette page. »
"""
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
import fiches_mural5  # noqa: E402

RACINE = Path(__file__).parent
PHOTOS = RACINE.parent / "refs" / "chat-m4-mural5" / "avis"
URLS = RACINE / "urls_avis_mural5.json"

RELEVE_LE = "2026-09-27"
NOTE = 5.0
NOTES = 2                 # « 2 Avis » affiche par le fournisseur
VENTILATION = {"5": 2}

AVIS_ECRIT = {
    "texte": ("Très amusant à assembler. Il faut réfléchir à la question de savoir si "
              "l'installation se fera sur un mur en ciment ou en plaques de plâtre. Mais dans "
              "l'ensemble, c'est très bien. J'ai adoré."),
    "date": "26 août 2026",
    "etoiles": 5,
    "traduit": True,
}

# La regle du vault est `avis_televerser.definition_utile` : min(largeur,
# hauteur * 3/4), la largeur reellement servie une fois la photo posee dans le
# cadre 3/4 de la carte. La carte fait 296 px de large en desktop.
PHOTOS_RETENUES = ["avis1.jpg"]
PHOTOS_ECARTEES = {
    "avis2.jpg": ("720x360 ne rend que 270 px utiles dans le cadre 3/4, sous les 296 px de la "
                  "carte. C'est en plus une photo sombre d'une fenetre avec une peluche, ou le "
                  "produit se devine a peine."),
}

ALT = "Photo d'un acheteur du meme produit chez notre fournisseur"

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }"""

M_CIBLE = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""

M_CREER = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){
  files{ id fileStatus } userErrors{ message } } }"""

Q_FICHIERS = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage {
  id fileStatus image{ url } } } }"""


def taille(nom):
    r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(PHOTOS / nom)],
                       capture_output=True, text=True)
    w = h = 0
    for ligne in r.stdout.splitlines():
        if "pixelWidth" in ligne:
            w = int(ligne.split()[-1])
        if "pixelHeight" in ligne:
            h = int(ligne.split()[-1])
    return w, h


def urls_photos():
    return json.loads(URLS.read_text(encoding="utf-8")) if URLS.exists() else {}


def charge(cle):
    """La charge `fiche.avis` d'une fiche. Identique des deux cotes par decision.

    Le coloris ne change ni la note, ni le compte, ni le texte : les deux notes
    portent sur la meme reference AMT0379.
    """
    table = urls_photos()
    photos = [table[n] for n in PHOTOS_RETENUES if n in table]
    avis = dict(AVIS_ECRIT)
    if photos:
        avis["photo"] = photos[0]
    return {
        "releve_le": RELEVE_LE,
        "ecrits": 1,
        "ventilation": dict(VENTILATION),
        "avis": [avis],
        "photos": photos,
    }


def deposer(cible, chemin):
    """POST multipart vers la cible signee. Recopie de `avis_televerser`, comme
    ce fichier recopie deja `largeur` : l'importer executerait son main."""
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
    """Depose les photos d'avis dans Files.

    `televerser_images.televerser` n'est PAS la bonne porte : elle n'accepte que
    du .webp (sa spec 9), regle faite pour les images de section. Une photo
    d'acheteur reste un JPEG tel qu'il a ete pris, et passe par la meme chaine
    que `avis_televerser` : cible signee, depot, fileCreate, puis attente du
    statut READY, l'url n'existant pas avant.
    """
    table = urls_photos()
    a_faire = [n for n in PHOTOS_RETENUES if n not in table]
    if not a_faire:
        print("  toutes les photos sont deja en ligne")
        return table

    ids = {}
    for nom in a_faire:
        chemin = PHOTOS / nom
        w, h = taille(nom)
        distant = f"ch-avis-mural5-{Path(nom).stem}-{w}.jpg"
        r = gql(M_CIBLE, {"input": [{"filename": distant, "mimeType": "image/jpeg",
                                     "httpMethod": "POST", "resource": "FILE"}]})
        err = r["data"]["stagedUploadsCreate"]["userErrors"]
        if err:
            sys.exit(f"cible de {distant} : {err}")
        cible = r["data"]["stagedUploadsCreate"]["stagedTargets"][0]
        deposer(cible, chemin)
        r2 = gql(M_CREER, {"files": [{"originalSource": cible["resourceUrl"],
                                      "contentType": "IMAGE", "alt": ALT}]})
        err = r2["data"]["fileCreate"]["userErrors"]
        if err:
            sys.exit(f"{distant} : {err}")
        ids[nom] = r2["data"]["fileCreate"]["files"][0]["id"]
        print(f"  depose {distant}  {w}x{h}  utile={min(w, h * 3 // 4)} px", flush=True)

    noeuds = {}
    for _ in range(40):
        time.sleep(3)
        r = gql(Q_FICHIERS, {"ids": list(ids.values())})
        noeuds = {n["id"]: n for n in r["data"]["nodes"] if n}
        if all(noeuds.get(i, {}).get("fileStatus") == "READY" for i in ids.values()):
            break
        print("  pas encore READY", flush=True)
    else:
        sys.exit("des fichiers ne sont pas passes READY en 2 min")

    for nom, i in ids.items():
        table[nom] = noeuds[i]["image"]["url"]
    URLS.write_text(json.dumps(table, ensure_ascii=False, indent=1), encoding="utf-8")
    return table


def ecrire():
    televerser_photos()
    ids = fiches_mural5.ids_par_handle()
    manquants = [c for c in ("clair", "noir") if c not in ids]
    if manquants:
        sys.exit(f"fiche absente : {manquants}. Les ecrire avant les avis.")
    lot = []
    for cle, oid in ids.items():
        p = charge(cle)
        lot += [
            {"ownerId": oid, "namespace": "fiche", "key": "note",
             "type": "number_decimal", "value": str(NOTE)},
            {"ownerId": oid, "namespace": "fiche", "key": "avis_n",
             "type": "number_integer", "value": str(NOTES)},
            {"ownerId": oid, "namespace": "fiche", "key": "avis",
             "type": "json", "value": json.dumps(p, ensure_ascii=False)},
        ]
        print(f"  {cle} : {NOTE} sur {NOTES} notes, {len(p['avis'])} avis ecrit, "
              f"{len(p['photos'])} photo")
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"avis : {r['userErrors']}")
    print(f"  {len(lot)} metachamps poses")


def blanc():
    for nom in PHOTOS_RETENUES:
        w, h = taille(nom)
        print(f"  retenue  {nom}  {w}x{h}  utile={min(w, h * 3 // 4)} px")
    for nom, raison in PHOTOS_ECARTEES.items():
        print(f"  ecartee  {nom}  {raison}")
    for cle in ("clair", "noir"):
        print(f"  {cle} : {json.dumps(charge(cle), ensure_ascii=False)[:160]}...")


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        ecrire()
    else:
        blanc()
