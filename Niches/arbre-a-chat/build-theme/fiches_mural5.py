#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les deux fiches de l'ensemble mural 5 pieces (PAWZ Road AMT0379), en DRAFT.

  python3 fiches_mural5.py --lire                    ce qui est en ligne
  python3 fiches_mural5.py --ecrire --clair          ecrit une fiche
  python3 fiches_mural5.py --ecrire --noir
  python3 fiches_mural5.py --collection              les ajoute aux Arbres muraux
  python3 fiches_mural5.py --croisement              pose les pastilles de couleur
  python3 fiches_mural5.py --activer                passe les deux fiches en ACTIVE

Deux coloris, deux fiches, un seul produit fournisseur. Le croisement passe par
`fiche.couleurs`, `fiche.couleur_nom` et `fiche.couleur_hex`, que
`sections/ch-fiche-produit.liquid` rend deja en pastilles cliquables, desktop et
mobile, sans aucune retouche de theme. Une pastille ne rend que si sa fiche est
disponible : tant que les deux sont en DRAFT, rien ne s'affiche, et c'est voulu.

Les bandes de `mural5_contenu.json` portent le NOM de leur image, pas son URL :
la resolution se fait ici, depuis `urls_mural5.json`. Une image absente arrete
l'ecriture au lieu de laisser un trou dans la page.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "mural5_contenu.json").read_text(encoding="utf-8"))
URLS_FICHIER = RACINE / "urls_mural5.json"
ASSETS = RACINE.parent / "assets"

PUBLICATION_ONLINE = "gid://shopify/Publication/350565990783"
COLLECTION_MURAUX = "gid://shopify/Collection/703664488831"
PRIX = "149.00"
COUT = "67.69"
GABARIT = "ch-mural"
REF_ALIEXPRESS = "1005012613233403"
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")
SPECS_DIMENSIONS = (
    "Grande plateforme : 84 × 30 cm · Perchoir : 42 × 30 cm · Plateau du poteau : 30 × 20 cm · "
    "Poteau de sisal : 64 cm · Corde d'escalade : 45 cm · Escalier : deux marches de 30 × 20 cm, "
    "montant de 22 cm · Tapis à griffer : 42 × 30 cm · Charge annoncée : 18 kg · "
    "Poids de l'ensemble : 8,2 kg · Colis : 43,5 × 31,5 × 18,5 cm. "
    "Cotes annoncées par le fabricant, qui annonce une tolérance de 2 à 3 cm. Le montage étant "
    "libre, aucune hauteur totale n'est publiée.")
SPECS_MATIERES = (
    "Panneaux de bois et équerres métalliques noires. Coussins en peluche amovibles, lavables en "
    "machine. Vis et chevilles pour cloison sèche fournies, perceuse non fournie. "
    "Le fabricant annonce du bois, sans préciser l'essence : nous n'en nommons donc aucune. "
    "Bois clair : contreplaqué clair, poteau en sisal naturel écru, tapis en sisal écru, marches "
    "en feutre beige. Noir : panneaux teintés brun foncé à chant de contreplaqué clair, poteau "
    "gainé de sisal teinté noir, tapis en sisal écru bordé de noir, marches en feutre gris foncé.")

MEDIAS = {
    "clair": ("chat-m4-mural5-clair", [
        ("01-packshot.png",
         "Ensemble mural pour chat en bois clair, les cinq pièces sur fond clair"),
        ("02-mur-habite.png",
         "Ensemble mural en bois clair fixé au-dessus d'un canapé, un chat couché sur la grande plateforme"),
        ("03-plateforme.png",
         "Grande plateforme de 84 cm en bois clair et son coussin en peluche écrue"),
        ("04-fixation.png",
         "Équerres métalliques vissées sous une plateforme en bois clair, sol dégagé dessous"),
        ("05-sisal.png",
         "Poteau et tapis en sisal naturel écru du modèle bois clair, détail de matière"),
        ("06-chat.png",
         "Chat en train de monter les deux marches de l'escalier mural en bois clair"),
        ("07-cotes.png",
         "Les neuf cotes de l'ensemble mural en bois clair, sous une photo des cinq pièces"),
    ]),
    "noir": ("chat-m4-mural5-noir", [
        ("01-packshot.png",
         "Ensemble mural pour chat en bois brun foncé et noir, les cinq pièces sur fond clair"),
        ("02-mur-habite.png",
         "Ensemble mural noir fixé sur un grand mur clair, un chat couché sur la grande plateforme"),
        ("03-plateforme.png",
         "Grande plateforme de 84 cm en bois brun foncé et son coussin en peluche noire"),
        ("04-fixation.png",
         "Équerres métalliques vissées sous une plateforme noire, sol dégagé dessous"),
        ("05-sisal.png",
         "Poteau en sisal teinté noir et tapis en sisal écru bordé de noir, détail de matière"),
        ("06-chat.png",
         "Chat en train de monter les deux marches de l'escalier mural noir"),
        ("07-cotes.png",
         "Les neuf cotes de l'ensemble mural noir, sous une photo des cinq pièces"),
    ]),
}

