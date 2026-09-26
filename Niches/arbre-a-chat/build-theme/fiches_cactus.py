#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les deux fiches du griffoir cactus : base verte et base jute, separees pour le SEO.

  python3 fiches_cactus.py --lire                 etat des deux fiches
  python3 fiches_cactus.py --vert --ecrire        reecrit la fiche importee (DSERS) en fiche verte
  python3 fiches_cactus.py --jute --ecrire        cree la fiche jute et pose ses medias
  python3 fiches_cactus.py --croisement           pose les pastilles de couleur sur les deux

Pourquoi deux fiches et pas deux variantes : une variante ne donne ni URL, ni
titre, ni balise, ni images propres. Deux fiches se referencent chacune sur leur
coloris, et le selecteur du theme (`fiche.couleurs`) les relie visuellement.

Le prix est de 89,90 EUR, fixe par Raji le 2026-09-26. Le cout d'achat DSERS est
de 39,30 EUR. Le plafond public releve le meme jour sur Amazon FR va de 26,22 a
40,99 EUR sur cette forme, PAWZ Road vendant lui-meme sa gamme cactus jusqu'a
89,99 EUR : l'ecart est assume, et aucune copy ne compare un prix.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "cactus_contenu.json").read_text(encoding="utf-8"))
ASSETS = RACINE.parent / "assets"

PRODUIT_VERT = "gid://shopify/Product/15907249258879"   # la fiche importee par DSERS
PUBLICATION_ONLINE = "gid://shopify/Publication/350565990783"
PRIX = "89.90"
COUT = "39.30"
GABARIT = "ch-griffoir"
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")
SPECS_DIMENSIONS = ("Troncs : 83 cm, 58 cm et 33 cm · Base : ronde, 40 cm de diamètre · "
                    "Poids : 3,5 kg. Cotes annoncées par le fabricant.")
SPECS_MATIERES = ("Trois troncs gainés de corde de sisal teintée verte. Têtes de cactus et base "
                  "couvertes de peluche. Une balle suspendue à un cordon.")

MEDIAS = {
    "vert": ("chat-g6-cactus", [
        ("01-packshot-vert.png", "Griffoir cactus à base verte, vue d'ensemble sur fond clair"),
        ("03-salon.png", "Griffoir cactus à base verte posé au sol près d'un canapé"),
        ("04-base.png", "Base ronde verte de 40 cm du griffoir cactus, posée sur un parquet"),
        ("05-sisal.png", "Corde de sisal enroulée sur un tronc du griffoir cactus, détail de matière"),
        ("06-cotes.png", "Cotes du griffoir cactus : troncs de 83, 58 et 33 cm, base de 40 cm, 3,5 kg"),
        ("07-chat.png", "Chat dressé sur ses pattes arrière qui griffe le tronc le plus haut"),
    ]),
    "jute": ("chat-g6-cactus-jute", [
        ("01-packshot-jute.png", "Griffoir cactus à base jute, vue d'ensemble sur fond clair"),
        ("03-salon.png", "Griffoir cactus à base jute posé au sol près d'un canapé"),
        ("04-base.png", "Base ronde jute de 40 cm du griffoir cactus, posée sur un parquet"),
        ("05-sisal.png", "Corde de sisal enroulée sur un tronc du griffoir cactus, détail de matière"),
        ("06-cotes.png", "Cotes du griffoir cactus : troncs de 83, 58 et 33 cm, base de 40 cm, 3,5 kg"),
        ("07-chat.png", "Chat dressé sur ses pattes arrière qui griffe le tronc le plus haut"),
    ]),
}

Q_LIRE = """query($id: ID!){ product(id:$id){ id handle title status templateSuffix
  seo{title description}
  media(first:30){ nodes{ id alt } }
  variants(first:10){ nodes{ id title sku price } }
  metafields(first:40){ nodes{ namespace key } } } }"""

Q_PAR_HANDLE = """query($h: String!){ productByIdentifier(identifier:{handle:$h}){ id handle title } }"""

