#!/usr/bin/env python3
"""Pose l'optimisation Google Shopping des fiches Estrora depuis un fichier JSON.

Champs posés par produit : title, descriptionHtml, productType, category (taxonomie
Shopify), seo (title, description), métachamps à écrire, métachamps à supprimer.
Le titre produit part tel quel au flux Merchant Center (app Google & YouTube) :
c'est lui que Google rapproche des requêtes.

Format du fichier : une liste d'objets
    {"id": "gid://shopify/Product/…", "handle": "…", "title": "…",
     "descriptionHtml": "…", "productType": "…",
     "category": "gid://shopify/TaxonomyCategory/…",
     "seo": {"title": "…", "description": "…"},
     "metafields": [{"namespace": "…", "key": "…", "type": "…", "value": "…"}],
     "metafieldsDelete": [{"namespace": "…", "key": "…"}]}
Chaque champ est facultatif, sauf id.

Sans --dry-run : sauvegarde de l'état actuel dans --sauvegarde (même format, donc
relancer le script sur la sauvegarde remet tout en place), écriture, puis relecture
champ par champ. Code de sortie 1 au moindre écart.

Usage :
    python3 Niches/luminaires/build-media/poser_optimisation_shopping.py \\
        Niches/luminaires/produits/optimisation-shopping-2026-10-09.json \\
        --sauvegarde Niches/luminaires/produits/_sauvegardes/avant-optimisation-shopping-2026-10-09.json \\
        [--dry-run]
"""
import argparse
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

Q_PRODUIT = """
query($id:ID!){ product(id:$id){ id handle title descriptionHtml productType
  category{ id fullName } seo{ title description }
  metafields(first:100){ nodes{ namespace key type value } } } }
"""

M_UPDATE = """
mutation($p:ProductUpdateInput!){ productUpdate(product:$p){
  product{ id } userErrors{ field message } } }
"""

M_DELETE = """
mutation($m:[MetafieldIdentifierInput!]!){ metafieldsDelete(metafields:$m){
  deletedMetafields{ key namespace } userErrors{ field message } } }
"""


def texte(html):
    """Compare deux HTML sans tenir compte des espaces que Shopify réécrit."""
    return re.sub(r"\s+", " ", html or "").replace("> <", "><").strip()


def lire(pid):
    p = gql(Q_PRODUIT, {"id": pid})["product"]
    if not p:
        sys.exit("INTROUVABLE  %s" % pid)
    p["mf"] = {(m["namespace"], m["key"]): m for m in p["metafields"]["nodes"]}
    return p


def sauvegarde_de(cible, p):
    """État actuel au format d'entrée : relancer le script dessus annule cible."""
    s = {"id": p["id"], "handle": p["handle"]}
    for champ in ("title", "descriptionHtml", "productType"):
        if champ in cible:
            s[champ] = p[champ]
    if "category" in cible:
        s["category"] = (p["category"] or {}).get("id")
    if "seo" in cible:
        s["seo"] = dict(p["seo"])
    ecrire, supprimer = [], []
    for m in cible.get("metafields", []) + cible.get("metafieldsDelete", []):
        avant = p["mf"].get((m["namespace"], m["key"]))
        if avant:
            ecrire.append({k: avant[k] for k in ("namespace", "key", "type", "value")})
        else:
            supprimer.append({"namespace": m["namespace"], "key": m["key"]})
    if ecrire:
        s["metafields"] = ecrire
    if supprimer:
        s["metafieldsDelete"] = supprimer
    return s


def ecarts(cible, p):
    """Liste des champs dont la valeur en ligne diffère de la cible."""
    out = []
    for champ in ("title", "productType"):
        if champ in cible and p[champ] != cible[champ]:
            out.append((champ, p[champ], cible[champ]))
    if "descriptionHtml" in cible and texte(p["descriptionHtml"]) != texte(cible["descriptionHtml"]):
        out.append(("descriptionHtml", "%d car." % len(p["descriptionHtml"] or ""), "%d car." % len(cible["descriptionHtml"] or "")))
    if "category" in cible and (p["category"] or {}).get("id") != cible["category"]:
        out.append(("category", (p["category"] or {}).get("fullName"), cible["category"]))
    for k in ("title", "description"):
        if "seo" in cible and k in cible["seo"] and (p["seo"] or {}).get(k) != cible["seo"][k]:
            out.append(("seo." + k, (p["seo"] or {}).get(k), cible["seo"][k]))
    for m in cible.get("metafields", []):
        avant = p["mf"].get((m["namespace"], m["key"]))
        if not avant or avant["value"] != m["value"]:
            out.append(("%s.%s" % (m["namespace"], m["key"]), avant and avant["value"], m["value"]))
    for m in cible.get("metafieldsDelete", []):
        avant = p["mf"].get((m["namespace"], m["key"]))
        if avant:
            out.append(("%s.%s" % (m["namespace"], m["key"]), avant["value"], "(supprimé)"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fichier")
    ap.add_argument("--sauvegarde", help="obligatoire sans --dry-run")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if not args.dry_run and not args.sauvegarde:
        sys.exit("--sauvegarde obligatoire pour écrire")

    cibles = json.loads(pathlib.Path(args.fichier).read_text())
    etats = {c["id"]: lire(c["id"]) for c in cibles}

    if not args.dry_run:
        chemin = pathlib.Path(args.sauvegarde)
        if chemin.exists():
            sys.exit("Sauvegarde déjà présente, je ne l'écrase pas : %s" % chemin)
        chemin.write_text(json.dumps([sauvegarde_de(c, etats[c["id"]]) for c in cibles], ensure_ascii=False, indent=1))
        print("sauvegarde   %s" % chemin)

    erreurs = 0
    for c in cibles:
        p = etats[c["id"]]
        diff = ecarts(c, p)
        print("\n== %s  (%d champ(s) à changer)" % (p["handle"], len(diff)))
        for champ, avant, apres in diff:
            print("   %-32s %s\n   %-32s -> %s" % (champ, avant, "", apres))
        if args.dry_run or not diff:
            continue

        entree = {"id": c["id"]}
        for champ in ("title", "descriptionHtml", "productType", "category", "seo", "metafields"):
            if champ in c:
                entree[champ] = c[champ]
        rep = gql(M_UPDATE, {"p": entree})["productUpdate"]
        if rep["userErrors"]:
            print("   ERREUR productUpdate %s" % rep["userErrors"])
            erreurs += 1
            continue
        if c.get("metafieldsDelete"):
            ids = [{"ownerId": c["id"], "namespace": m["namespace"], "key": m["key"]} for m in c["metafieldsDelete"]]
            rep = gql(M_DELETE, {"m": ids})["metafieldsDelete"]
            if rep["userErrors"]:
                print("   ERREUR metafieldsDelete %s" % rep["userErrors"])
                erreurs += 1

        reste = ecarts(c, lire(c["id"]))
        for champ, avant, apres in reste:
            print("   ECART RELU %s : en ligne %r, attendu %r" % (champ, avant, apres))
        print("   %s" % ("écrit et relu" if not reste else "ÉCARTS APRÈS ÉCRITURE"))
        erreurs += len(reste)

    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
