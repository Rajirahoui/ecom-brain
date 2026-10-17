#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les cinq fiches sourcees le 13/10, en DRAFT : hamac de radiateur, hamac de fenetre,
cabane, perchoir mural incurve, arbre a chat cactus 143 cm.

  python3 fiches_nouveaux.py --plan                 affiche tout, n'ecrit rien
  python3 fiches_nouveaux.py --ecrire [cles]        cree ou met a jour les fiches, en DRAFT
  python3 fiches_nouveaux.py --verifier [cles]      relit statut, prix, cout, seo, metachamps, canaux
  python3 fiches_nouveaux.py --medias [cles]        attache le carrousel (01 a 06) d'un dossier assets

Cles : hamac-radiateur, hamac-fenetre, cabane, perchoir-mural, arbre-cactus (toutes par defaut).

Regles tenues ici, et testees par test_fiches_nouveaux.py :
- DRAFT seulement. Aucune publication sur aucun canal : aucune mutation de
  publication n'est appelee ici (test_entree_reste_en_brouillon_sans_canal). Une fiche deja passee hors DRAFT n'est pas reecrite (on ne
  la redescend pas en silence).
- productSet n'est pas idempotent sans `id` : l'identifiant se relit par le handle
  avant chaque ecriture.
- Le bloc seo s'ecrit toujours en entier (title ET description), sinon l'autre moitie
  s'efface sans erreur.
- Le cout d'achat va sur l'article d'inventaire, jamais dans un texte public.
- Aucune image n'est attachee par --ecrire. Les bandes pointent un indice de la future
  galerie (la section ch-fiche-socle pioche product.media[indice]) : tant que la
  galerie est vide, la bande s'affiche sans image, rien ne casse.
- Collection : ajout seulement si elle existe et qu'elle est manuelle. Aucune creee.

Specs : `Niches/arbre-a-chat/Sourcing — 5 nouveaux produits (2026-10-13).md`, § 1 a 4 et
§ 6. Seules les valeurs publiees par le fournisseur s'affichent ; le reste n'est ecrit
nulle part, meme pour dire qu'il manque.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = json.loads((RACINE / "nouveaux_contenu.json").read_text(encoding="utf-8"))
ASSETS = RACINE.parent / "assets"

BOUTIQUE = "vzfbgt-k0.myshopify.com"
TAG_LOT = "sourcing-2026-10-13"
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")

