#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Declinaison couleur du poteau de rechange : derivations pures et ecritures Shopify.

  python3 couleurs_poteau.py --definitions  cree les definitions fiche.couleur*
  python3 couleurs_poteau.py --produits     cree les 3 produits DRAFT (idempotent)
  python3 couleurs_poteau.py --medias       televerse et attache les visuels, dans l'ordre
  python3 couleurs_poteau.py --metachamps   ecrit fiche.*, specs.*, seo et le croisement couleur
  python3 couleurs_poteau.py --lire         relit l'etat des 4 fiches

Le fournisseur 1005006319086043 vend quatre fibres de gaine sous une seule option
« Couleur ». Le jute n'en est pas une : c'est une autre fibre, au toron plus gros.
Sa fiche dit jute, jamais sisal. Voir le plan du 2026-09-12.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from shopify import gql  # noqa: E402  helper existant du build

RACINE = Path(__file__).parent
CONTENU = RACINE / "couleurs_contenu.json"

A_CREER = ["vert", "brun", "jute"]
TOUTES = ["ecru", "vert", "brun", "jute"]

PRIX = {1: "14.90", 2: "27.90", 4: "49.90"}
FORMULES = {1: "À l'unité", 2: "Lot de 2", 4: "Lot de 4"}

PRODUIT_ECRU = "gid://shopify/Product/15867957969279"
COLLECTION_PIECES = "gid://shopify/Collection/703664521599"
PUBLICATION_ONLINE = "gid://shopify/Publication/350565990783"
REF_FOURNISSEUR = "1005006319086043"
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")

# Regle Raji du 2026-08-31, reprise de build_fiches_categories.py:74.
BLOCS_INTERDITS = ("Ce que nous ne savons pas encore", "Ce qu'il a")


def COULEURS():
    return json.loads(CONTENU.read_text(encoding="utf-8"))


def handle_de(cle):
    if cle == "ecru":
        return "poteau-sisal-de-rechange"
    if cle == "jute":
        return "poteau-jute-de-rechange"
    return f"poteau-sisal-de-rechange-{cle}"


def sku_de(cle, lot):
    base = f"CHAT-P1-POTEAU-{cle.upper()}"
    return base if lot == 1 else f"{base}-X{lot}"


def titre_de(cle):
    return COULEURS()[cle]["titre"]


def verifie_copy(texte, ou=""):
    """Garde-fou de copy publique. Leve plutot que de laisser passer.

    Trois regles, toutes decidees par Raji : les deux blocs bannis du 2026-08-31,
    le tiret cadratin, et l'asterisque dont la legende n'existe plus depuis le
    2026-08-31 non plus.
    """
    for bloc in BLOCS_INTERDITS:
        if bloc.lower() in texte.lower():
            raise SystemExit(f"REFUS : bloc interdit « {bloc} » dans {ou}")
    if "—" in texte:
        raise SystemExit(f"REFUS : tiret cadratin dans {ou}")
    if "*" in texte:
        raise SystemExit(f"REFUS : asterisque dans {ou}")
    return texte


# ---------------------------------------------------------------- definitions

DEFINITIONS = [
    ("couleurs", "Couleurs disponibles", "list.product_reference",
     "Les fiches de la meme piece dans les autres fibres de gaine, soi-meme inclus, "
     "dans l'ordre d'affichage du selecteur."),
    ("couleur_nom", "Nom de la couleur", "single_line_text_field",
     "Libelle de la pastille : Ecru, Vert, Brun, Jute."),
    ("couleur_hex", "Teinte de la pastille", "single_line_text_field",
     "Couleur du rond affiche dans le selecteur, en hexadecimal."),
]

M_DEF = """
mutation($d: MetafieldDefinitionInput!) {
  metafieldDefinitionCreate(definition: $d) {
    createdDefinition { id key }
    userErrors { field message code }
  }
}"""


def definitions():
    for key, nom, typ, desc in DEFINITIONS:
        r = gql(M_DEF, {"d": {"name": nom, "namespace": "fiche", "key": key,
                              "description": desc, "type": typ, "ownerType": "PRODUCT"}})
        d = r["data"]["metafieldDefinitionCreate"]
        # TAKEN : la definition existe deja, c'est le cas nominal d'une relance.
        errs = [e for e in d["userErrors"] if e.get("code") != "TAKEN"]
        if errs:
            print(f"  ERREUR {key} : {errs}")
        else:
            print(f"  ok {key}")


# ------------------------------------------------------------------- produits

PSET = """mutation($input: ProductSetInput!) {
  productSet(input: $input) { product { id handle } userErrors { field message } }
}"""

PPUB = """mutation($id: ID!, $input: [PublicationInput!]!) {
  publishablePublish(id: $id, input: $input) { userErrors { field message } }
}"""


def majuscule(texte):
    return texte[0].upper() + texte[1:]


