#!/usr/bin/env python3
"""Cree la fiche produit « Table basse relevable » en brouillon, sans prix.

Brouillon par defaut : l'invariant Shopify du vault veut qu'un produit neuf reste
en DRAFT jusqu'au SHIP GATE et au GO de Raji. Raji a demande de ne mettre aucun
prix (2026-10-19) : la variante garde le 0,00 EUR par defaut de Shopify, il le
fixera lui-meme.

Les textes s'appuient sur :
- la fiche fournisseur Temu 601105158617610 (Niches/luminaires/refs/temu-601105158617610/),
  cotes relevees par OCR sur la planche 03 ;
- le persona du mining du 2026-10-18 (Niches/luminaires/Mining verbatims — table basse relevable).
Rien de ce qui n'est pas mesure n'est annonce : ni taille ouverte, ni nombre de places.

Usage :
    python3 Niches/luminaires/build-media/creer_table_basse_relevable.py [--dry-run]
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

HANDLE = "table-basse-relevable-extensible-rangement"
TITRE = "Table basse relevable et extensible avec coffre de rangement"

DESCRIPTION = """<p>Une <strong>table basse relevable</strong> pour les salons où il n'y a pas la place d'une table à manger. Fermée, c'est une table basse de <strong>100 × 50 cm</strong>. Son plateau se lève à <strong>61,5 cm</strong> du sol pour manger assis dans le canapé, se déplie pour recevoir, et cache un <strong>coffre de rangement</strong> sous le plateau.</p>
<h2>Manger depuis le canapé</h2>
<p>Le plateau monte à hauteur de repas, juste devant vos genoux. Vous dînez devant la télé sans vous pencher au-dessus d'une table basse, et vous la rabaissez quand c'est fini. Ce plateau relevable sert aussi de petit bureau le temps d'un appel ou d'un dossier.</p>
<h2>Une table qui s'agrandit pour recevoir</h2>
<p>Le plateau est fait de deux panneaux reliés par des charnières. Déplié, il agrandit la surface pour un apéritif ou un repas entre amis, puis il se replie sur la table basse. Une table basse extensible et convertible, sans meuble de plus dans la pièce.</p>
<h2>Tout ranger sous le plateau</h2>
<p>Quand le plateau se lève, le coffre apparaît : plaids, télécommandes, magazines, jeux de société. La table basse avec rangement garde le salon dégagé, et tout reste à portée de main.</p>
<h2>Dimensions</h2>
<p>Fermée : <strong>100 cm</strong> de long, <strong>50 cm</strong> de profondeur, <strong>48,5 cm</strong> de haut. Plateau levé : <strong>61,5 cm</strong> du sol. Poids : <strong>27,5 kg</strong>.</p>
<h2>Caractéristiques</h2>
<ul>
<li>Table basse multifonction : fermée, plateau levé, plateau déplié</li>
<li>Plateau relevable sur deux bras en métal, assistés par vérins à gaz (données constructeur)</li>
<li>Plateau en panneau de bois d'ingénierie, décor chêne clair, charnières dorées</li>
<li>Coffre noir sous le plateau, avec compartiments de rangement</li>
<li>Deux pieds en U en métal noir</li>
<li>Charge annoncée par le constructeur : 100 kg</li>
<li>Livrée en kit, à monter soi-même</li>
</ul>"""

PUCES = [
    "Se lève à hauteur de repas, devant le canapé",
    "Un plateau qui se déplie pour recevoir",
    "Un coffre de rangement caché sous le plateau",
    "100 × 50 cm, 48,5 cm de haut fermée",
]

INSTALLATION = [
    "Sortez les panneaux du carton et posez-les à plat, la notice ouverte à côté.",
    "Montez la table en suivant la notice, de préférence à deux.",
    "Levez puis rabaissez le plateau à vide une première fois avant de remplir le coffre.",
]

SEO_TITRE = "Table basse relevable extensible avec rangement | Estrora"
SEO_DESCRIPTION = ("Table basse relevable et extensible : le plateau monte à 61,5 cm pour manger "
                   "depuis le canapé et cache un coffre de rangement. 100 × 50 cm, décor chêne.")

METAFIELDS = [
    {"namespace": "custom", "key": "puces", "type": "list.single_line_text_field",
     "value": json.dumps(PUCES, ensure_ascii=False)},
    {"namespace": "custom", "key": "installation_etapes", "type": "list.single_line_text_field",
     "value": json.dumps(INSTALLATION, ensure_ascii=False)},
    {"namespace": "custom", "key": "sans_offre", "type": "boolean", "value": "true"},
    {"namespace": "custom", "key": "nom_carte", "type": "single_line_text_field",
     "value": "Table basse relevable"},
    {"namespace": "custom", "key": "cote", "type": "single_line_text_field",
     "value": "100 × 50 × 48,5 cm · plateau levé 61,5 cm"},
]

M_CREER = """
mutation($p:ProductCreateInput!){ productCreate(product:$p){
  product{ id handle title status variants(first:5){ nodes{ id price } } }
  userErrors{ field message } } }
"""
M_METAS = """
mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }
"""
M_VARIANTE = """
mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkUpdate(productId:$id, variants:$v){
    productVariants{ id } userErrors{ field message } } }
"""
Q_EXISTE = """query($h:String!){ productByHandle(handle:$h){ id handle status } }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    deja = gql(Q_EXISTE, {"h": HANDLE})["productByHandle"]
    if deja:
        sys.exit("Le produit existe deja : %s (%s)" % (deja["handle"], deja["status"]))

    print(TITRE)
    print("  handle : %s  ·  statut : DRAFT  ·  prix : aucun (0,00 par defaut)" % HANDLE)
    print("  puces  : %s" % PUCES)
    print("  seo    : %s / %s" % (SEO_TITRE, SEO_DESCRIPTION))
    if args.dry_run:
        return

    entree = {
        "handle": HANDLE,
        "title": TITRE,
        "descriptionHtml": DESCRIPTION,
        "vendor": "Estrora",
        "productType": "Mobilier > Tables > Tables basses",
        "status": "DRAFT",
        "tags": ["table basse", "relevable", "extensible", "rangement", "salon",
                 "temu-601105158617610"],
        "seo": {"title": SEO_TITRE, "description": SEO_DESCRIPTION},
    }
    rep = gql(M_CREER, {"p": entree})["productCreate"]
    if rep["userErrors"]:
        sys.exit("productCreate : %s" % rep["userErrors"])
    produit = rep["product"]
    print("cree : %s (%s)" % (produit["handle"], produit["id"]))

    variante = produit["variants"]["nodes"][0]["id"]
    rep = gql(M_VARIANTE, {"id": produit["id"], "v": [{
        "id": variante, "inventoryItem": {"tracked": False}}]})["productVariantsBulkUpdate"]
    if rep["userErrors"]:
        sys.exit("productVariantsBulkUpdate : %s" % rep["userErrors"])

    metas = [dict(m, ownerId=produit["id"]) for m in METAFIELDS]
    rep = gql(M_METAS, {"m": metas})["metafieldsSet"]
    if rep["userErrors"]:
        sys.exit("metafieldsSet : %s" % rep["userErrors"])
    print("metachamps : %s" % [m["key"] for m in rep["metafields"]])


if __name__ == "__main__":
    main()
