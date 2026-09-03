#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ecrit les titles, meta descriptions et metafields H1 depuis seo_meta.json.

Les valeurs viennent de `Niches/arbre-a-chat/SEO — Carte mots-clés.md` § 7.
Aucun mot-cle ne se choisit ici : ce script applique, il n'arbitre pas.

Trois chemins d'ecriture, imposes par l'API :
  - produits    : productUpdate, champ `seo`
  - collections : collectionUpdate, champ `seo` + metafield custom.h1
  - pages       : pageUpdate n'a PAS de champ seo, on passe par les metafields
                  global.title_tag et global.description_tag

Usage :
    python3 build_seo_meta.py --dry-run
    python3 build_seo_meta.py
"""
import argparse, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
SUFFIXE_BOUTIQUE = len(" – Chateliers")   # Shopify l'ajoute au title rendu
TITLE_MIN, TITLE_MAX = 50, 60             # bornes sur le title RENDU
META_MIN, META_MAX = 150, 160

# Un title ou une meta ne porte jamais une promesse invérifiable. Le gate est
# au-dessus du SEO : ces motifs bloquent l'ecriture, ils ne l'avertissent pas.
INTERDITS = [
    (r"\bmeilleur", "superlatif invérifiable"),
    (r"n[°o]\s*1", "allégation de rang"),
    (r"\b\d+\s*h\b", "délai chiffré non constaté"),
    (r"\b\d+\s*(?:à|-)\s*\d+\s*jours?\b", "délai chiffré non constaté"),
    (r"-\s*\d+\s*%", "remise chiffrée"),
    (r"\b\d+([.,]\d+)?\s*/\s*5\b", "note d'avis"),
    (r"\b\d+\s+avis\b", "compteur d'avis"),
    (r"stock limité|derniers? exemplaires?|plus que \d+", "fausse rareté"),
]

M_PRODUIT = """mutation($input: ProductUpdateInput!) {
  productUpdate(product: $input) { product { handle } userErrors { field message } } }"""
M_COLLECTION = """mutation($input: CollectionInput!) {
  collectionUpdate(input: $input) { collection { handle } userErrors { field message } } }"""
M_PAGE = """mutation($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) { page { handle } userErrors { field message } } }"""


def controler(handle, titre, meta):
    """Rend la liste des refus. Une liste vide vaut feu vert."""
    refus = []
    rendu = len(titre) + (0 if "Chateliers" in titre else SUFFIXE_BOUTIQUE)
    if not (TITLE_MIN <= rendu <= TITLE_MAX):
        refus.append(f"title rendu {rendu} car, hors {TITLE_MIN}-{TITLE_MAX}")
    if not (META_MIN <= len(meta) <= META_MAX):
        refus.append(f"meta {len(meta)} car, hors {META_MIN}-{META_MAX}")
    for motif, raison in INTERDITS:
        for champ, valeur in (("title", titre), ("meta", meta)):
            if re.search(motif, valeur, re.I):
                refus.append(f"{champ} : {raison} ({motif})")
    return refus


def inventaire():
    """handle -> id, pour les trois types."""
    out = {"produits": {}, "collections": {}, "pages": {}}
    q = """{ products(first:50){nodes{id handle}}
            collections(first:20){nodes{id handle}}
            pages(first:30){nodes{id handle}} }"""
    d = gql(q)["data"]
    for cle, champ in (("produits", "products"), ("collections", "collections"), ("pages", "pages")):
        for n in d[champ]["nodes"]:
            out[cle][n["handle"]] = n["id"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    data = json.loads((RACINE / "seo_meta.json").read_text(encoding="utf-8"))
    ids = inventaire()

    plan, refuses, absents = [], [], []
    for bloc, cle in (("produits", "produits"), ("collections", "collections"), ("pages", "pages")):
        for handle, v in data[bloc].items():
            if handle not in ids[cle]:
                absents.append(f"{cle}/{handle}")
                continue
            refus = controler(handle, v["title"], v["description"])
            if refus:
                refuses.append(f"{cle}/{handle} : " + " · ".join(refus))
                continue
            plan.append((cle, handle, ids[cle][handle], v))

    print(f"{len(plan)} ecriture(s) prevue(s), {len(refuses)} refus, {len(absents)} introuvable(s)\n")
    for c, h, _, v in plan:
        rendu = len(v["title"]) + (0 if "Chateliers" in v["title"] else SUFFIXE_BOUTIQUE)
        marque = " +h1" if "h1" in v else ""
        print(f"  {c[:4]:5} {h:52} title {rendu:>3}  meta {len(v['description']):>3}{marque}")
    for r in refuses:
        print("  REFUS  " + r)
    for x in absents:
        print("  ABSENT " + x)

    if a.dry_run:
        print("\nmode simulation, rien ecrit")
        return 1 if refuses else 0
    if refuses:
        print("\nRefus presents : rien n'est ecrit. Corriger seo_meta.json.")
        return 1

    ok, erreurs = 0, []
    for cle, handle, gid, v in plan:
        seo = {"title": v["title"], "description": v["description"]}
        if cle == "produits":
            r = gql(M_PRODUIT, {"input": {"id": gid, "seo": seo}})
            err = r.get("data", {}).get("productUpdate", {}).get("userErrors", [])
        elif cle == "collections":
            inp = {"id": gid, "seo": seo}
            if "h1" in v:
                inp["metafields"] = [{"namespace": "custom", "key": "h1",
                                      "type": "single_line_text_field", "value": v["h1"]}]
            r = gql(M_COLLECTION, {"input": inp})
            err = r.get("data", {}).get("collectionUpdate", {}).get("userErrors", [])
        else:
            page = {"metafields": [
                {"namespace": "global", "key": "title_tag",
                 "type": "single_line_text_field", "value": v["title"]},
                {"namespace": "global", "key": "description_tag",
                 "type": "multi_line_text_field", "value": v["description"]}]}
            r = gql(M_PAGE, {"id": gid, "page": page})
            err = r.get("data", {}).get("pageUpdate", {}).get("userErrors", [])
        if r.get("errors"):
            erreurs.append(f"{cle}/{handle} : {r['errors']}")
        elif err:
            erreurs.append(f"{cle}/{handle} : {err}")
        else:
            ok += 1

    print(f"\n{ok} ressource(s) ecrite(s)")
    for e in erreurs:
        print("  ERREUR " + e)
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
