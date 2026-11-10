#!/usr/bin/env python3
"""Donne a chaque variante de couleur sa vignette, dans le selecteur et dans le panier.

Sans `variant.featured_media`, le selecteur de la fiche retombe sur le nom ecrit et
le panier affiche la photo generique du produit. Le client choisit « Rose » sans
jamais voir le rose.

Le dossier doit contenir un PNG par coloris et un `alts.json` qui donne le texte
alternatif de chaque fichier. Ces textes DOIVENT commencer par « Coloris — » :
c'est a cette marque que la fiche reconnait ces medias et les tient hors du
carrousel, qui reste la serie choisie.

Le rapprochement fichier <-> variante est explicite, par `--paires`, ou deduit du
nom de fichier (`07-coloris-blanc.png` -> slug `blanc`). Deduit, il verifie qu'un
slug ne vaut que pour une variante : « blanc » est contenu dans
« noir-interieur-blanc », un rapprochement par simple sous-chaine se trompait.

Usage :
    python3 Niches/luminaires/build-media/poser_coloris.py <handle> <dossier> [--dry-run]
"""
import argparse
import json
import pathlib
import re
import sys
import time
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_CREATE, M_DELETE, envoyer, gql  # noqa: E402

# Prefixe du texte alternatif qui designe une image de variante. Il sert a deux
# choses : retrouver ces medias pour les remplacer, et les ranger en fin de galerie
# (voir ranger_media.py). « Coloris — » sur un produit d'une seule forme, « Modele — »
# quand la variante change aussi de taille, comme Macaron.
MARQUE = "Coloris —"

Q_PRODUIT = """
query($h:String!){ productByHandle(handle:$h){ id title
  media(first:100){ nodes{ id status ... on MediaImage { image { url altText } } } }
  variants(first:100){ nodes{ id title } } } }
"""

M_LIER = """
mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkUpdate(productId:$id, variants:$v){
    productVariants{ title media(first:1){ nodes{ id } } } userErrors{ field message } } }
"""


def slug(texte):
    base = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", base).strip("-")


def apparier(fichiers, variantes):
    """Rend [(fichier, variante)]. Un slug qui vaut pour deux variantes est refuse."""
    paires, sans = [], []
    for f in fichiers:
        nom = slug(f.stem)
        touches = [v for v in variantes if slug(v["title"]) and slug(v["title"]) in nom]
        # « blanc » et « noir-interieur-blanc » matchent tous deux 07-coloris-blanc ;
        # le plus long slug est le seul rapprochement defendable.
        touches.sort(key=lambda v: len(slug(v["title"])), reverse=True)
        if not touches:
            sans.append(f.name)
            continue
        if len(touches) > 1 and len(slug(touches[0]["title"])) == len(slug(touches[1]["title"])):
            sys.exit("Ambigu : %s correspond a %s" % (f.name, [v["title"] for v in touches[:2]]))
        paires.append((f, touches[0]))
    return paires, sans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("dossier")
    ap.add_argument("--marque", default=MARQUE,
                    help="prefixe du texte alternatif des images de variante "
                         "(defaut : « %s »)" % MARQUE)
    ap.add_argument("--remplacer", action="store_true",
                    help="retirer d'abord les vignettes de coloris deja en ligne ; "
                         "sans ce drapeau, un fichier retouche ne repart pas, son texte "
                         "alternatif etant inchange le script le croit deja pose")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    dossier = pathlib.Path(args.dossier)
    fichiers = sorted(p for p in dossier.glob("*.png"))
    if not fichiers:
        sys.exit("Aucun PNG dans %s" % dossier)
    alts = json.loads((dossier / "alts.json").read_text())
    for f in fichiers:
        if f.name not in alts:
            sys.exit("alts.json ne couvre pas %s" % f.name)
        if not alts[f.name].startswith(args.marque):
            sys.exit("Le texte alternatif de %s doit commencer par « %s »" % (f.name, args.marque))

    d = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
    if not d:
        sys.exit("Produit introuvable : %s" % args.handle)
    variantes = d["variants"]["nodes"]

    anciens = [m for m in d["media"]["nodes"]
               if ((m.get("image") or {}).get("altText") or "").startswith(args.marque)]
    if args.remplacer and anciens:
        print("  %d images de variante a retirer d'abord" % len(anciens))
    deja = set() if args.remplacer else {
        (m.get("image") or {}).get("altText") or "" for m in d["media"]["nodes"]}
    paires, sans = apparier(fichiers, variantes)
    for f, v in paires:
        etat = "DEJA EN LIGNE" if alts[f.name] in deja else "a envoyer"
        print("  %-34s -> %-24s %s" % (f.name, v["title"], etat))
    if sans:
        print("  sans variante : %s" % sans)
    couvertes = {v["id"] for _, v in paires}
    orphelines = [v["title"] for v in variantes if v["id"] not in couvertes]
    if orphelines:
        print("  variantes sans vignette : %s" % orphelines)
    if args.dry_run:
        return

    if args.remplacer and anciens:
        rep = gql(M_DELETE, {"id": d["id"], "ids": [m["id"] for m in anciens]})["productDeleteMedia"]
        if rep["mediaUserErrors"]:
            sys.exit("productDeleteMedia : %s" % rep["mediaUserErrors"])
        print("%d anciennes vignettes retirees" % len(rep["deletedMediaIds"]))

    a_creer = [(f, v) for f, v in paires if alts[f.name] not in deja]
    if a_creer:
        media = []
        for f, _ in a_creer:
            media.append({"originalSource": envoyer(f), "alt": alts[f.name],
                          "mediaContentType": "IMAGE"})
        rep = gql(M_CREATE, {"id": d["id"], "media": media})["productCreateMedia"]
        if rep["mediaUserErrors"]:
            sys.exit("productCreateMedia : %s" % rep["mediaUserErrors"])
        print("%d vignettes envoyees" % len(rep["media"]))

    # Shopify traite l'image apres coup : la lier avant qu'elle soit READY echoue.
    for essai in range(30):
        d2 = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
        par_alt = {(m.get("image") or {}).get("altText") or "": m for m in d2["media"]["nodes"]}
        attendus = [alts[f.name] for f, _ in paires]
        if all(par_alt.get(a, {}).get("status") == "READY" for a in attendus):
            break
        time.sleep(2)
    else:
        sys.exit("Des vignettes ne sont toujours pas READY — relancer le script")

    lignes = [{"id": v["id"], "mediaId": par_alt[alts[f.name]]["id"]} for f, v in paires]
    rep = gql(M_LIER, {"id": d["id"], "v": lignes})["productVariantsBulkUpdate"]
    if rep["userErrors"]:
        sys.exit("productVariantsBulkUpdate : %s" % rep["userErrors"])
    print("%d variantes liees" % len(rep["productVariants"]))


if __name__ == "__main__":
    main()