PRODUITS = {
    "hamac-radiateur": {
        "code": "N1", "prix": "20.90", "cout": "16.79",
        "ref_aliexpress": "1005002046249626", "variante_dsers": "Beige",
        "gabarit": "ch-produit", "type": "Hamac",
        "categorie": "gid://shopify/TaxonomyCategory/ap-2-9",          # Pet Beds
        "google": "4433",                                               # Cat Beds
        "collection": None, "collection_proposee": "hamac-chat",
        "offerts": ["guide"], "source_prix": False,
        "palier_nom": "Le hamac seul", "palier_sous_titre": "Une place au chaud",
        "specs_dimensions": ("Hamac : 46 × 30 × 25 cm · Crochets : 6 et 8 cm · "
                             "Charge annoncée : 5 kg. Cotes annoncées par le fabricant."),
        "specs_matieres": ("Housse en peluche beige, amovible et lavable en machine. "
                           "Cadre en acier antirouille, avec ses crochets."),
    },
    "hamac-fenetre": {
        "code": "N2", "prix": "34.90", "cout": "27.39",
        "ref_aliexpress": "1005010759643078", "variante_dsers": "Ovale 50x36cm",
        "gabarit": "ch-produit", "type": "Hamac",
        "categorie": "gid://shopify/TaxonomyCategory/ap-2-2-2-6",      # Cat Window Beds & Perches
        "google": "4433",
        "collection": None, "collection_proposee": "hamac-chat",
        "offerts": ["guide"], "source_prix": False,
        "palier_nom": "Le hamac seul", "palier_sous_titre": "Une place à la fenêtre",
        "specs_dimensions": ("Couchage : ovale, 50 × 36 cm · Ventouses : quatre, de 85 mm · "
                             "Charge annoncée : 13,6 kg (30 livres). Cotes annoncées par le fabricant."),
        "specs_matieres": ("Coussin en tissu épais, à bord boudiné, donné résistant aux UV par le "
                           "fabricant. Deux supports renforcés de nylon et de fibre, deux ventouses "
                           "chacun. Surfaces citées : verre, marbre, métal, acrylique, carrelage, "
                           "panneau peint."),
    },
    "cabane": {
        "code": "N3", "prix": "57.90", "cout": "39.56",
        "ref_aliexpress": "1005013106813432", "variante_dsers": None,
        "secours_aliexpress": "1005013090712674",
        "gabarit": "ch-produit", "type": "Cabane",
        "categorie": "gid://shopify/TaxonomyCategory/ap-2-2-2-1",      # Cat Condos & Houses
        "google": "4997",
        "collection": None, "collection_proposee": "niche-pour-chat",
        "offerts": ["guide"], "source_prix": False,
        "palier_nom": "La cabane seule", "palier_sous_titre": "Un abri et un toit à griffer",
        "specs_dimensions": ("Cabane : 50 × 40 × 40 cm · Tapis devant l'entrée : 35 cm. "
                             "Cotes annoncées par le fabricant."),
        "specs_matieres": ("Cadre en bois massif selon le fabricant. Toit et tapis d'entrée en sisal. "
                           "En pièces : panneaux avant et arrière, tiges rondes et carrées, "
                           "deux panneaux courbés, un coussin en sisal et un sachet de vis."),
    },
    "perchoir-mural": {
        "code": "N4", "prix": "42.90", "cout": "33.79",
        "ref_aliexpress": "1005009545492920", "variante_dsers": "platform a",
        "gabarit": "ch-mural", "type": "Arbre à chat mural",
        "categorie": "gid://shopify/TaxonomyCategory/ap-2-2-2-2",      # Cat Perches & Shelves
        "google": "4997",
        "collection": "arbres-muraux", "collection_proposee": None,
        "offerts": ["guide"], "source_prix": False,
        "palier_nom": "Le perchoir seul", "palier_sous_titre": "Une pièce, vendue seule",
        "specs_dimensions": "Perchoir : 50 × 25 × 17 cm. Cotes annoncées par le fabricant.",
        "specs_matieres": ("Planche incurvée en bois, coussin gris. Support mural en bois, "
                           "deux pattes métalliques noires. Vendu seul, sans autre module."),
    },
    "arbre-cactus": {
        "code": "N5", "prix": "103.90", "cout": "67.69",
        "ref_aliexpress": "1005008034289800", "variante_dsers": "AMT0110GN",
        "gabarit": "ch-produit", "type": "Arbre à chat",
        "categorie": "gid://shopify/TaxonomyCategory/ap-2-2-2-5",      # Cat Trees & Towers
        "google": "4997",
        "collection": "arbres-a-chat", "collection_proposee": None,
        "offerts": ["guide", "visserie"], "source_prix": True,
        "palier_nom": "L'arbre seul", "palier_sous_titre": "Niche, hamac et perchoir",
        "specs_dimensions": ("Hauteur : 143 cm · Base : 55 × 45 cm · Perchoir du haut : 45 × 30 cm, "
                             "rebord de 10 cm · Niche : 30 × 30 × 25 cm, deux ouvertures · "
                             "Hamac : 51 × 41 cm · Plateforme ronde : 25 cm de diamètre. "
                             "Cotes annoncées par le fabricant."),
        "specs_matieres": ("Structure en panneau de particules, habillée de fausse fourrure verte · "
                           "poteaux à sections de sisal · hamac sur cadre métallique · coussin du "
                           "perchoir amovible, lavable en machine."),
    },
}

