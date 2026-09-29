#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les trois fiches sol-plafond : textes corriges, bandes, pastilles.

  python3 fiches_solplafond.py --lire          ce qui est en ligne
  python3 fiches_solplafond.py --sauvegarder   copie datee avant toute ecriture
  python3 fiches_solplafond.py --textes        titre, handle, description, SEO, grille
  python3 fiches_solplafond.py --sections      benefices et bandes (images televersees d'abord)
  python3 fiches_solplafond.py --croisement    pastilles beige, vert, brun
  python3 fiches_solplafond.py --restaurer     remet la copie sauvegardee

Pourquoi `--textes` existe : le 2026-09-29, les trois fiches portaient les cotes
du BEIGE (AMT0296BG, 237 a 256 cm). Le vert et le brun (AMT0249GN, AMT0249BN)
sont un autre chassis, publie par le fabricant a 230 a 252 cm sur base 40 x 44.
Et les trois annoncaient « du sisal sur toute la hauteur », alors que leurs
grands poteaux sont en peluche. Le texte de reference est dans
`solplafond_contenu.json`, garde par `test_fiches_solplafond.py`.

L'ecriture vise des ID, jamais un handle : celui du vert et du brun change en
cours de route (256 devient 252), avec une redirection 301 posee par Shopify
lui-meme (`redirectNewHandle`).
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "solplafond_contenu.json").read_text(encoding="utf-8"))
URLS_FICHIER = RACINE / "urls_solplafond.json"
SAUVEGARDE = RACINE / "backup-solplafond-fiches-2026-09-29"

IDS = {
    "beige": "gid://shopify/Product/15902294507903",
    "vert": "gid://shopify/Product/15902294475135",
    "brun": "gid://shopify/Product/15902294606207",
}
ORDRE_PASTILLES = ("beige", "vert", "brun")

# Meme phrase et meme source que le reste du catalogue : le cinquieme benefice
# « Un canapé neuf ? 249 € minimum » s'appuie sur ce releve.
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")

Q_LIRE = """query($id: ID!){ product(id:$id){ id handle title status onlineStoreUrl
  descriptionHtml seo{ title description }
  metafields(first:60){ nodes{ namespace key type value } } } }"""

M_PRODUIT = """mutation($p: ProductUpdateInput!){
  productUpdate(product:$p){ product{ id handle title } userErrors{ field message } } }"""

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }"""


def entree_textes(cle):
    c = CONTENU[cle]
    e = {"id": IDS[cle], "title": c["titre"], "handle": c["handle"],
         "descriptionHtml": c["description"],
         "seo": {"description": c["seo_description"]}}
    if c.get("ancien_handle"):
        e["redirectNewHandle"] = True
    return e


def lot_specs(cle):
    return [{"ownerId": IDS[cle], "namespace": "specs", "key": k,
             "type": "single_line_text_field", "value": v}
            for k, v in CONTENU[cle]["specs"].items()]


def bandes_resolues(cle, table):
    """Remplace le nom d'image de chaque bande par son URL servie depuis Files."""
    sorties = []
    for b in CONTENU[cle]["bandes"]:
        b = dict(b)
        if "src" in b:
            if b["src"] not in table:
                sys.exit(f"[{cle}] bande « {b['kicker']} » : image {b['src']} absente de "
                         f"{URLS_FICHIER.name}")
            b["src"] = table[b["src"]]
        sorties.append(b)
    return sorties


def lot_sections(cle, table):
    oid = IDS[cle]
    return [
        {"ownerId": oid, "namespace": "fiche", "key": "benefices",
         "type": "multi_line_text_field", "value": "\n".join(CONTENU[cle]["benefices"])},
        {"ownerId": oid, "namespace": "fiche", "key": "source_prix",
         "type": "single_line_text_field", "value": SOURCE_PRIX},
        {"ownerId": oid, "namespace": "fiche", "key": "bandes",
         "type": "json", "value": json.dumps(bandes_resolues(cle, table), ensure_ascii=False)},
    ]


def lot_croisement():
    refs = json.dumps([IDS[c] for c in ORDRE_PASTILLES])
    lot = []
    for cle in ORDRE_PASTILLES:
        oid = IDS[cle]
        lot += [
            {"ownerId": oid, "namespace": "fiche", "key": "couleurs",
             "type": "list.product_reference", "value": refs},
            {"ownerId": oid, "namespace": "fiche", "key": "couleur_nom",
             "type": "single_line_text_field", "value": CONTENU[cle]["couleur_nom"]},
            {"ownerId": oid, "namespace": "fiche", "key": "couleur_hex",
             "type": "single_line_text_field", "value": CONTENU[cle]["couleur_hex"]},
            {"ownerId": oid, "namespace": "fiche", "key": "couleur_libelle",
             "type": "single_line_text_field", "value": "LE COLORIS"},
        ]
    return lot


