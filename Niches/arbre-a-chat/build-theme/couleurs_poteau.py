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


# --------------------------------------------------------------------- medias
# (nom du fichier, origine, gabarit d'alt). L'origine dit ou lire :
#   "neuf" -> assets/chat-p1-poteau-<couleur>/<nom>
#   "ecru" -> assets/chat-p1-poteau/<nom>, le chemin peut porter un sous-dossier
# L'ORDRE EST CONTRACTUEL : fiche.bandes pointe ses images par indice.
ORDRE_MEDIAS = [
    ("01-packshot.png", "neuf", "Poteau de rechange {en} et sa visserie, vue d'ensemble sur fond neutre"),
    ("06-chat.png", "neuf", "Chat qui griffe le poteau de rechange {en} remonté sur son arbre"),
    ("02-cinq-minutes.png", "ecru", "Le poteau usé se dévisse, le poteau neuf prend sa place"),
    ("sources/02a-use.png", "ecru", "Corde effilochée du poteau usé, dévissée au tournevis par son insert du haut"),
    ("02b-neuf.png", "neuf", "Le poteau neuf {en}, corde enroulée serré, vissé à la place de l'ancien"),
    ("03-insert.png", "ecru", "Insert fileté M8 à l'extrémité du poteau et sa tige en acier"),
    ("04-sisal.png", "neuf", "Corde {de} enroulée serré sur le poteau, détail de matière"),
    ("05-cotes.png", "neuf", "Cotes du poteau de rechange : 6,5 cm de diamètre, insert M8, vis fournies"),
]

M_STAGED = """
mutation($input: [StagedUploadInput!]!) {
  stagedUploadsCreate(input: $input) {
    stagedTargets { url resourceUrl parameters { name value } }
    userErrors { field message }
  }
}"""

M_MEDIA = """mutation($id: ID!, $media: [CreateMediaInput!]!) {
  productUpdate(product: {id: $id}, media: $media) {
    product { id media(first: 20) { nodes { id alt } } }
    userErrors { field message }
  }
}"""

M_REORDER = """mutation($id: ID!, $moves: [MoveInput!]!) {
  productReorderMedia(id: $id, moves: $moves) { userErrors { field message } }
}"""


def matiere_de(c):
    """« sisal vert », « sisal brun », mais « jute » tout court.

    Le jute est une fibre, pas une teinte : son nom de couleur et sa fibre sont
    le meme mot, et les coller donnerait « corde de jute jute ».
    """
    if c["fibre"] == c["nom"].lower():
        return c["fibre"]
    return f"{c['fibre']} {c['nom'].lower()}"


def stager(chemin, nom_distant):
    """Depose un fichier sur le stockage temporaire Shopify, rend son resourceUrl.

    On NE PASSE PAS par televerser_images.televerser : celui-ci vise Files et
    refuse tout fichier au-dela de 250 Ko (regle des images de section). Un
    packshot produit pese 1,5 a 2,8 Mo, il serait rejete des le premier envoi.
    """
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    d = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/png",
                                  "resource": "IMAGE", "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(p["name"], p["value"]) for p in cible["parameters"]],
               nom_distant, octets, "image/png")
    return cible["resourceUrl"]


def televerser_bande(cle, c):
    """L'image « ce que vous recevez » de la bande, carree, WebP sous 250 Ko."""
    from PIL import Image
    from televerser_images import televerser
    src = RACINE.parent / "assets" / f"chat-p1-poteau-{cle}" / "01-packshot.png"
    out = RACINE.parent / "assets" / "sections" / f"ch-p1-contenu-{cle}.webp"
    out.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGB")
    cote = min(im.width, im.height)
    x, y = (im.width - cote) // 2, (im.height - cote) // 2
    im = im.crop((x, y, x + cote, y + cote)).resize((1200, 1200), Image.LANCZOS)
    for q in (82, 78, 72, 66):
        im.save(out, "WEBP", quality=q, method=6)
        if out.stat().st_size <= 250 * 1024:
            break
    alt = (f"Poteau gaine de {c['fibre']} {c['nom'].lower()}, ses inserts "
           "et sa visserie, poses a plat")
    url, _fid = televerser(out, alt)
    return url