# Galerie prevue, dans l'ordre d'affichage. Les quatre premieres suivent
# carrousel_nouveaux.py ; celle du cactus est un plan de nommage (carrousel a ecrire).
MEDIAS = {
    "hamac-radiateur": ("chat-n1-hamac-radiateur", [
        ("01-packshot.png", "Hamac de radiateur pour chat en peluche beige, accroché à un radiateur blanc, sur fond clair"),
        ("02-salon.png", "Chat endormi dans le hamac beige accroché au radiateur, sous la fenêtre du salon"),
        ("03-peluche.png", "Peluche beige du hamac de radiateur, vue de près"),
        ("04-crochets.png", "Crochets noirs du cadre posés sur le haut du radiateur, housse beige devant"),
        ("05-chat.png", "Chat allongé dans le hamac de radiateur beige, vu de dessus"),
        ("06-cotes.png", "Cotes du hamac de radiateur : 46, 30 et 25 cm, charge annoncée de 5 kg"),
    ]),
    "hamac-fenetre": ("chat-n2-hamac-fenetre", [
        ("01-packshot.png", "Hamac de fenêtre ovale pour chat, coussin crème et quatre ventouses, sur fond clair"),
        ("02-fenetre.png", "Chat couché dans le hamac collé à la vitre, regardant les toits dehors"),
        ("03-ventouses.png", "Support du hamac pressé sur la vitre par deux ventouses transparentes"),
        ("04-chat.png", "Chat endormi en boule dans le hamac de fenêtre, vu de côté"),
        ("05-peluche.png", "Bord boudiné crème du hamac de fenêtre, vu de près"),
        ("06-cotes.png", "Cotes du hamac de fenêtre : 50 × 36 cm, ventouses de 85 mm, charge annoncée de 13,6 kg"),
    ]),
    "cabane": ("chat-n3-cabane", [
        ("01-packshot.png", "Cabane pour chat en bois clair, toit en sisal et tapis devant l'entrée, sur fond clair"),
        ("02-salon.png", "Cabane pour chat posée sur un parquet à côté du canapé, un chat couché à l'intérieur"),
        ("03-toit.png", "Chat dressé contre le toit en sisal de la cabane, en train de griffer"),
        ("04-matiere.png", "Jonction du cadre en bois et du toit en sisal, vue de près"),
        ("05-tapis.png", "Tapis à griffer en sisal devant l'entrée de la cabane"),
        ("06-cotes.png", "Cotes de la cabane pour chat : 50, 40 et 40 cm, tapis de 35 cm"),
    ]),
    "perchoir-mural": ("chat-n4-perchoir-mural", [
        ("01-packshot.png", "Perchoir mural incurvé pour chat, coussin gris, vendu seul, sur fond clair"),
        ("02-mur.png", "Perchoir mural fixé au-dessus d'un canapé, un chat couché dessus"),
        ("03-courbe.png", "Courbe de la planche du perchoir mural et son coussin gris, vues de côté"),
        ("04-saut.png", "Chat en plein saut du dossier du canapé vers le perchoir mural"),
        ("05-fixation.png", "Support en bois et pattes métalliques noires sous le perchoir, contre le mur"),
        ("06-cotes.png", "Cotes du perchoir mural : 50, 25 et 17 cm"),
    ]),
    "arbre-cactus": ("chat-n5-arbre-cactus", [
        ("01-packshot.png", "Arbre à chat cactus vert de 143 cm, niche, hamac et perchoir, sur fond clair"),
        ("02-salon.png", "Arbre à chat cactus dans un salon, un chat couché sur le perchoir du haut"),
        ("03-sisal.png", "Chat dressé qui griffe une section de sisal sur un poteau vert de l'arbre à chat cactus"),
        ("04-hamac.png", "Chat endormi dans le hamac vert de l'arbre à chat cactus, vu d'en haut"),
        ("05-niche.png", "Niche verte à deux ouvertures de l'arbre à chat cactus, vue de près"),
        ("06-cotes.png", "Cotes de l'arbre à chat cactus : 143 cm de haut, base de 55 × 45 cm"),
    ]),
}

CLES = tuple(PRODUITS)

Q_SHOP = "{ shop { myshopifyDomain } }"

Q_PAR_HANDLE = """query($h: String!){
  productByIdentifier(identifier:{handle:$h}){ id handle status } }"""

