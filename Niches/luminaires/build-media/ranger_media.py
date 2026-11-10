#!/usr/bin/env python3
"""Range la galerie d'un produit : les vues du carrousel d'abord, les coloris a la fin.

Les vignettes de coloris sont des medias comme les autres — c'est ce qui donne a
chaque variante son image, dans le selecteur comme dans le panier. Laissees au milieu
de la galerie, elles cassent la lecture du carrousel ; rangees a la fin, cliquer un
coloris amene la galerie sur la piece exacte, et la serie de decors reste intacte
devant.

On les reconnait a leur texte alternatif, prefixe « Coloris — ».

Usage :
    python3 Niches/luminaires/build-media/ranger_media.py <handle> [--cover <fichier>] [--dry-run]

`--cover` televerse une image et la place en tete de galerie. Utile quand la premiere
vue change : Shopify ajoute toujours un media a la fin.
"""
import argparse
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_CREATE, M_REORDER, envoyer, gql  # noqa: E402

MARQUE = "Coloris —"

Q = """
query($h:String!){ productByHandle(handle:$h){ id title
  media(first:100){ nodes{ id status ... on MediaImage { image { url altText } } } }
  variants(first:100){ nodes{ title media(first:1){ nodes{ id } } } } } }
"""


def alt(m):
    return (m.get("image") or {}).get("altText") or ""


def nom(m):
    return ((m.get("image") or {}).get("url") or "").split("/")[-1].split("?")[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("--cover", help="PNG a televerser et a placer en premiere vue")
    ap.add_argument("--cover-alt", help="texte alternatif du cover")
    ap.add_argument("--marque", default=MARQUE,
                    help="prefixe du texte alternatif des images de variante "
                         "(defaut : « %s »)" % MARQUE)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    d = gql(Q, {"h": args.handle})["productByHandle"]
    if not d:
        sys.exit("Produit introuvable : %s" % args.handle)

    if args.cover:
        chemin = pathlib.Path(args.cover)
        if not chemin.exists():
            sys.exit("Absent : %s" % chemin)
        if not args.cover_alt:
            sys.exit("--cover exige --cover-alt : une image sans texte alternatif est muette")
        deja = next((m for m in d["media"]["nodes"] if alt(m) == args.cover_alt), None)
        if deja:
            print("  cover deja en ligne : %s" % nom(deja))
        elif args.dry_run:
            print("  cover a televerser : %s" % chemin.name)
        else:
            rep = gql(M_CREATE, {"id": d["id"], "media": [{
                "originalSource": envoyer(chemin), "alt": args.cover_alt,
                "mediaContentType": "IMAGE"}]})["productCreateMedia"]
            if rep["mediaUserErrors"]:
                sys.exit("productCreateMedia : %s" % rep["mediaUserErrors"])
            # Shopify traite l'image apres coup ; la deplacer avant READY echoue.
            for _ in range(30):
                d = gql(Q, {"h": args.handle})["productByHandle"]
                neuf = next((m for m in d["media"]["nodes"] if alt(m) == args.cover_alt), None)
                if neuf and neuf["status"] == "READY":
                    break
                time.sleep(2)
            else:
                sys.exit("Le cover n'est pas READY — relancer le script")
            print("  cover televerse : %s" % nom(neuf))

    medias = d["media"]["nodes"]
    coloris = [m for m in medias if alt(m).startswith(args.marque)]
    vues = [m for m in medias if not alt(m).startswith(args.marque)]

    # Les images de variante suivent l'ordre des variantes, pas celui de leur envoi.
    # Televersees en une fois, elles arrivaient classees par nom de fichier : la fin du
    # carrousel donnait anthracite, bleu, bleu, moutarde... au lieu des trois tailles
    # dans l'ordre. Une variante sans image ne compte pas.
    rang = {}
    for i, v in enumerate(d["variants"]["nodes"]):
        for n in v["media"]["nodes"]:
            rang.setdefault(n["id"], i)
    coloris.sort(key=lambda m: rang.get(m["id"], len(rang)))
    if args.cover:
        tete = [m for m in vues if alt(m) == args.cover_alt]
        vues = tete + [m for m in vues if alt(m) != args.cover_alt]

    ordre = vues + coloris
    if [m["id"] for m in ordre] == [m["id"] for m in medias]:
        print("Deja dans l'ordre : %d vues, %d images de variante" % (len(vues), len(coloris)))
        return
    for i, m in enumerate(ordre):
        print("  %2d %-52s %s" % (i, nom(m)[:52], "VARIANTE" if m in coloris else ""))
    if args.dry_run:
        return

    moves = [{"id": m["id"], "newPosition": str(i)} for i, m in enumerate(ordre)]
    rep = gql(M_REORDER, {"id": d["id"], "moves": moves})["productReorderMedia"]
    if rep["userErrors"]:
        sys.exit("productReorderMedia : %s" % rep["userErrors"])
    print("%d vues puis %d images de variante" % (len(vues), len(coloris)))


if __name__ == "__main__":
    main()