def poser(lot, quoi):
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"{quoi} : {r['userErrors']}")
    print(f"  {quoi} : {len(lot)} metachamps poses")


def lire_un(cle):
    return gql(Q_LIRE, {"id": IDS[cle]})["data"]["product"]


def sauvegarder():
    SAUVEGARDE.mkdir(exist_ok=True)
    for cle in IDS:
        p = lire_un(cle)
        dest = SAUVEGARDE / f"{cle}.json"
        if dest.exists():
            print(f"  {cle} : sauvegarde deja presente, gardee telle quelle ({dest.name})")
            continue
        dest.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  {cle} : {p['handle']} sauvegarde, {len(p['metafields']['nodes'])} metachamps")


def textes():
    if not all((SAUVEGARDE / f"{c}.json").exists() for c in IDS):
        sys.exit("aucune sauvegarde : lancer --sauvegarder d'abord")
    for cle in IDS:
        d = gql(M_PRODUIT, {"p": entree_textes(cle)})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] productUpdate : {d['userErrors']}")
        print(f"  {cle} : {d['product']['handle']}  «{d['product']['title']}»")
        poser(lot_specs(cle), f"{cle} grille")


def sections():
    if not URLS_FICHIER.exists():
        sys.exit(f"{URLS_FICHIER.name} absent : lancer bandes_solplafond.py --televerser d'abord")
    table = json.loads(URLS_FICHIER.read_text(encoding="utf-8"))
    for cle in IDS:
        poser(lot_sections(cle, table), f"{cle} sections")


def croisement():
    poser(lot_croisement(), "croisement")


def restaurer():
    """Remet titre, handle, description, SEO et les metachamps sauvegardes.

    Les metachamps absents de la sauvegarde (bandes, avis, pastilles) sont
    supprimes : ils n'existaient pas avant cette passe.
    """
    for cle in IDS:
        s = json.loads((SAUVEGARDE / f"{cle}.json").read_text(encoding="utf-8"))
        d = gql(M_PRODUIT, {"p": {"id": IDS[cle], "title": s["title"], "handle": s["handle"],
                                  "descriptionHtml": s["descriptionHtml"],
                                  "seo": {"description": s["seo"]["description"]},
                                  "redirectNewHandle": True}})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] restauration : {d['userErrors']}")
        avant = {(m["namespace"], m["key"]) for m in s["metafields"]["nodes"]}
        poser([{"ownerId": IDS[cle], "namespace": m["namespace"], "key": m["key"],
                "type": m["type"], "value": m["value"]}
               for m in s["metafields"]["nodes"] if m["namespace"] in ("specs", "fiche")],
              f"{cle} metachamps d'avant")
        apres = {(m["namespace"], m["key"]) for m in lire_un(cle)["metafields"]["nodes"]}
        neufs = [{"ownerId": IDS[cle], "namespace": n, "key": k}
                 for n, k in apres - avant if n == "fiche"]
        if neufs:
            q = """mutation($m:[MetafieldIdentifierInput!]!){ metafieldsDelete(metafields:$m){
              userErrors{ field message } } }"""
            r = gql(q, {"m": neufs})["data"]["metafieldsDelete"]
            if r["userErrors"]:
                sys.exit(f"[{cle}] suppression : {r['userErrors']}")
        print(f"  {cle} : restaure sur {s['handle']}, {len(neufs)} metachamps neufs retires")


def lire():
    for cle in IDS:
        p = lire_un(cle)
        champs = {f"{m['namespace']}.{m['key']}": m["value"] for m in p["metafields"]["nodes"]}
        print(f"{cle:5s} {p['status']}  {p['handle']}")
        print(f"      {p['title']}")
        print(f"      en ligne : {p['onlineStoreUrl']}")
        for k in ("fiche.benefices", "fiche.bandes", "fiche.avis", "fiche.couleurs",
                  "specs.dimensions_grille"):
            v = champs.get(k)
            print(f"      {k:24s} {'absent' if v is None else (v[:70] + '...').replace(chr(10), ' | ')}")


if __name__ == "__main__":
    a = sys.argv[1:]
    actions = {"--sauvegarder": sauvegarder, "--textes": textes, "--sections": sections,
               "--croisement": croisement, "--restaurer": restaurer}
    faites = [fn() for k, fn in actions.items() if k in a]
    if not faites:
        lire()
