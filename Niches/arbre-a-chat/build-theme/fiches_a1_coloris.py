#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les six coloris de l'arbre 184 cm (PAWZ Road AMT0204), en DRAFT.

  python3 fiches_a1_coloris.py --lire                 ce qui est en ligne
  python3 fiches_a1_coloris.py --ecrire --gris        ecrit une fiche
  python3 fiches_a1_coloris.py --ecrire --tous        ecrit les six
  python3 fiches_a1_coloris.py --croisement           pose les pastilles sur les six

Le beige (AMT0204BG) est deja en ligne : c'est la fiche CHAT-A1-184, et ce script
n'y touche pas. Verifie le 2026-10-04 a l'image, ses photos de reference et celles
de l'annonce 1005009302510727 sortent de la meme serie du fabricant.

Un coloris, une fiche, comme les sol-plafond et le mural 5 pieces. Le croisement
passe par `fiche.couleurs`, `fiche.couleur_nom` et `fiche.couleur_hex`, que
`sections/ch-fiche-produit.liquid` rend en pastilles. Une pastille ne rend que si
sa fiche est disponible : tant que les six sont en DRAFT, rien ne s'affiche. Le
beige ne recoit donc ses propres metachamps de couleur qu'a la premiere bascule.

Ce script ne sait pas activer une fiche, et c'est voulu. Au releve du 04/10 un
seul coloris (gris clair) est livrable en France ; les cinq autres repondent
« ne peut pas etre livre a cette adresse ». Il manque aussi a chaque fiche son
carrousel, ses bandes et ses avis.

Deux valeurs ne sont PAS ecrites, parce que le fabricant se contredit : le poids
(10 kg sur sa fiche Amazon, 17,2 kg sur son annonce AliExpress) et l'entretien
(housses fixes d'un cote, housse de perchoir lavable en machine de l'autre).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "a1_coloris_contenu.json").read_text(encoding="utf-8"))
REFS = RACINE.parent / "refs"
CLES = tuple(CONTENU.keys())

BEIGE = "gid://shopify/Product/15867446755711"      # CHAT-A1-184, en ligne
PUBLICATION_ONLINE = "gid://shopify/Publication/350565990783"
CATEGORIE = "gid://shopify/TaxonomyCategory/ap-2-2-2-5"   # Cat Trees & Towers, celle du beige
GABARIT = "ch-produit"
REF_ALIEXPRESS = "1005009302510727"
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")
GRILLE_NOTE = ("Cotes et matières annoncées par le fabricant, relevées sur sa fiche technique "
               "le 04/10. Le nombre de chats et le profil sont notre conseil.")
# Le sisal teinte ne se dit pas « naturel » : meme correction que sur le sol-plafond vert.
GRILLE_MATIERE = {
    "vert": "Panneau de particules, revêtement peluche, poteaux sisal teinté vert",
    "noir": "Panneau de particules, revêtement peluche, poteaux sisal teinté noir",
}
GRILLE_MATIERE_DEFAUT = "Panneau de particules, revêtement peluche, poteaux sisal 100 % naturel"

Q_LIRE = """query($id: ID!){ product(id:$id){ id handle title status templateSuffix tags
  seo{ title description }
  media(first:30){ nodes{ id alt } }
  variants(first:5){ nodes{ id title price sku inventoryItem{ id unitCost{ amount } } } }
  metafields(first:60){ nodes{ namespace key value } } } }"""

Q_PAR_HANDLE = """query($h: String!){
  productByIdentifier(identifier:{handle:$h}){ id handle title status } }"""

M_SET = """mutation($input: ProductSetInput!, $sync: Boolean){
  productSet(input:$input, synchronous:$sync){
    product{ id handle status variants(first:5){ nodes{ id title price sku } } }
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


def existants():
    """{cle: (id, statut)} des fiches deja creees. Lit la donnee, pas l'index de recherche."""
    trouves = {}
    for cle in CLES:
        r = gql(Q_PAR_HANDLE, {"h": CONTENU[cle]["handle"]})["data"]["productByIdentifier"]
        if r:
            trouves[cle] = (r["id"], r["status"])
    return trouves


def etiquettes(cle):
    base = ["arbre à chat", "sisal", "sourcing-A1", "sourcing-2026-10-04", "a-completer"]
    return base + (["entrepot-france"] if CONTENU[cle]["livrable_fr"] else ["non-livrable-fr"])


