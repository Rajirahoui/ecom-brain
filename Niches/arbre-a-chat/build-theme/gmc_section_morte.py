#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sections/ch-collection.liquid est une section morte : elle porte des cartes
fantomes codees en dur (Le Parcours 179 EUR, Le Grand Parcours 249 EUR, griffoir
vertical 34,90 EUR, « Produit en sourcing, fiche a venir ») et une image en 404.
Aucun template ne la monte (le catalogue ?view=chatelier qui la servait a ete
supprime le 14/09 par le tri de la sweep). Elle ne sert rien, mais elle pourrait
etre montee un jour : Raji a dit go pour la supprimer du theme en ligne.
Le script refuse si un template monte le type exact « ch-collection », sauvegarde
le fichier, le supprime par themeFilesDelete, verifie qu'il a disparu et que les
pages de collection repondent encore 200 avec leurs produits.
Usage :
    python3 gmc_section_morte.py            # dry-run
    python3 gmc_section_morte.py --ecrire   # supprime, sauvegarde, relit
"""
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from empreintes_theme import empreintes  # noqa: E402
from gmc_minimal import lire, SAUVEGARDE  # noqa: E402
from gmc_massif_carton import theme_en_ligne  # noqa: E402

FICHIER = "sections/ch-collection.liquid"
SUPPRIMER = """mutation($id: ID!, $files: [String!]!) { themeFilesDelete(themeId: $id, files: $files) {
  deletedThemeFiles { filename } userErrors { filename code message } } }"""
LIRE = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f, first:20){
  nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
PAGES = ["/collections/griffoirs", "/collections/arbres-a-chat", "/collections/arbres-muraux",
         "/collections/pieces-de-rechange", "/collections/accessoires"]


def templates_qui_montent(tgid):
    noms = sorted(n for n in empreintes(tgid) if n.startswith("templates/") and n.endswith(".json"))
    coupables = []
    for i in range(0, len(noms), 20):
        r = gql(LIRE, {"id": tgid, "f": noms[i:i + 20]})
        for n in r["data"]["theme"]["files"]["nodes"]:
            if re.search(r'"type":\s*"ch-collection"', n["body"]["content"]):
                coupables.append(n["filename"])
    return noms, coupables


def page_ok(chemin):
    req = urllib.request.Request("https://chateliers.com" + chemin, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        h = r.read().decode("utf-8", "replace")
        return r.status, h.count("/products/")


def main(argv):
    ecrire = "--ecrire" in argv
    tgid = theme_en_ligne()
    noms, coupables = templates_qui_montent(tgid)
    print(f"  {len(noms)} templates lus, montent le type exact ch-collection : {coupables or 'aucun'}")
    if coupables:
        raise SystemExit("ARRET : la section est montee, on ne supprime pas")
    contenu = lire(tgid, [FICHIER])[FICHIER]
    print(f"  {FICHIER} : {len(contenu)} octets, 'fiche à venir' x{contenu.count('fiche à venir')}")
    if not ecrire:
        print("\ndry-run : rien supprime. Relancer avec --ecrire.")
        return 0
    (SAUVEGARDE / ("morte__" + FICHIER.replace("/", "__"))).write_text(contenu, encoding="utf-8")
    d = gql(SUPPRIMER, {"id": tgid, "files": [FICHIER]})["data"]["themeFilesDelete"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    if FICHIER in empreintes(tgid):
        print("ARRET : le fichier est toujours dans le theme")
        return 1
    for chemin in PAGES:
        code, liens = page_ok(chemin)
        print(f"  {chemin:32} HTTP {code}, {liens} liens produit")
        if code != 200 or liens == 0:
            print("ARRET : une page de collection ne rend plus ses produits")
            return 1
    print(f"supprime du theme, sauvegarde morte__sections__ch-collection.liquid")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