Q_LIRE = """query($id: ID!){ product(id:$id){ id handle title status templateSuffix
  seo{ title description }
  media(first:30){ nodes{ id alt } }
  variants(first:5){ nodes{ id title price sku inventoryItem{ id unitCost{ amount } } } }
  metafields(first:40){ nodes{ namespace key } } } }"""

Q_PAR_HANDLE = """query($h: String!){
  productByIdentifier(identifier:{handle:$h}){ id handle title } }"""

M_SET = """mutation($input: ProductSetInput!, $sync: Boolean){
  productSet(input:$input, synchronous:$sync){
    product{ id handle status
      media(first:30){ nodes{ id alt } }
      variants(first:5){ nodes{ id title price sku } } }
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

M_COLL = """mutation($id: ID!, $ids:[ID!]!){
  collectionAddProducts(id:$id, productIds:$ids){
    collection{ id productsCount{ count } } userErrors{ field message } } }"""


def urls():
    if not URLS_FICHIER.exists():
        sys.exit(f"{URLS_FICHIER.name} absent : lancer bandes_mural5.py --televerser d'abord.")
    return json.loads(URLS_FICHIER.read_text(encoding="utf-8"))


def bandes_resolues(cle):
    """Remplace le nom d'image de chaque bande par son URL servie depuis Files."""
    table = urls()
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


def ids_par_handle():
    ids = {}
    for cle in ("clair", "noir"):
        r = gql(Q_PAR_HANDLE, {"h": CONTENU[cle]["handle"]})["data"]["productByIdentifier"]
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
        "productType": "Arbre mural",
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


def stager(chemin, nom_distant):
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    d = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/png",
                                  "resource": "IMAGE",
                                  "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(p["name"], p["value"]) for p in cible["parameters"]],
               nom_distant, octets, "image/png")
    return cible["resourceUrl"]


def medias(cle, oid):
    dossier, ordre = MEDIAS[cle]
    lot = []
    for nom, alt in ordre:
        src = ASSETS / dossier / nom
        if not src.exists():
            sys.exit(f"[{cle}] image absente : {src}")
        lot.append({"originalSource": stager(src, f"ch-m4-{cle}-{Path(nom).stem}.png"),
                    "mediaContentType": "IMAGE", "alt": alt})
    d = gql(M_MEDIA, {"id": oid, "media": lot})["data"]["productUpdate"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] medias : {d['userErrors']}")
    par_alt = {n["alt"]: n["id"] for n in d["product"]["media"]["nodes"]}
    moves = [{"id": par_alt[a], "newPosition": str(i)}
             for i, (_n, a) in enumerate(ordre) if a in par_alt]
    r = gql(M_REORDER, {"id": oid, "moves": moves})["data"]["productReorderMedia"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] ordre des medias : {r['userErrors']}")
    print(f"  {cle} : {len(lot)} medias poses")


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
         "type": "list.single_line_text_field", "value": json.dumps(["guide", "chevilles"])},
        {"ownerId": oid, "namespace": "fiche", "key": "source_prix",
         "type": "single_line_text_field", "value": SOURCE_PRIX},
        {"ownerId": oid, "namespace": "fiche", "key": "bandes",
         "type": "json", "value": json.dumps(bandes_resolues(cle), ensure_ascii=False)},
        {"ownerId": oid, "namespace": "fiche", "key": "paliers",
         "type": "json", "value": json.dumps([{
             "cle": "seul", "nom": "L'ensemble seul",
             "sous_titre": "Les cinq pièces, montage libre",
             "composants": [{"handle": c["handle"], "variante": None, "prix": float(PRIX)}],
             "barre": None, "prix": float(PRIX), "economie": 0.0,
             "offerts": ["guide", "chevilles"]}], ensure_ascii=False)},
        {"ownerId": oid, "namespace": "specs", "key": "dimensions",
         "type": "multi_line_text_field", "value": SPECS_DIMENSIONS},
        {"ownerId": oid, "namespace": "specs", "key": "matieres",
         "type": "multi_line_text_field", "value": SPECS_MATIERES},
        {"ownerId": oid, "namespace": "sourcing", "key": "aliexpress_ref",
         "type": "single_line_text_field", "value": REF_ALIEXPRESS},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "google_product_category",
         "type": "single_line_text_field", "value": "4997"},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "condition",
         "type": "single_line_text_field", "value": "new"},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "custom_product",
         "type": "boolean", "value": "true"},
    ]
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] metachamps : {r['userErrors']}")
    print(f"  {cle} : {len(lot)} metachamps poses")