def entree_set(cle, oid=None, statut="DRAFT"):
    c = CONTENU[cle]
    entree = {
        "title": c["titre"],
        "handle": c["handle"],
        "descriptionHtml": c["description"],
        "status": statut,
        "templateSuffix": GABARIT,
        "productType": "Arbre à chat",
        "vendor": "Chateliers",
        "category": CATEGORIE,
        "tags": etiquettes(cle),
        "seo": {"title": c["seo_titre"], "description": c["seo_description"]},
        "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
        "variants": [{
            "optionValues": [{"optionName": "Title", "name": "Default Title"}],
            "price": c["prix"],
            "sku": c["sku"],
            "inventoryPolicy": "CONTINUE",
        }],
    }
    if oid:
        entree["id"] = oid
    return entree


def lot_metachamps(cle, oid):
    c = CONTENU[cle]
    prix = float(c["prix"])
    texte = "single_line_text_field"
    return [
        {"ownerId": oid, "namespace": "global", "key": "title_tag",
         "type": texte, "value": c["seo_titre"]},
        {"ownerId": oid, "namespace": "global", "key": "description_tag",
         "type": texte, "value": c["seo_description"]},
        {"ownerId": oid, "namespace": "fiche", "key": "benefices",
         "type": "multi_line_text_field", "value": "\n".join(c["benefices"])},
        {"ownerId": oid, "namespace": "fiche", "key": "offerts",
         "type": "list.single_line_text_field", "value": json.dumps(["guide", "visserie"])},
        {"ownerId": oid, "namespace": "fiche", "key": "source_prix",
         "type": texte, "value": SOURCE_PRIX},
        {"ownerId": oid, "namespace": "fiche", "key": "paliers",
         "type": "json", "value": json.dumps([{
             "cle": "seul", "nom": "Le produit seul", "sous_titre": "",
             "composants": [{"handle": c["handle"], "variante": None, "prix": prix}],
             "barre": None, "prix": prix, "economie": 0.0,
             "offerts": ["guide", "visserie"]}], ensure_ascii=False)},
        {"ownerId": oid, "namespace": "specs", "key": "dimensions",
         "type": "multi_line_text_field", "value": c["specs_dimensions"]},
        {"ownerId": oid, "namespace": "specs", "key": "matieres",
         "type": "multi_line_text_field", "value": c["specs_matieres"]},
        {"ownerId": oid, "namespace": "specs", "key": "dimensions_grille",
         "type": texte, "value": "53 × 43 × 184 cm"},
        {"ownerId": oid, "namespace": "specs", "key": "matiere",
         "type": texte, "value": GRILLE_MATIERE.get(cle, GRILLE_MATIERE_DEFAUT)},
        {"ownerId": oid, "namespace": "specs", "key": "nb_chats",
         "type": texte, "value": "Deux chats, une niche fermée chacun"},
        {"ownerId": oid, "namespace": "specs", "key": "profil_chat",
         "type": texte, "value": "Grimpeur, ou deux chats qui se partagent la hauteur"},
        {"ownerId": oid, "namespace": "specs", "key": "montage",
         "type": texte, "value": "Visserie et notice fournies"},
        {"ownerId": oid, "namespace": "specs", "key": "grille_note",
         "type": texte, "value": GRILLE_NOTE},
        {"ownerId": oid, "namespace": "sourcing", "key": "aliexpress_ref",
         "type": texte, "value": REF_ALIEXPRESS},
        {"ownerId": oid, "namespace": "sourcing", "key": "variante_ref",
         "type": texte, "value": c["modele"]},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "google_product_category",
         "type": texte, "value": "4997"},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "condition",
         "type": texte, "value": "new"},
        {"ownerId": oid, "namespace": "mm-google-shopping", "key": "custom_product",
         "type": "boolean", "value": "true"},
    ]


def stager(chemin, nom_distant):
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    d = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/jpeg",
                                  "resource": "IMAGE",
                                  "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(p["name"], p["value"]) for p in cible["parameters"]],
               nom_distant, octets, "image/jpeg")
    return cible["resourceUrl"]


def packshot(cle, oid):
    """Pose le packshot du fabricant, et seulement sur une galerie VIDE.

    C'est une image d'attente pour reconnaitre la fiche dans l'admin. Le jour ou
    le carrousel est pose, une relance de ce script ne doit rien lui retirer.
    """
    deja = gql(Q_LIRE, {"id": oid})["data"]["product"]["media"]["nodes"]
    if deja:
        print(f"  {cle} : {len(deja)} media(s) deja la, galerie laissee en l'etat")
        return
    src = REFS / f"chat-a1-184-{cle}" / "produit" / "01-packshot.jpg"
    if not src.exists():
        sys.exit(f"[{cle}] packshot absent : {src}")
    lot = [{"originalSource": stager(src, f"ch-a1-184-{cle}-packshot.jpg"),
            "mediaContentType": "IMAGE", "alt": CONTENU[cle]["alt"]}]
    d = gql(M_MEDIA, {"id": oid, "media": lot})["data"]["productUpdate"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] media : {d['userErrors']}")
    print(f"  {cle} : packshot pose")