Q_LIRE = """query($id: ID!){ product(id:$id){ id handle title status templateSuffix productType tags
  vendor category{ fullName } seo{ title description } onlineStoreUrl
  media(first:30){ nodes{ id alt } }
  collections(first:10){ nodes{ handle } }
  variants(first:5){ nodes{ id title price compareAtPrice sku inventoryPolicy
    inventoryItem{ id unitCost{ amount } } } }
  metafields(first:60){ nodes{ namespace key value } }
  resourcePublicationsV2(first:20, onlyPublished:false){ nodes{ isPublished publication{ name } } } } }"""

M_SET = """mutation($input: ProductSetInput!, $sync: Boolean){
  productSet(input:$input, synchronous:$sync){
    product{ id handle status variants(first:5){ nodes{ id price sku inventoryItem{ id } } } }
    userErrors{ field message } } }"""

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }"""

M_COUT = """mutation($id: ID!, $input: InventoryItemInput!){
  inventoryItemUpdate(id:$id, input:$input){ userErrors{ field message } } }"""

Q_COLL = """query($h: String!){ collectionByIdentifier(identifier:{handle:$h}){
  id handle ruleSet{ rules{ column } } products(first:100){ nodes{ handle } } } }"""

M_COLL = """mutation($id: ID!, $ids:[ID!]!){
  collectionAddProducts(id:$id, productIds:$ids){ userErrors{ field message } } }"""

M_STAGED = """mutation($input:[StagedUploadInput!]!){
  stagedUploadsCreate(input:$input){
    stagedTargets{ url resourceUrl parameters{ name value } }
    userErrors{ field message } } }"""

M_MEDIA = """mutation($id: ID!, $media:[CreateMediaInput!]!){
  productUpdate(product:{id:$id}, media:$media){
    product{ media(first:30){ nodes{ id alt } } } userErrors{ field message } } }"""

M_REORDER = """mutation($id: ID!, $moves:[MoveInput!]!){
  productReorderMedia(id:$id, moves:$moves){ userErrors{ field message } } }"""

GRILLE = ("dimensions_grille", "matiere", "nb_chats", "profil_chat", "entretien_grille",
          "montage", "grille_note")


# ---------------------------------------------------------------- donnees pures

def bandes_resolues(cle):
    """Remplace le nom de fichier de chaque bande par son indice dans la galerie prevue."""
    fichiers = [f for f, _a in MEDIAS[cle][1]]
    sorties = []
    for b in CONTENU[cle]["bandes"]:
        b = dict(b)
        if "image" in b:
            if b["image"] not in fichiers:
                sys.exit(f"[{cle}] bande « {b.get('kicker')} » : {b['image']} absent de MEDIAS")
            b["image"] = fichiers.index(b["image"])
        sorties.append(b)
    return sorties


def paliers(cle):
    c, p = CONTENU[cle], PRODUITS[cle]
    prix = float(p["prix"])
    return [{"cle": "seul", "nom": p["palier_nom"], "sous_titre": p["palier_sous_titre"],
             "composants": [{"handle": c["handle"], "variante": None, "prix": prix}],
             "barre": None, "prix": prix, "economie": 0.0, "offerts": p["offerts"]}]


def entree_set(cle, oid=None):
    c, p = CONTENU[cle], PRODUITS[cle]
    entree = {
        "title": c["titre"],
        "handle": c["handle"],
        "descriptionHtml": c["description"],
        "status": "DRAFT",
        "templateSuffix": p["gabarit"],
        "productType": p["type"],
        "vendor": "Chateliers",
        "category": p["categorie"],
        "tags": [TAG_LOT, f"sourcing-{p['code']}"],
        "seo": {"title": c["seo_titre"], "description": c["seo_description"]},
        "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
        "variants": [{
            "optionValues": [{"optionName": "Title", "name": "Default Title"}],
            "price": p["prix"],
            "sku": c["sku"],
            "inventoryPolicy": "CONTINUE",
        }],
    }
    if oid:
        entree["id"] = oid
    return entree


def lot_metachamps(cle, oid):
    c, p = CONTENU[cle], PRODUITS[cle]

    def mf(ns, k, t, v):
        return {"ownerId": oid, "namespace": ns, "key": k, "type": t, "value": v}

    lot = [
        mf("custom", "h1", "single_line_text_field", c["h1"]),
        mf("fiche", "benefices", "multi_line_text_field", "\n".join(c["benefices"])),
        mf("fiche", "offerts", "list.single_line_text_field", json.dumps(p["offerts"])),
        mf("fiche", "bandes", "json", json.dumps(bandes_resolues(cle), ensure_ascii=False)),
        mf("fiche", "paliers", "json", json.dumps(paliers(cle), ensure_ascii=False)),
        mf("specs", "dimensions", "multi_line_text_field", p["specs_dimensions"]),
        mf("specs", "matieres", "multi_line_text_field", p["specs_matieres"]),
        mf("sourcing", "aliexpress_ref", "single_line_text_field", p["ref_aliexpress"]),
        mf("mm-google-shopping", "google_product_category", "single_line_text_field", p["google"]),
        mf("mm-google-shopping", "condition", "single_line_text_field", "new"),
        mf("mm-google-shopping", "custom_product", "boolean", "true"),
    ]
    if p["source_prix"]:
        lot.append(mf("fiche", "source_prix", "single_line_text_field", SOURCE_PRIX))
    for k in GRILLE:
        if k in c.get("grille", {}):
            lot.append(mf("specs", k, "single_line_text_field", c["grille"][k]))
    return lot


# ---------------------------------------------------------------- reseau

def verifier_boutique():
    d = gql(Q_SHOP)["data"]["shop"]["myshopifyDomain"]
    if d != BOUTIQUE:
        sys.exit(f"boutique {d}, {BOUTIQUE} attendue : rien n'est ecrit")
    return d


def id_par_handle(cle):
    r = gql(Q_PAR_HANDLE, {"h": CONTENU[cle]["handle"]})["data"]["productByIdentifier"]
    return r


def ecrire(cle):
    existant = id_par_handle(cle)
    oid = existant["id"] if existant else None
    if existant and existant["status"] != "DRAFT":
        sys.exit(f"[{cle}] {existant['handle']} est {existant['status']} : ce script ne reecrit "
                 "qu'une fiche en DRAFT, il ne la redescend pas")
    d = gql(M_SET, {"input": entree_set(cle, oid), "sync": True})
    if d.get("errors"):
        sys.exit(f"[{cle}] productSet : {d['errors']}")
    d = d["data"]["productSet"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] productSet : {d['userErrors']}")
    prod = d["product"]
    oid = prod["id"]
    print(f"  {cle} : {prod['handle']}  {prod['status']}  "
          f"{'mis a jour' if existant else 'cree'}  {oid}")

    iid = prod["variants"]["nodes"][0]["inventoryItem"]["id"]
    r = gql(M_COUT, {"id": iid, "input": {"cost": PRODUITS[cle]["cout"]}})["data"]["inventoryItemUpdate"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] cout : {r['userErrors']}")

    lot = lot_metachamps(cle, oid)
    r = gql(M_META, {"m": lot})
    if r.get("errors") or r["data"]["metafieldsSet"]["userErrors"]:
        sys.exit(f"[{cle}] metachamps : {r.get('errors') or r['data']['metafieldsSet']['userErrors']}")
    print(f"  {cle} : {len(lot)} metachamps poses, cout {PRODUITS[cle]['cout']} EUR")

    h = PRODUITS[cle]["collection"]
    if h:
        ajouter_collection(cle, oid, h)
    elif PRODUITS[cle]["collection_proposee"]:
        print(f"  {cle} : aucune collection (proposee : {PRODUITS[cle]['collection_proposee']}, "
              "non creee)")
    return oid


def ajouter_collection(cle, oid, handle):
    c = gql(Q_COLL, {"h": handle})["data"]["collectionByIdentifier"]
    if not c:
        print(f"  {cle} : collection {handle} absente, rien ajoute")
        return
    if c["ruleSet"]:
        print(f"  {cle} : collection {handle} automatique, rien ajoute")
        return
    if CONTENU[cle]["handle"] not in {n["handle"] for n in c["products"]["nodes"]}:
        r = gql(M_COLL, {"id": c["id"], "ids": [oid]})["data"]["collectionAddProducts"]
        if r["userErrors"]:
            sys.exit(f"[{cle}] collection : {r['userErrors']}")
    # Le compteur de la mutation est en retard : on relit la collection.
    c = gql(Q_COLL, {"h": handle})["data"]["collectionByIdentifier"]
    dedans = CONTENU[cle]["handle"] in {n["handle"] for n in c["products"]["nodes"]}
    if not dedans:
        sys.exit(f"[{cle}] absent de {handle} apres l'ajout")
    print(f"  {cle} : dans la collection {handle}")


def verifier(cles):
    """Relit chaque fiche et compare a ce qui a ete decide. Rend le nombre d'ecarts."""
    ecarts = 0
    for cle in cles:
        c, p = CONTENU[cle], PRODUITS[cle]
        r = id_par_handle(cle)
        if not r:
            print(f"ECART {cle} : fiche introuvable")
            ecarts += 1
            continue
        pr = gql(Q_LIRE, {"id": r["id"]})["data"]["product"]
        champs = {f"{m['namespace']}.{m['key']}": m["value"] for m in pr["metafields"]["nodes"]}
        v = pr["variants"]["nodes"][0]
        cout = (v["inventoryItem"].get("unitCost") or {}).get("amount")
        pubs = pr["resourcePublicationsV2"]["nodes"]
        attendus = [l for l in lot_metachamps(cle, r["id"])]
        controles = [
            ("statut DRAFT", pr["status"] == "DRAFT"),
            ("aucun canal", not any(n["isPublished"] for n in pubs)),
            ("onlineStoreUrl vide", pr["onlineStoreUrl"] is None),
            ("une variante", len(pr["variants"]["nodes"]) == 1),
            ("prix", float(v["price"]) == float(p["prix"])),
            ("pas de barre", v["compareAtPrice"] is None),
            ("cout", cout is not None and float(cout) == float(p["cout"])),
            ("sku", v["sku"] == c["sku"]),
            ("gabarit", pr["templateSuffix"] == p["gabarit"]),
            ("seo title", (pr["seo"] or {}).get("title") == c["seo_titre"]),
            ("seo description", (pr["seo"] or {}).get("description") == c["seo_description"]),
            ("tag du lot", TAG_LOT in pr["tags"]),
            ("metachamps", all(champs.get(f"{m['namespace']}.{m['key']}") == m["value"]
                               or m["type"].startswith(("json", "list")) and
                               json.loads(champs.get(f"{m['namespace']}.{m['key']}") or "null")
                               == json.loads(m["value"])
                               for m in attendus)),
            ("aucun avis", not any(k in champs for k in ("fiche.note", "fiche.avis_n", "fiche.avis"))),
            ("collection", (p["collection"] is None) or
             p["collection"] in [n["handle"] for n in pr["collections"]["nodes"]]),
        ]
        rates = [nom for nom, ok in controles if not ok]
        ecarts += len(rates)
        print(f"{'OK   ' if not rates else 'ECART'} {cle:16s} {pr['handle']}  {pr['id']}")
        print(f"      {pr['status']}  {v['price']} EUR  cout {cout}  sku {v['sku']}  "
              f"gabarit {pr['templateSuffix']}  {len(pr['media']['nodes'])} media(s)")
        print(f"      seo : {(pr['seo'] or {}).get('title')}")
        print(f"      canaux : {[(n['publication']['name'], n['isPublished']) for n in pubs] or 'aucun'}"
              f"  collections : {[n['handle'] for n in pr['collections']['nodes']] or 'aucune'}")
        print(f"      metachamps ({len(champs)}) : {', '.join(sorted(champs))}")
        if rates:
            print(f"      rates : {rates}")
    return ecarts


