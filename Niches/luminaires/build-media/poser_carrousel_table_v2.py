#!/usr/bin/env python3
"""Pose le carrousel v2 de la table basse relevable (structure Sikaic, 2026-10-21).

Ajoute les 3 nouvelles images, retire les 3 vues remplacées, puis fixe l'ordre, vidéo en 2e.
L'état d'avant est sauvegardé dans produits/_sauvegardes/ avant toute écriture.

Usage :
    python3 Niches/luminaires/build-media/poser_carrousel_table_v2.py [--dry-run]
"""
import argparse
import json
import pathlib
import sys
import time

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from swap_galet_media import M_CREATE, M_REORDER, envoyer, gql  # noqa: E402

HANDLE = "table-basse-relevable-extensible-rangement"
DOSSIER = ICI.parent / "assets" / "carrousels" / "table-basse-relevable-brun-v2"
SAUVEGARDE = ICI.parent / "produits" / "_sauvegardes" / "table-basse-media-avant-v2-2026-10-21.json"

NOUVELLES = {
    "01-plantes-depliee.png":
        "Table basse relevable Estrora en bois brun rustique, plateau levé et déplié, "
        "avec trois plantes vertes en pot, dans un salon clair devant un canapé crème.",
    "03-repas-dresse-etapes.png":
        "Table basse relevable Estrora dépliée en table à manger et dressée pour quatre : "
        "assiettes en grès, verres, serviettes en lin et fleurs. En dessous, la table fermée, "
        "levée puis dépliée.",
    "04-quatre-positions.png":
        "Les quatre positions de la table basse relevable Estrora : fermée, grand plateau levé, "
        "deux plateaux levés, plateau déplié en table à manger.",
}
A_RETIRER = ["03-levee-face-canape", "05-vue-canape-tele", "09-vue-de-cote-levee"]
# Ordre final. "VIDEO" désigne la vidéo déjà en ligne.
ORDRE = ["01-plantes-depliee", "VIDEO", "03-repas-dresse-etapes", "04-quatre-positions",
         "04-rangement-coffre", "01-levee-depliee", "02-fermee-meme-cadrage", "08-matiere-gros-plan",
         "06-dimensions-levee", "07-dimensions-fermee", "10-tiroir-etagere"]

Q = """
query($h:String!){ productByHandle(handle:$h){ id media(first:50){ nodes{
  id alt mediaContentType status ... on MediaImage{ image{ url } } } } } }
"""
M_SUPPR = """
mutation($p:ID!,$ids:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$ids){
  deletedMediaIds mediaUserErrors{ field message } } }
"""


def nom(m):
    if m["mediaContentType"] == "VIDEO":
        return "VIDEO"
    return ((m.get("image") or {}).get("url") or "").split("/")[-1].split("?")[0]


def lire():
    p = gql(Q, {"h": HANDLE})["productByHandle"]
    return p["id"], p["media"]["nodes"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    pid, media = lire()
    print("Avant :")
    for i, m in enumerate(media, 1):
        print("  %2d %s" % (i, nom(m)))
    manquants = [f for f in NOUVELLES if not (DOSSIER / f).exists()]
    if manquants:
        sys.exit("Fichiers absents : %s" % manquants)
    if args.dry_run:
        print("Ajout :", list(NOUVELLES))
        print("Retrait :", [nom(m) for m in media if any(r in nom(m) for r in A_RETIRER)])
        print("Ordre :", ORDRE)
        return

    SAUVEGARDE.write_text(json.dumps(media, ensure_ascii=False, indent=1))
    print("Sauvegarde :", SAUVEGARDE)

    entrees = [{"originalSource": envoyer(DOSSIER / f), "mediaContentType": "IMAGE", "alt": alt}
               for f, alt in NOUVELLES.items()]
    cree = gql(M_CREATE, {"id": pid, "media": entrees})["productCreateMedia"]
    if cree["mediaUserErrors"]:
        sys.exit("productCreateMedia : %s" % cree["mediaUserErrors"])

    # Attendre que Shopify ait traité les nouvelles images (leur nom de fichier n'apparaît qu'ensuite).
    for _ in range(30):
        pid, media = lire()
        if all(any(f.split(".")[0] in nom(m) for m in media) for f in NOUVELLES) and \
                all(m["status"] == "READY" for m in media):
            break
        time.sleep(4)
    else:
        sys.exit("Les nouvelles images ne sont pas prêtes, rien n'a été retiré.")

    ids = [m["id"] for m in media if any(r in nom(m) for r in A_RETIRER)]
    if len(ids) != len(A_RETIRER):
        sys.exit("Retrait attendu de %d vues, %d trouvées : arrêt avant suppression." % (len(A_RETIRER), len(ids)))
    rep = gql(M_SUPPR, {"p": pid, "ids": ids})["productDeleteMedia"]
    if rep["mediaUserErrors"]:
        sys.exit("productDeleteMedia : %s" % rep["mediaUserErrors"])

    pid, media = lire()
    ordre, restants = [], list(media)
    for frag in ORDRE:
        m = next((x for x in restants if frag in nom(x)), None)
        if not m:
            sys.exit("Rien ne correspond à : %s" % frag)
        ordre.append(m)
        restants.remove(m)
    ordre += restants
    moves = [{"id": m["id"], "newPosition": str(i)} for i, m in enumerate(ordre)]
    rep = gql(M_REORDER, {"id": pid, "moves": moves})["productReorderMedia"]
    if rep["userErrors"]:
        sys.exit("productReorderMedia : %s" % rep["userErrors"])

    time.sleep(3)
    _, media = lire()
    print("Après :")
    for i, m in enumerate(media, 1):
        print("  %2d %s" % (i, nom(m)))


if __name__ == "__main__":
    main()