def description_de(cle, c):
    """Description HTML : accroche differenciee, puis le tronc commun de la piece.

    Le tronc reprend mot pour mot la fiche ecrue deja en ligne, a ceci pres que
    « sisal » y est remplace par la fibre reelle : le jute n'est pas du sisal.
    """
    gaine = c["gaine"]
    return (
        f"<p>{c['accroche']}</p>"
        "<h3>Ce que vous recevez</h3><ul>\n"
        f"<li>{majuscule(gaine)} enroulée serré sur toute la longueur</li>\n"
        "<li>Un insert fileté M8 à chaque extrémité</li>\n"
        "<li>Vis fournies : une M8 de 3,5 cm et une tige double filetage de 7 cm</li>\n"
        "<li>6,5 cm de diamètre</li>\n"
        "<li>Disponible à l'unité, par 2 ou par 4</li>\n"
        "</ul>"
        "<h3>Pourquoi cette pièce existe</h3>"
        "<p>Un arbre qu'on jette quand la corde est mangée est un meuble jetable. "
        "Les pièces d'usure vendues à l'unité, c'est la différence entre un achat "
        "et un abonnement déguisé.</p>"
        "<h3>Avant de commander</h3>"
        "<p>Cette pièce est prévue pour Le Massif. Sur un autre arbre, mesurez le diamètre "
        "du poteau et son entraxe, puis écrivez-nous à "
        "<a href=\"mailto:contact@chateliers.com\">contact@chateliers.com</a> : "
        "nous préférons ne pas vendre plutôt que mal vendre.</p>"
        f"<h2>La pièce d'usure de votre arbre à chat, en {c['fibre']}</h2>"
        f"<p>{majuscule(gaine)}, insert fileté M8 à chaque extrémité, vis fournies, "
        "6,5 cm de diamètre : le poteau de rechange se change en deux vis et cinq minutes. "
        "Disponible à l'unité, par 2 ou par 4.</p>"
        "<h3>Prévu pour Le Massif, vérifiable ailleurs</h3>"
        "<p>Sur un autre arbre, mesurez le diamètre du poteau et son entraxe avant de "
        "commander, puis écrivez-nous : nous préférons ne pas vendre plutôt que mal vendre.</p>"
    )


Q_PAR_HANDLE = """query($h: String!) {
  productByIdentifier(identifier: {handle: $h}) { id }
}"""


def id_par_handle(handle):
    """L'identifiant d'un produit, ou None. Passe par le handle, jamais par la recherche.

    `products(query: "...")` s'appuie sur un index qui met plusieurs minutes a voir
    un produit neuf : une fiche creee a l'instant en est absente, ce qui ferait
    croire a un echec. `productByIdentifier` lit la donnee, pas l'index.
    """
    n = gql(Q_PAR_HANDLE, {"h": handle})["data"]["productByIdentifier"]
    return n["id"] if n else None


def ids_par_handle():
    return {h: i for h in (handle_de(k) for k in TOUTES)
            if (i := id_par_handle(h))}


def produits():
    contenu = COULEURS()
    for cle in A_CREER:
        c = contenu[cle]
        html = verifie_copy(description_de(cle, c), f"description {cle}")
        entree = {
            "title": verifie_copy(c["titre"], f"titre {cle}"),
            "handle": handle_de(cle),
            "descriptionHtml": html,
            "vendor": "Chateliers",
            "productType": "Pièce de rechange",
            "status": "DRAFT",
            "templateSuffix": "ch-piece",
            "collections": [COLLECTION_PIECES],
            "seo": {"title": c["seo_titre"], "description": c["seo_description"]},
            "productOptions": [{"name": "Formule", "values": [
                {"name": FORMULES[1]}, {"name": FORMULES[2]}, {"name": FORMULES[4]}]}],
            "variants": [
                {"optionValues": [{"optionName": "Formule", "name": FORMULES[lot]}],
                 "price": PRIX[lot], "sku": sku_de(cle, lot)}
                for lot in (1, 2, 4)
            ],
        }
        # productSet CREE par defaut : sans `id`, une relance echoue sur
        # « Handle already in use ». On resout donc le produit existant d'abord,
        # ce qui transforme la relance en mise a jour.
        existant = id_par_handle(entree["handle"])
        if existant:
            entree["id"] = existant
        d = gql(PSET, {"input": entree})["data"]["productSet"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] productSet : {d['userErrors']}")
        pid = d["product"]["id"]
        print(f"  ok {cle} : {d['product']['handle']}  {pid}")
        errs = gql(PPUB, {"id": pid, "input": [
            {"publicationId": PUBLICATION_ONLINE}]})["data"]["publishablePublish"]["userErrors"]
        if errs:
            sys.exit(f"[{cle}] publication : {errs}")


def lire():
    q = """{ products(first: 60, query: "poteau") { nodes { handle status
      metafields(first: 20, namespace: "fiche") { nodes { key } } } } }"""
    for n in gql(q)["data"]["products"]["nodes"]:
        cles = sorted(m["key"] for m in n["metafields"]["nodes"])
        print(f"{n['handle'][:44]:45} {n['status']:7} {cles}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--definitions" in a:
        definitions()
    if "--produits" in a:
        produits()
    if "--lire" in a or not a:
        lire()