def stager(chemin, nom_distant):
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    d = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/png",
                                  "resource": "IMAGE",
                                  "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(x["name"], x["value"]) for x in cible["parameters"]],
               nom_distant, octets, "image/png")
    return cible["resourceUrl"]


def medias(cle):
    """Attache les six vues dans l'ordre de MEDIAS. Refuse si la fiche porte deja d'autres
    medias : un media inattendu se documente, il ne se supprime pas."""
    r = id_par_handle(cle)
    if not r:
        sys.exit(f"[{cle}] fiche absente : --ecrire d'abord")
    oid = r["id"]
    dossier, ordre = MEDIAS[cle]
    attendus = [a for _f, a in ordre]
    actuels = [m["alt"] for m in gql(Q_LIRE, {"id": oid})["data"]["product"]["media"]["nodes"]]
    if actuels == attendus:
        print(f"  {cle} : galerie deja en place")
        return
    if actuels:
        sys.exit(f"[{cle}] {len(actuels)} media(s) deja sur la fiche : a examiner a la main")
    manquants = [f for f, _a in ordre if not (ASSETS / dossier / f).exists()]
    if manquants:
        sys.exit(f"[{cle}] images absentes dans {dossier} : {manquants}")
    lot = [{"originalSource": stager(ASSETS / dossier / f, f"ch-{PRODUITS[cle]['code'].lower()}-{Path(f).stem}.png"),
            "mediaContentType": "IMAGE", "alt": a} for f, a in ordre]
    d = gql(M_MEDIA, {"id": oid, "media": lot})["data"]["productUpdate"]
    if d["userErrors"]:
        sys.exit(f"[{cle}] medias : {d['userErrors']}")
    par_alt = {n["alt"]: n["id"] for n in d["product"]["media"]["nodes"]}
    moves = [{"id": par_alt[a], "newPosition": str(i)} for i, a in enumerate(attendus) if a in par_alt]
    r = gql(M_REORDER, {"id": oid, "moves": moves})["data"]["productReorderMedia"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] ordre des medias : {r['userErrors']}")
    print(f"  {cle} : {len(lot)} medias poses")