def ecrire(cle):
    # productSet n'est pas idempotent sans `id` : la relance meurt sur le handle.
    # On relit donc toujours l'identifiant avant d'ecrire.
    oid = ids_par_handle().get(cle)
    d = gql(M_SET, {"input": entree_set(cle, oid), "sync": True})["data"]["productSet"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] productSet : {d['userErrors']}")
    p = d["product"]
    oid = p["id"]
    print(f"  {cle} : {p['handle']}  {p['status']}  "
          f"{len(p['variants']['nodes'])} variante(s) a {PRIX} EUR")

    # Le cout d'achat se pose sur l'article d'inventaire, pas sur la variante.
    vid = p["variants"]["nodes"][0]["id"]
    q = """query($id: ID!){ productVariant(id:$id){ inventoryItem{ id } } }"""
    iid = gql(q, {"id": vid})["data"]["productVariant"]["inventoryItem"]["id"]
    r = gql(M_COUT, {"id": iid, "input": {"cost": COUT}})["data"]["inventoryItemUpdate"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] cout : {r['userErrors']}")

    r = gql(M_PUB, {"id": oid,
                    "input": [{"publicationId": PUBLICATION_ONLINE}]})["data"]["publishablePublish"]
    if r["userErrors"]:
        print(f"  {cle} publication : {r['userErrors']}")

    metachamps(cle, oid)

    _dossier, ordre = MEDIAS[cle]
    attendus = [a for _n, a in ordre]
    actuels = [m["alt"] for m in gql(Q_LIRE, {"id": oid})["data"]["product"]["media"]["nodes"]]
    if actuels != attendus:
        if actuels:
            ids_media = [m["id"] for m in
                         gql(Q_LIRE, {"id": oid})["data"]["product"]["media"]["nodes"]]
            supp = """mutation($id: ID!, $mediaIds:[ID!]!){
              productDeleteMedia(productId:$id, mediaIds:$mediaIds){
                deletedMediaIds userErrors{ field message } } }"""
            r = gql(supp, {"id": oid, "mediaIds": ids_media})["data"]["productDeleteMedia"]
            if r["userErrors"]:
                sys.exit(f"[{cle}] retrait des medias : {r['userErrors']}")
            print(f"  {cle} : {len(ids_media)} media(s) retire(s)")
        medias(cle, oid)
    return oid


def collection():
    ids = ids_par_handle()
    manquants = [c for c in ("clair", "noir") if c not in ids]
    if manquants:
        sys.exit(f"fiche absente : {manquants}. Les ecrire avant la collection.")
    d = gql(M_COLL, {"id": COLLECTION_MURAUX,
                     "ids": [ids["clair"], ids["noir"]]})["data"]["collectionAddProducts"]
    if d["userErrors"]:
        sys.exit(f"collection : {d['userErrors']}")
    # Le compteur rendu PAR la mutation est en retard sur l'ajout : le 27/09 il
    # annonçait encore 3 alors que les deux fiches venaient d'entrer. Un controle
    # qui lit la reponse de sa propre ecriture ne controle rien : on relit la
    # collection, et on verifie que les deux handles y sont.
    q = """query($id: ID!){ collection(id:$id){ productsCount{ count }
      products(first:50){ nodes{ handle } } } }"""
    c = gql(q, {"id": COLLECTION_MURAUX})["data"]["collection"]
    dedans = {n["handle"] for n in c["products"]["nodes"]}
    absents = [CONTENU[k]["handle"] for k in ("clair", "noir")
               if CONTENU[k]["handle"] not in dedans]
    if absents:
        sys.exit(f"collection : {absents} ne sont pas dans les Arbres muraux apres l'ajout")
    print(f"  collection Arbres muraux : {c['productsCount']['count']} produits, "
          f"les deux fiches sont dedans")


