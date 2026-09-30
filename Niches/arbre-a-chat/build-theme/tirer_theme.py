#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tire des fichiers d'un theme vers .theme/<id>/, pour les patcher a la main.

On ne regenere jamais une section par un generateur : depuis le 2026-09-11 les
generateurs effacent les patchs directs poses sur le theme. On tire, on patche,
on repousse.

Un fichier demande mais absent du theme est signale : une absence silencieuse
ferait croire que le patch a ete pose alors qu'il n'y avait rien a patcher.

Usage : python3 tirer_theme.py <theme_id> sections/ch-header.liquid [autres...]
"""
import os
import sys

sys.path.insert(0, ".")

LOT = 20  # la requete files() plafonne son argument first


def tirer(theme_id, noms):
    from shopify import gql

    gid = f"gid://shopify/OnlineStoreTheme/{theme_id}"
    dossier = os.path.join(".theme", str(theme_id))
    os.makedirs(dossier, exist_ok=True)
    rendus, vus = [], set()
    for i in range(0, len(noms), LOT):
        lot = noms[i : i + LOT]
        r = gql(
            "query($id:ID!,$n:[String!]){theme(id:$id){files(first:20,filenames:$n)"
            "{nodes{filename body{... on OnlineStoreThemeFileBodyText{content}}}}}}",
            {"id": gid, "n": lot},
        )["data"]["theme"]["files"]["nodes"]
        for f in r:
            chemin = os.path.join(dossier, f["filename"].replace("/", "__"))
            with open(chemin, "w") as fd:
                fd.write(f["body"]["content"])
            rendus.append(chemin)
            vus.add(f["filename"])
            print(f"  {f['filename']} -> {chemin}")
    manquants = sorted(set(noms) - vus)
    if manquants:
        print(f"ABSENTS DU THEME {theme_id} : {manquants}")
    return rendus


if __name__ == "__main__":
    tirer(sys.argv[1], sys.argv[2:])