M_SET = """mutation($input: ProductSetInput!, $sync: Boolean){
  productSet(synchronous: $sync, input: $input){
    product{ id handle title
      media(first:30){ nodes{ id } }
      variants(first:10){ nodes{ id sku price } } }
    userErrors{ field message } } }"""

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }"""

M_COUT = """mutation($id: ID!, $input: InventoryItemInput!){
  inventoryItemUpdate(id:$id, input:$input){ userErrors{ field message } } }"""

M_PUB = """mutation($id: ID!, $input:[PublicationInput!]!){
  publishablePublish(id:$id, input:$input){ userErrors{ field message } } }"""

M_STAGED = """mutation($input:[StagedUploadInput!]!){
  stagedUploadsCreate(input:$input){
    stagedTargets{ url resourceUrl parameters{ name value } }
    userErrors{ field message } } }"""

M_MEDIA = """mutation($id: ID!, $media:[CreateMediaInput!]!){
  productUpdate(product:{id:$id}, media:$media){
    product{ media(first:30){ nodes{ id alt } } } userErrors{ field message } } }"""

M_REORDER = """mutation($id: ID!, $moves:[MoveInput!]!){
  productReorderMedia(id:$id, moves:$moves){ userErrors{ field message } } }"""

M_SUPPR_MEDIA = """mutation($id: ID!, $mediaIds:[ID!]!){
  productDeleteMedia(productId:$id, mediaIds:$mediaIds){
    deletedMediaIds userErrors{ field message } } }"""


def ids_par_handle():
    ids = {}
    for cle in ("vert", "jute"):
        h = CONTENU[cle]["handle"]
        r = gql(Q_PAR_HANDLE, {"h": h})["data"]["productByIdentifier"]
        if r:
            ids[cle] = r["id"]
    return ids


def entree_set(cle, oid=None):
    c = CONTENU[cle]
    entree = {
        "title": c["titre"],
        "handle": c["handle"],
        "descriptionHtml": c["description"],
        "status": "DRAFT",
        "templateSuffix": GABARIT,
        "productType": "Griffoir",
        "vendor": "Chateliers",
        "seo": {"title": c["seo_titre"], "description": c["seo_description"]},
        "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
        "variants": [{
            "optionValues": [{"optionName": "Title", "name": "Default Title"}],
            "price": PRIX,
            "sku": c["sku"],
            "inventoryPolicy": "CONTINUE",
        }],
    }
    if oid:
        entree["id"] = oid
    return entree


def ecrire(cle):
    oid = ids_par_handle().get(cle) or (PRODUIT_VERT if cle == "vert" else None)
    avant = 0
    if oid:
        avant = len(gql(Q_LIRE, {"id": oid})["data"]["product"]["media"]["nodes"])
    d = gql(M_SET, {"input": entree_set(cle, oid), "sync": True})["data"]["productSet"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] productSet : {d['userErrors']}")
    p = d["product"]
    oid = p["id"]
    apres = len(p["media"]["nodes"])
    print(f"  {cle} : {p['handle']}  {len(p['variants']['nodes'])} variante(s) a {PRIX} EUR"
          f"  medias {avant} -> {apres}")

    # Le cout d'achat DSERS se pose sur l'article d'inventaire, pas sur la variante.
    vid = p["variants"]["nodes"][0]["id"]
    q = """query($id: ID!){ productVariant(id:$id){ inventoryItem{ id } } }"""
    iid = gql(q, {"id": vid})["data"]["productVariant"]["inventoryItem"]["id"]
    r = gql(M_COUT, {"id": iid, "input": {"cost": COUT}})["data"]["inventoryItemUpdate"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] cout : {r['userErrors']}")

    r = gql(M_PUB, {"id": oid, "input": [{"publicationId": PUBLICATION_ONLINE}]})["data"]["publishablePublish"]
    if r["userErrors"]:
        print(f"  {cle} publication : {r['userErrors']}")

    metachamps(cle, oid)
    # La fiche importee portait la galerie des DEUX coloris : celle du vert ne
    # garde que ses six vues, sinon elle montre une base que l'acheteur n'aura pas.
    _dossier, ordre = MEDIAS[cle]
    attendus = [a for _n, a in ordre]
    actuels = [m["alt"] for m in gql(Q_LIRE, {"id": oid})["data"]["product"]["media"]["nodes"]]
    if actuels != attendus:
        if actuels:
            ids_media = [m["id"] for m in
                         gql(Q_LIRE, {"id": oid})["data"]["product"]["media"]["nodes"]]
            r = gql(M_SUPPR_MEDIA, {"id": oid, "mediaIds": ids_media})["data"]["productDeleteMedia"]
            if r["userErrors"]:
                sys.exit(f"[{cle}] retrait des medias : {r['userErrors']}")
            print(f"  {cle} : {len(ids_media)} media(s) retire(s)")
        medias(cle, oid)
    return oid


def metachamps(cle, oid):
    c = CONTENU[cle]
    lot = [
        {"ownerId": oid, "namespace": "custom", "key": "h1",
         "type": "single_line_text_field", "value": c["h1"]},
        {"ownerId": oid, "namespace": "global", "key": "title_tag",
         "type": "single_line_text_field", "value": c["seo_titre"]},
        {"ownerId": oid, "namespace": "global", "key": "description_tag",
         "type": "single_line_text_field", "value": c["seo_description"]},
        {"ownerId": oid, "namespace": "fiche", "key": "benefices",
         "type": "multi_line_text_field", "value": "\n".join(c["benefices"])},
        {"ownerId": oid, "namespace": "fiche", "key": "offerts",
         "type": "list.single_line_text_field", "value": json.dumps(["guide"])},
        {"ownerId": oid, "namespace": "fiche", "key": "source_prix",
         "type": "single_line_text_field", "value": SOURCE_PRIX},
        {"ownerId": oid, "namespace": "fiche", "key": "bandes",
         "type": "json", "value": json.dumps(c["bandes"], ensure_ascii=False)},
        {"ownerId": oid, "namespace": "fiche", "key": "paliers",
         "type": "json", "value": json.dumps([{
             "cle": "seul", "nom": "Le griffoir seul",
             "sous_titre": "Trois troncs, une base large",
             "composants": [{"handle": c["handle"], "variante": None, "prix": float(PRIX)}],
             "barre": None, "prix": float(PRIX), "economie": 0.0, "offerts": ["guide"]}],
             ensure_ascii=False)},
        {"ownerId": oid, "namespace": "specs", "key": "dimensions",
         "type": "multi_line_text_field", "value": SPECS_DIMENSIONS},
        {"ownerId": oid, "namespace": "specs", "key": "matieres",
         "type": "multi_line_text_field", "value": SPECS_MATIERES},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "google_product_category",
         "type": "single_line_text_field", "value": "500059"},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "condition",
         "type": "single_line_text_field", "value": "new"},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "custom_product",
         "type": "boolean", "value": "true"},
    ]
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] metachamps : {r['userErrors']}")
    print(f"  {cle} : {len(lot)} metachamps poses")


def stager(chemin, nom_distant):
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


def medias(cle, oid):
    dossier, ordre = MEDIAS[cle]
    media = []
    for nom, alt in ordre:
        src = ASSETS / dossier / nom
        if not src.exists():
            sys.exit(f"[{cle}] image absente : {src}")
        media.append({"originalSource": stager(src, f"ch-g6-{cle}-{Path(nom).stem}.png"),
                      "mediaContentType": "IMAGE", "alt": alt})
    d = gql(M_MEDIA, {"id": oid, "media": media})["data"]["productUpdate"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] medias : {d['userErrors']}")
    par_alt = {n["alt"]: n["id"] for n in d["product"]["media"]["nodes"]}
    moves = [{"id": par_alt[a], "newPosition": str(i)}
             for i, (_n, a) in enumerate(ordre) if a in par_alt]
    r = gql(M_REORDER, {"id": oid, "moves": moves})["data"]["productReorderMedia"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] ordre : {r['userErrors']}")
    print(f"  {cle} : {len(media)} medias poses")


def croisement():
    ids = ids_par_handle()
    manquants = [c for c in ("vert", "jute") if c not in ids]
    if manquants:
        sys.exit(f"fiche absente : {manquants}. Les ecrire avant le croisement.")
    refs = [ids["vert"], ids["jute"]]
    lot = []
    for cle in ("vert", "jute"):
        lot += [
            {"ownerId": ids[cle], "namespace": "fiche", "key": "couleurs",
             "type": "list.product_reference", "value": json.dumps(refs)},
            {"ownerId": ids[cle], "namespace": "fiche", "key": "couleur_nom",
             "type": "single_line_text_field", "value": CONTENU[cle]["couleur_nom"]},
            {"ownerId": ids[cle], "namespace": "fiche", "key": "couleur_hex",
             "type": "single_line_text_field", "value": CONTENU[cle]["couleur_hex"]},
        ]
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"croisement : {r['userErrors']}")
    print(f"  croisement pose sur {len(refs)} fiches")


def lire():
    ids = ids_par_handle()
    if not ids:
        ids = {"vert": PRODUIT_VERT}
    for cle, oid in ids.items():
        p = gql(Q_LIRE, {"id": oid})["data"]["product"]
        cles = sorted(f"{m['namespace']}.{m['key']}" for m in p["metafields"]["nodes"])
        print(f"{cle:5s} {p['handle']}")
        print(f"      {p['status']}  gabarit={p['templateSuffix']}  "
              f"{len(p['media']['nodes'])} medias")
        print(f"      titre : {p['title']}")
        print(f"      seo   : {(p['seo'] or {}).get('title')}")
        for v in p["variants"]["nodes"]:
            print(f"      variante {v['title']}  {v['price']} EUR  sku={v['sku']}")
        print(f"      metachamps : {', '.join(cles)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--croisement" in a:
        croisement()
    elif "--ecrire" in a:
        for cle in ("vert", "jute"):
            if f"--{cle}" in a:
                ecrire(cle)
    else:
        lire()