def ecrire(cle):
    c = CONTENU[cle]
    # productSet n'est pas idempotent sans `id` : la relance meurt sur le handle.
    # Et il ecrit le statut : une fiche passee en ligne entre-temps garde le sien.
    oid, statut = existants().get(cle, (None, "DRAFT"))
    d = gql(M_SET, {"input": entree_set(cle, oid, statut), "sync": True})["data"]["productSet"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] productSet : {d['userErrors']}")
    p = d["product"]
    oid = p["id"]
    print(f"  {cle} : {p['handle']}  {p['status']}  {c['prix']} EUR  sku={c['sku']}")

    # Le cout d'achat se pose sur l'article d'inventaire, pas sur la variante.
    vid = p["variants"]["nodes"][0]["id"]
    q = """query($id: ID!){ productVariant(id:$id){ inventoryItem{ id } } }"""
    iid = gql(q, {"id": vid})["data"]["productVariant"]["inventoryItem"]["id"]
    r = gql(M_COUT, {"id": iid, "input": {"cost": c["cout"]}})["data"]["inventoryItemUpdate"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] cout : {r['userErrors']}")

    # Rattachee au canal des maintenant : un produit ACTIVE hors canal rend 404.
    r = gql(M_PUB, {"id": oid,
                    "input": [{"publicationId": PUBLICATION_ONLINE}]})["data"]["publishablePublish"]
    if r["userErrors"]:
        print(f"  {cle} publication : {r['userErrors']}")

    lot = lot_metachamps(cle, oid)
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] metachamps : {r['userErrors']}")
    print(f"  {cle} : {len(lot)} metachamps poses")

    packshot(cle, oid)
    return oid


def croisement():
    ids = {cle: oid for cle, (oid, _s) in existants().items()}
    manquants = [c for c in CLES if c not in ids]
    if manquants:
        sys.exit(f"fiche absente : {manquants}. Les ecrire avant le croisement.")
    refs = json.dumps([BEIGE] + [ids[c] for c in CLES])   # l'ordre des pastilles
    lot = []
    for cle in CLES:
        lot += [
            {"ownerId": ids[cle], "namespace": "fiche", "key": "couleurs",
             "type": "list.product_reference", "value": refs},
            {"ownerId": ids[cle], "namespace": "fiche", "key": "couleur_nom",
             "type": "single_line_text_field", "value": CONTENU[cle]["couleur_nom"]},
            {"ownerId": ids[cle], "namespace": "fiche", "key": "couleur_hex",
             "type": "single_line_text_field", "value": CONTENU[cle]["couleur_hex"]},
            {"ownerId": ids[cle], "namespace": "fiche", "key": "couleur_libelle",
             "type": "single_line_text_field", "value": "LE COLORIS"},
        ]
    # metafieldsSet plafonne a 25 entrees par appel.
    for i in range(0, len(lot), 24):
        r = gql(M_META, {"m": lot[i:i + 24]})["data"]["metafieldsSet"]
        if r["userErrors"]:
            sys.exit(f"croisement : {r['userErrors']}")
    print(f"  croisement pose sur les {len(CLES)} brouillons, beige en tete, "
          f"fiche beige non modifiee")


def lire():
    ids = existants()
    if not ids:
        print("aucune des six fiches n'existe encore")
        return
    for cle in CLES:
        if cle not in ids:
            print(f"{cle:11s} absente")
            continue
        p = gql(Q_LIRE, {"id": ids[cle][0]})["data"]["product"]
        champs = {f"{m['namespace']}.{m['key']}": m["value"] for m in p["metafields"]["nodes"]}
        v = p["variants"]["nodes"][0]
        cout = (v["inventoryItem"].get("unitCost") or {}).get("amount")
        print(f"{cle:11s} {p['status']:6s} {p['handle']}")
        print(f"            {v['price']} EUR  cout={cout}  sku={v['sku']}  gabarit={p['templateSuffix']}  "
              f"{len(p['media']['nodes'])} media  {len(champs)} metachamps")
        print(f"            modele={champs.get('sourcing.variante_ref')}  "
              f"ref={champs.get('sourcing.aliexpress_ref')}  "
              f"pastille={champs.get('fiche.couleur_nom')}  tags={p['tags']}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--croisement" in a:
        croisement()
    elif "--ecrire" in a:
        choisis = CLES if "--tous" in a else [c for c in CLES if f"--{c}" in a]
        if not choisis:
            sys.exit("preciser --tous ou un coloris : " + " ".join(f"--{c}" for c in CLES))
        for cle in choisis:
            ecrire(cle)
    else:
        lire()
