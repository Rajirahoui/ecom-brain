#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire des fiches de poteau colorees l'image qui montre un poteau ECRU comme « le neuf ».

CONSTAT, mesure par empreinte le 14/09 et regarde a l'oeil.
Les trois fiches de couleur (vert, brun, jute) et la fiche ecru servent le MEME
fichier `02-cinq-minutes` : meme sha256, 1 436 999 octets. Il montre deux panneaux,
« Le poteau use se devisse » et « Le neuf prend sa place », et les deux poteaux
sont en sisal naturel beige. Sur la fiche verte, « le neuf » est donc ecru, alors
que la meme page dit « Le sisal vert ne se cache pas. La ou la corde ecrue
disparait... ». Une image de fiche qui ne montre pas le produit vendu est un motif
de refus Merchant Center.

CE QUI N'EST PAS TOUCHE, et pourquoi.
  - `02a-use`, partage aussi : il montre le VIEUX poteau qu'on devisse. Un poteau
    use ecru remplace par un neuf vert est exactement le geste decrit. Il reste.
  - `03-insert`, partage aussi : l'insert metallique est le meme quelle que soit
    la couleur de la corde. Il reste.
  - `01-packshot`, `02b-neuf`, `04-sisal`, `06-chat` sont deja propres a chaque
    couleur, empreintes distinctes verifiees. La fiche verte garde donc un « neuf »
    reellement vert.
  - La fiche ecru `poteau-sisal-de-rechange` garde l'image : elle y est vraie.

On detache, on ne supprime pas le fichier : il sert encore la fiche ecru.

Usage :
    python3 gmc_poteaux_couleur.py            # dry-run
    python3 gmc_poteaux_couleur.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
FICHES = ["poteau-sisal-de-rechange-vert", "poteau-sisal-de-rechange-brun", "poteau-jute-de-rechange"]
MOTIF = "-02-cinq-minutes"

LIRE = """{ products(first:60){ nodes{ id handle status
      media(first:25){ nodes{ id ... on MediaImage { image{ url altText } } } } } } }"""


def main():
    P = {p["handle"]: p for p in gql(LIRE)["data"]["products"]["nodes"]}
    a_detacher = []
    for h in FICHES:
        p = P[h]
        avant = len(p["media"]["nodes"])
        for m in p["media"]["nodes"]:
            nom = ((m.get("image") or {}).get("url") or "").split("/")[-1].split("?")[0]
            if MOTIF in nom:
                print(f"  {h[:34]:34} detache {nom}  ({avant} images -> {avant - 1})")
                a_detacher.append((p["id"], m["id"], h))
        if not any(x[2] == h for x in a_detacher):
            print(f"  ATTENTION {h} : aucune image {MOTIF}, rien a faire")

    print(f"\n{len(a_detacher)} image(s) a detacher, le fichier reste en bibliotheque "
          f"pour la fiche ecru")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return
    for pid, mid, h in a_detacher:
        r = gql("""mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){
                     deletedMediaIds userErrors{ field message } } }""",
                {"p": pid, "m": [mid]})
        e = r["data"]["productDeleteMedia"]["userErrors"]
        print(("ERREUR " + h + " : " + str(e)) if e else f"OK {h}")


main()