def croisement():
    ids = ids_par_handle()
    manquants = [c for c in ("clair", "noir") if c not in ids]
    if manquants:
        sys.exit(f"fiche absente : {manquants}. Les ecrire avant le croisement.")
    refs = [ids["clair"], ids["noir"]]        # l'ordre des pastilles sur la fiche
    lot = []
    for cle in ("clair", "noir"):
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
    print(f"  croisement pose sur les {len(refs)} fiches, ordre clair puis noir")


M_STATUT = """mutation($input: ProductInput!){
  productUpdate(input:$input){ product{ id handle status } userErrors{ field message } } }"""

# Ce qu'une fiche doit porter pour avoir le droit de passer en ligne. La bascule
# n'est pas un interrupteur : une fiche a qui il manque une image ou le
# croisement s'affiche cassee au client, et personne ne la regarde apres coup.
EXIGES = ["custom.h1", "fiche.avis", "fiche.avis_n", "fiche.bandes", "fiche.benefices",
          "fiche.couleur_hex", "fiche.couleur_nom", "fiche.couleurs", "fiche.note",
          "fiche.paliers", "global.description_tag", "global.title_tag",
          "specs.dimensions", "specs.matieres"]


def activer():
    """Passe les deux fiches en ACTIVE, apres avoir verifie qu'elles sont completes."""
    ids = ids_par_handle()
    manquants = [c for c in ("clair", "noir") if c not in ids]
    if manquants:
        sys.exit(f"fiche absente : {manquants}")

    refus = []
    for cle, oid in ids.items():
        p = gql(Q_LIRE, {"id": oid})["data"]["product"]
        champs = {f"{m['namespace']}.{m['key']}" for m in p["metafields"]["nodes"]}
        absents = [c for c in EXIGES if c not in champs]
        if absents:
            refus.append(f"{cle} : metachamps absents {absents}")
        if len(p["media"]["nodes"]) != 7:
            refus.append(f"{cle} : {len(p['media']['nodes'])} medias, 7 attendus")
        for v in p["variants"]["nodes"]:
            if float(v["price"]) <= float(COUT):
                refus.append(f"{cle} : {v['price']} EUR sous le cout {COUT}")
            if not (v["inventoryItem"].get("unitCost") or {}).get("amount"):
                refus.append(f"{cle} : variante sans cout d'achat")
        croise = next((m for m in p["metafields"]["nodes"]
                       if m["namespace"] == "fiche" and m["key"] == "couleurs"), None)
        if not croise:
            refus.append(f"{cle} : croisement de couleurs absent")
    if refus:
        sys.exit("bascule refusee :\n  " + "\n  ".join(refus))

    for cle, oid in ids.items():
        d = gql(M_STATUT, {"input": {"id": oid, "status": "ACTIVE"}})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] bascule : {d['userErrors']}")
        print(f"  {cle} : {d['product']['handle']} -> {d['product']['status']}")


def lire():
    ids = ids_par_handle()
    if not ids:
        print("aucune des deux fiches n'existe encore")
        return
    for cle, oid in ids.items():
        p = gql(Q_LIRE, {"id": oid})["data"]["product"]
        champs = sorted(f"{m['namespace']}.{m['key']}" for m in p["metafields"]["nodes"])
        print(f"{cle:6s} {p['handle']}")
        print(f"       {p['status']}  gabarit={p['templateSuffix']}  "
              f"{len(p['media']['nodes'])} medias")
        print(f"       titre : {p['title']}")
        print(f"       seo   : {(p['seo'] or {}).get('title')}")
        for v in p["variants"]["nodes"]:
            cout = (v["inventoryItem"].get("unitCost") or {}).get("amount")
            print(f"       variante {v['title']}  {v['price']} EUR  sku={v['sku']}  cout={cout}")
        print(f"       metachamps ({len(champs)}) : {', '.join(champs)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--activer" in a:
        activer()
    elif "--croisement" in a:
        croisement()
    elif "--collection" in a:
        collection()
    elif "--ecrire" in a:
        for cle in ("clair", "noir"):
            if f"--{cle}" in a:
                ecrire(cle)
        if not any(f"--{c}" in a for c in ("clair", "noir")):
            sys.exit("preciser --clair ou --noir")
    else:
        lire()