def plan(cles):
    for cle in cles:
        c, p = CONTENU[cle], PRODUITS[cle]
        e = entree_set(cle)
        print(f"== {cle}  ({p['code']})")
        print(f"   handle      {c['handle']}")
        print(f"   titre       {c['titre']}")
        print(f"   seo         {c['seo_titre']}  ({len(c['seo_titre'])} car.)")
        print(f"               {c['seo_description']}  ({len(c['seo_description'])} car.)")
        print(f"   prix        {p['prix']} EUR   cout {p['cout']} EUR   sku {c['sku']}")
        print(f"   gabarit     {p['gabarit']}   type {p['type']}   google {p['google']}")
        print(f"   statut      {e['status']}   tags {e['tags']}")
        print(f"   collection  {p['collection'] or '-'}   proposee {p['collection_proposee'] or '-'}")
        print(f"   aliexpress  {p['ref_aliexpress']}  variante DSERS {p['variante_dsers'] or 'unique'}")
        print(f"   benefices   {' | '.join(c['benefices'])}")
        print(f"   specs       {p['specs_dimensions']}")
        print(f"               {p['specs_matieres']}")
        for b in bandes_resolues(cle):
            print(f"   bande       {b['type']:12s} {b.get('titre', '')}"
                  + (f"  [image {b['image']}]" if "image" in b else ""))
        print(f"   metachamps  {', '.join(m['namespace'] + '.' + m['key'] for m in lot_metachamps(cle, 'x'))}")
        dossier, ordre = MEDIAS[cle]
        presents = [f for f, _a in ordre if (ASSETS / dossier / f).exists()]
        print(f"   medias      {dossier} : {len(presents)}/{len(ordre)} presents (non attaches)")


if __name__ == "__main__":
    a = sys.argv[1:]
    cles = [x for x in a if x in PRODUITS] or list(CLES)
    if "--ecrire" in a:
        print("boutique", verifier_boutique())
        for cle in cles:
            ecrire(cle)
        sys.exit(1 if verifier(cles) else 0)
    elif "--verifier" in a:
        sys.exit(1 if verifier(cles) else 0)
    elif "--medias" in a:
        print("boutique", verifier_boutique())
        for cle in cles:
            medias(cle)
    else:
        plan(cles)