def medias():
    contenu = COULEURS()
    ids = ids_par_handle()
    urls_contenu = {}
    for cle in A_CREER:
        c = contenu[cle]
        oid = ids[handle_de(cle)]
        dossier_neuf = RACINE.parent / "assets" / f"chat-p1-poteau-{cle}"
        dossier_ecru = RACINE.parent / "assets" / "chat-p1-poteau"
        media = []
        for nom, origine, gabarit_alt in ORDRE_MEDIAS:
            src = (dossier_neuf if origine == "neuf" else dossier_ecru) / nom
            if not src.exists():
                sys.exit(f"absent : {src}")
            alt = gabarit_alt.format(en=f"en {matiere_de(c)}", de=f"de {matiere_de(c)}")
            # Path(nom).stem, pas nom.replace : « sources/02a-use.png » porte un
            # separateur qui ferait un nom de fichier distant invalide.
            nom_distant = f"ch-p1-{cle}-{Path(nom).stem}.png"
            media.append({"originalSource": stager(src, nom_distant),
                          "mediaContentType": "IMAGE", "alt": alt})
        d = gql(M_MEDIA, {"id": oid, "media": media})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] medias : {d['userErrors']}")
        noeuds = d["product"]["media"]["nodes"]
        print(f"  {cle} : {len(noeuds)} medias")
        # Shopify ne garantit pas l'ordre d'insertion : on le force.
        attendu = [m["alt"] for m in media]
        par_alt = {n["alt"]: n["id"] for n in noeuds}
        moves = [{"id": par_alt[a], "newPosition": str(i)}
                 for i, a in enumerate(attendu) if a in par_alt]
        r = gql(M_REORDER, {"id": oid, "moves": moves})["data"]["productReorderMedia"]
        if r["userErrors"]:
            sys.exit(f"[{cle}] ordre : {r['userErrors']}")
        urls_contenu[cle] = televerser_bande(cle, c)
    (RACINE / "urls_contenu.json").write_text(
        json.dumps(urls_contenu, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  urls_contenu.json ecrit : {sorted(urls_contenu)}")


# ----------------------------------------------------------------- metachamps

M_SET = """
mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) { metafields { key namespace } userErrors { field message } }
}"""


def lire_bandes_ecru():
    q = """{ productByIdentifier(identifier:{handle:"poteau-sisal-de-rechange"}) {
      metafield(namespace:"fiche", key:"bandes"){ value } } }"""
    return json.loads(gql(q)["data"]["productByIdentifier"]["metafield"]["value"])


def bandes_de(cle, c, bandes_ecru, url_contenu):
    """Reprend les 5 bandes de la fiche ecrue, et n'en change que ce que la fibre change."""
    import copy
    b = copy.deepcopy(bandes_ecru)
    gaine = c["gaine"]
    # bande 0, colonnes : titre et chapo differencies, sinon les 4 fiches se clonent
    b[0]["titre"] = c["bande_titre"]
    b[0]["chapo"] = c["bande_chapo"]
    b[0]["colonnes"][1][1] = f"La {gaine}. C'est elle qui prend les griffes, donc elle qui part."
    # bande 1, ce que vous recevez : la gaine, l'image dediee
    b[1]["titre"] = f"Un poteau gainé de {c['fibre']}, ses inserts et sa visserie"
    b[1]["chapo"] = (f"La {gaine} est enroulée serré sur toute la longueur. "
                     "Aux deux extrémités, un insert fileté M8 reçoit soit la vis courte, "
                     "soit la tige à double filetage, selon la position du poteau sur l'arbre.")
    for ligne in b[1]["specs"]:
        if ligne[0] == "Gaine":
            ligne[1] = gaine
    b[1]["src"] = url_contenu
    b[1]["alt"] = (f"Poteau gaine de {c['fibre']} {c['nom'].lower()}, ses inserts "
                   "et sa visserie, poses a plat")
    # bande 3, faq
    b[3]["titre"] = f"Trois questions sur ce poteau de rechange en {c['fibre']}"
    # bande 4, signature
    b[4]["titre"] = f"La {gaine} s'use, l'arbre reste."
    return b


def metachamps():
    contenu = COULEURS()
    ids = ids_par_handle()
    bandes_ecru = lire_bandes_ecru()
    urls_contenu = json.loads((RACINE / "urls_contenu.json").read_text(encoding="utf-8"))
    refs = [ids[handle_de(k)] for k in TOUTES if handle_de(k) in ids]
    lot = []
    # les 4 fiches recoivent le croisement de couleurs, l'ecrue comprise :
    # c'est ce qui fait apparaitre la rangee sur la page deja en ligne.
    for cle in TOUTES:
        h = handle_de(cle)
        if h not in ids:
            print(f"  ABSENT {h}")
            continue
        oid = ids[h]
        lot += [
            {"ownerId": oid, "namespace": "fiche", "key": "couleurs",
             "type": "list.product_reference", "value": json.dumps(refs)},
            {"ownerId": oid, "namespace": "fiche", "key": "couleur_nom",
             "type": "single_line_text_field", "value": contenu[cle]["nom"]},
            {"ownerId": oid, "namespace": "fiche", "key": "couleur_hex",
             "type": "single_line_text_field", "value": contenu[cle]["hex"]},
        ]
    # les 3 nouvelles recoivent le reste
    for cle in A_CREER:
        c = contenu[cle]
        oid = ids[handle_de(cle)]
        bandes = bandes_de(cle, c, bandes_ecru, urls_contenu[cle])
        verifie_copy(json.dumps(bandes, ensure_ascii=False), f"bandes {cle}")
        lot += [
            {"ownerId": oid, "namespace": "fiche", "key": "benefices",
             "type": "multi_line_text_field", "value": "\n".join(c["benefices"])},
            {"ownerId": oid, "namespace": "fiche", "key": "offerts",
             "type": "list.single_line_text_field", "value": json.dumps(["guide"])},
            {"ownerId": oid, "namespace": "fiche", "key": "source_prix",
             "type": "single_line_text_field", "value": SOURCE_PRIX},
            {"ownerId": oid, "namespace": "fiche", "key": "bandes",
             "type": "json", "value": json.dumps(bandes, ensure_ascii=False)},
            {"ownerId": oid, "namespace": "specs", "key": "dimensions",
             "type": "multi_line_text_field",
             "value": ("Diamètre : 6,5 cm · Insert fileté M8 à chaque extrémité · "
                       "Visserie fournie : une vis M8 de 3,5 cm et une tige double "
                       "filetage de 7 cm. Cotes annoncées par le fabricant.")},
            {"ownerId": oid, "namespace": "specs", "key": "matieres",
             "type": "multi_line_text_field", "value": c["matieres"]},
            {"ownerId": oid, "namespace": "custom", "key": "h1",
             "type": "single_line_text_field", "value": c["h1"]},
            {"ownerId": oid, "namespace": "sourcing", "key": "aliexpress_ref",
             "type": "single_line_text_field", "value": REF_FOURNISSEUR},
            {"ownerId": oid, "namespace": "mm-google-shopping",
             "key": "google_product_category",
             "type": "single_line_text_field", "value": "500059"},
            {"ownerId": oid, "namespace": "mm-google-shopping", "key": "condition",
             "type": "single_line_text_field", "value": "new"},
            {"ownerId": oid, "namespace": "mm-google-shopping", "key": "custom_product",
             "type": "boolean", "value": "true"},
        ]
    ecrits = 0
    for i in range(0, len(lot), 25):
        d = gql(M_SET, {"m": lot[i:i + 25]})["data"]["metafieldsSet"]
        if d["userErrors"]:
            sys.exit(f"  ERREURS {d['userErrors']}")
        ecrits += len(d["metafields"])
    print(f"  {ecrits} metachamp(s) ecrit(s) sur {len(lot)} envoyes")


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
    if "--medias" in a:
        medias()
    if "--metachamps" in a:
        metachamps()
    if "--lire" in a or not a:
        lire()
