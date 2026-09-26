#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose les visuels declines par couleur sur les quatre fiches de poteau.

  python3 poser_couleurs_poteau.py --lire       ce qui sera change
  python3 poser_couleurs_poteau.py --ecrire     televerse, remplace, reordonne

Trois changements par fiche de couleur :
  1. les deux photos restees ecrues dans la galerie (le devissage, l'insert)
     sont remplacees par leur version de la fibre ;
  2. le schema des cinq longueurs entre dans la galerie, en derniere position ;
  3. les deux images de bande partagees (usure, compatibilite) basculent sur
     leur version de la fibre.

La fiche ecrue ne change que sur le point 2 : ses visuels sont deja ecrus.
Le registre des medias retires est ecrit avant tout detachement.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from longueurs_poteau import FIBRES, HANDLES  # noqa: E402

RACINE = Path(__file__).parent
ASSETS = RACINE.parent / "assets"
SAUVEGARDE = RACINE / f"backup-couleurs-poteau-{date.today().isoformat()}"
DOSSIER = {"ecru": "chat-p1-poteau", "vert": "chat-p1-poteau-vert",
           "brun": "chat-p1-poteau-brun", "jute": "chat-p1-poteau-jute"}
FIBRE_MOT = {"ecru": "sisal", "vert": "sisal vert", "brun": "sisal brun", "jute": "jute"}

# Photos de galerie a remplacer sur les fiches de couleur : (fichier local, motif
# de l'alt actuel a remplacer, nouvel alt)
REMPLACEMENTS = [
    ("02a-use.png", "Corde effilochée",
     "Corde effilochée du poteau usé en {mot}, dévissée au tournevis par son insert du haut"),
    ("03-insert.png", "Insert fileté",
     "Insert fileté M8 à l'extrémité du poteau en {mot} et sa tige en acier"),
]
AJOUT_LONGUEURS = ("07-longueurs.png",
                   "Les cinq longueurs du poteau en {mot} : 10, 20, 30, 40 et 50 cm")

# Images de bande : (kicker de la bande, fichier local, nom servi, alt)
BANDES = [
    ("Ce qui s'use", "bande-usure.png", "ch-p1-{fibre}-usure",
     "Poteau en {mot} mange par les griffes sur un arbre par ailleurs intact"),
    ("La compatibilité", "bande-compatibilite.png", "ch-p1-{fibre}-compatibilite",
     "Insert filete M8 du poteau en {mot} presente face au logement d'un arbre"),
]

Q = """query($h: String!){ productByIdentifier(identifier:{handle:$h}){ id handle
  media(first:30){ nodes{ id alt ... on MediaImage { image{ url } } } }
  b: metafield(namespace:"fiche", key:"bandes"){ value } } }"""

M_STAGED = """mutation($input:[StagedUploadInput!]!){
  stagedUploadsCreate(input:$input){
    stagedTargets{ url resourceUrl parameters{ name value } }
    userErrors{ field message } } }"""

M_MEDIA = """mutation($id: ID!, $media:[CreateMediaInput!]!){
  productUpdate(product:{id:$id}, media:$media){
    product{ media(first:30){ nodes{ id alt } } } userErrors{ field message } } }"""

M_REORDER = """mutation($id: ID!, $moves:[MoveInput!]!){
  productReorderMedia(id:$id, moves:$moves){ userErrors{ field message } } }"""

M_SUPPR = """mutation($id: ID!, $mediaIds:[ID!]!){
  productDeleteMedia(productId:$id, mediaIds:$mediaIds){
    deletedMediaIds userErrors{ field message } } }"""

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }"""


def stager(chemin, nom_distant):
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    d = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/png",
                                  "resource": "IMAGE", "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(p["name"], p["value"]) for p in cible["parameters"]],
               nom_distant, octets, "image/png")
    return cible["resourceUrl"]


def passe(fibre, ecrire):
    mot = FIBRE_MOT[fibre]
    dossier = ASSETS / DOSSIER[fibre]
    p = gql(Q, {"h": HANDLES[fibre]})["data"]["productByIdentifier"]
    alts = [m["alt"] for m in p["media"]["nodes"]]
    a_faire, a_retirer, a_ajouter = [], [], []

    if fibre != "ecru":
        for fichier, motif, gabarit in REMPLACEMENTS:
            src = dossier / fichier
            if not src.exists():
                sys.exit(f"[{fibre}] image absente : {src}")
            vise = [m for m in p["media"]["nodes"] if motif in (m["alt"] or "")]
            if not vise:
                print(f"  {fibre} : aucun media pour « {motif} », rien a remplacer")
                continue
            a_retirer += vise
            a_ajouter.append((src, gabarit.format(mot=mot), f"ch-p1-{fibre}-{Path(fichier).stem}-v2"))
            a_faire.append(f"remplace « {motif} »")

    schema = dossier / AJOUT_LONGUEURS[0]
    alt_schema = AJOUT_LONGUEURS[1].format(mot=mot)
    if schema.exists() and not any("cinq longueurs" in (a or "").lower() for a in alts):
        a_ajouter.append((schema, alt_schema, f"ch-p1-{fibre}-longueurs-galerie"))
        a_faire.append("ajoute le schema des longueurs")

    bandes = json.loads(p["b"]["value"])
    maj_bandes = []
    if fibre != "ecru":
        for kicker, fichier, nom, alt in BANDES:
            src = dossier / fichier
            if not src.exists():
                sys.exit(f"[{fibre}] image de bande absente : {src}")
            b = next((x for x in bandes if x.get("kicker") == kicker), None)
            if b is None:
                print(f"  {fibre} : bande « {kicker} » introuvable")
                continue
            maj_bandes.append((b, src, nom.format(fibre=fibre), alt.format(mot=mot)))
            a_faire.append(f"bande « {kicker} »")

    print(f"{fibre:5s} {p['handle']} : " + (", ".join(a_faire) if a_faire else "rien a faire"))
    if not ecrire or not a_faire:
        return

    SAUVEGARDE.mkdir(exist_ok=True)
    (SAUVEGARDE / f"{fibre}.json").write_text(json.dumps(
        {"handle": p["handle"], "medias": [{"id": m["id"], "alt": m["alt"],
                                            "url": (m.get("image") or {}).get("url")}
                                           for m in p["media"]["nodes"]],
         "bandes": bandes}, ensure_ascii=False, indent=1), encoding="utf-8")

    if a_ajouter:
        media = [{"originalSource": stager(src, f"{nom}.png"),
                  "mediaContentType": "IMAGE", "alt": alt} for src, alt, nom in a_ajouter]
        d = gql(M_MEDIA, {"id": p["id"], "media": media})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{fibre}] medias : {d['userErrors']}")
        print(f"      {len(media)} media(s) ajoute(s)")

    if a_retirer:
        r = gql(M_SUPPR, {"id": p["id"],
                          "mediaIds": [m["id"] for m in a_retirer]})["data"]["productDeleteMedia"]
        if r["userErrors"]:
            sys.exit(f"[{fibre}] retrait : {r['userErrors']}")
        print(f"      {len(a_retirer)} media(s) ecru(s) retire(s)")

    if maj_bandes:
        from televerser_images import televerser
        from PIL import Image
        for b, src, nom, alt in maj_bandes:
            out = ASSETS / "sections" / f"{nom}.webp"
            im = Image.open(src).convert("RGB").resize((1200, 1200), Image.LANCZOS)
            for q in (82, 78, 72, 66, 60):
                im.save(out, "WEBP", quality=q, method=6)
                if out.stat().st_size <= 250 * 1024:
                    break
            url, _fid = televerser(out, alt)
            b["src"] = url
            b["alt"] = alt
            print(f"      bande {nom} -> {out.stat().st_size // 1024} Ko")
        r = gql(M_META, {"m": [{"ownerId": p["id"], "namespace": "fiche", "key": "bandes",
                                "type": "json", "value": json.dumps(bandes, ensure_ascii=False)}]})["data"]["metafieldsSet"]
        if r["userErrors"]:
            sys.exit(f"[{fibre}] bandes : {r['userErrors']}")


if __name__ == "__main__":
    ecrire = "--ecrire" in sys.argv
    cibles = [x for x in sys.argv[1:] if x in FIBRES] or FIBRES
    for f in cibles:
        passe(f, ecrire)
