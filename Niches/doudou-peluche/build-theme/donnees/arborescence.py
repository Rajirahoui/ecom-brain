"""Arborescence Calinuage (Raji, 21/10) : racine > familles (titres de colonne, sans page) > sous-collections.

Source unique de l'arbre : le meta-menu (navigation.py) et le maillage des collections en sont derives.
Toutes les sous-collections existent, meme vides (vision du sourcing) ; le theme les met en noindex tant
qu'elles n'ont pas de produit. Maillage : chaque sous-collection lie sa parente, ses soeurs de famille, et
la precedente et la suivante de sa racine, en boucle. Chaque fiche peluche lie sa sous-collection.
H1 = titre de la collection = mot-cle a volume en tete (« Peluche renard, toute douce a calinier »).

Usage : python3 donnees/arborescence.py [--plan]
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import seo_jotaro as sj  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"

# (libelle, handle impose ou None, trait). Handle par defaut : peluche-<slug> / doudou-<slug>.
PELUCHES = [
    ("Forêt", [("ours", "ours-en-peluche", "à la frimousse qui rassure"),
               ("lapin", None, "aux grandes oreilles qu'on tient pour s'endormir"),
               ("renard", None, "à la queue touffue et au museau malicieux"),
               ("loup", None, "au regard tendre, bien loin du grand méchant loup"),
               ("hérisson", None, "tout rond, aux piquants si doux qu'ils ne piquent pas"),
               ("panda roux", None, "au pelage roux et à la petite bouille ronde")]),
    ("Ferme", [("vache", None, "au grand museau et aux taches toutes douces"),
               ("cochon", None, "tout rose, au groin rond et aux petites oreilles"),
               ("mouton", None, "à la toison toute bouclée"),
               ("cheval", None, "à la crinière douce, prêt pour les chevauchées imaginaires"),
               ("poule", None, "toute ronde et toute fière de ses plumes"),
               ("poussin", None, "jaune comme un rayon de soleil")]),
    ("Savane et banquise", [("lion", None, "à la belle crinière, roi des câlins"),
                            ("éléphant", None, "aux grandes oreilles et à la trompe toute douce"),
                            ("tigre", None, "aux rayures toutes douces, un fauve qui ne griffe pas"),
                            ("panda", None, "en noir et blanc, champion de la sieste"),
                            ("koala", None, "qui s'agrippe à vous comme à sa branche"),
                            ("singe", None, "farceur, aux longs bras faits pour les câlins"),
                            ("girafe", None, "au long cou et aux taches dorées"),
                            ("hippopotame", None, "tout rond, tout doux, au grand sourire"),
                            ("pingouin", None, "qui se dandine tout droit jusque dans les bras")]),
    ("Mer et rivière", [("phoque", None, "tout rond, aux yeux endormis"),
                        ("requin", None, "qui a l'air féroce mais adore les câlins"),
                        ("loutre", None, "joueuse, au pelage tout doux")]),
    ("Domestiques", [("chat", None, "qui se roule en boule sans jamais griffer"),
                     ("chien", None, "le meilleur ami à quatre pattes, sans les promenades sous la pluie")]),
    ("Fantastiques", [("dinosaure", None, "venu tout droit du Crétacé pour faire des câlins"),
                      ("licorne", None, "magique, à la crinière toute douce")]),
]
DOUDOUS = [
    ("Doudous", [("plat", "doudou-plat", None), ("personnalisé", "doudou-personnalise", None)]),
    ("Par animal", [(a, "doudou-lapin" if a == "lapin" else None, None) for a in
                    ["lapin", "ours", "renard", "vache", "girafe", "éléphant", "souris", "mouton", "lion",
                     "dinosaure", "hippopotame", "panda", "tortue"]]),
]
# Bébé en entrée de premier niveau (Raji, 23/10 soir : 80 % du trafic sur téléphone, un seul geste).
BEBES = [("Pour bébé", [("plaid bébé", "plaid-bebe", None), ("lange", "lange-bebe", None),
                        ("couverture", "couverture-doudou", None)])]
RACINE_BEBE = {
    "title": "Bébé, plaid, lange et couverture doudou",
    "seo": {"title": "Cadeau bébé : plaid, lange et couverture doudou | Calinuage",
            "description": "Plaid bébé tricoté en coton, lange en mousseline et couverture doudou : des douceurs pour bébé, "
                           "à offrir ou à garder. Livraison offerte."},
    "intro": "Plaid tricoté en coton, lange en mousseline, couverture doudou : tout ce qui est doux pour bébé.",
    "seo_h2": "", "seo_texte": [], "faq": [],
}
CADEAUX = [("Cadeau de naissance", [("garçon", "cadeau-naissance-garcon", None), ("coffret", "coffret-naissance", None)])]

RACINES = [("Peluches", "peluche", "peluche", PELUCHES), ("Doudous", "doudou", "doudou", DOUDOUS),
           ("Bébé", "bebe", "bebe", BEBES),
           ("Cadeau de naissance", "cadeau-naissance", None, CADEAUX)]

# Collections dont la copy vit deja dans maquette-v2/cats_seo.py (catalogue.py) : ici, seulement le maillage.
COPY_EXISTANTE = {"peluche", "doudou", "doudou-plat", "doudou-personnalise", "doudou-lapin", "ours-en-peluche",
                  "cadeau-naissance", "cadeau-naissance-garcon", "coffret-naissance"}

# Couverture, plaid et lange (Raji, 23/10 : visibles dans le méga menu), par type produit.
BEBE = {
    "couverture-doudou": ("Couverture", "Couverture doudou", {
        "title": "Couverture doudou, à rouler ou à déplier",
        "seo": {"title": "Couverture doudou toute douce | Calinuage",
                "description": "Couverture doudou avec une tête d'animal en peluche : roulée, c'est un doudou, dépliée, une "
                               "couverture de 76 x 76 cm. Livraison offerte."},
        "intro": "Une tête d'animal toute douce et un grand carré velours : roulée, c'est un doudou, dépliée, une couverture.",
        "seo_h2": "Bien choisir sa couverture doudou",
        "seo_texte": ["La couverture doudou réunit deux câlins en un : une tête d'animal en peluche à serrer, et un grand "
                      "carré de 76 x 76 cm qui couvre les genoux dans la poussette ou sur le canapé.",
                      "Lapin, agneau, éléphant ou ours : choisissez l'animal qui lui ressemble. Chaque couverture arrive "
                      "roulée et nouée d'un ruban, prête à offrir."]}),
    "plaid-bebe": ("Plaid", "Plaid bébé", {
        "title": "Plaid bébé, tricoté en coton",
        "seo": {"title": "Plaid bébé tricoté 100 % coton | Calinuage",
                "description": "Plaid bébé tricoté en 100 % coton, 90 x 70 cm, avec ses petits jours ajourés et son bord "
                               "picot. Cinq coloris doux. Livraison offerte."},
        "intro": "Une maille 100 % coton, des petits jours ajourés et un bord picot : le plaid bébé en cinq coloris doux.",
        "seo_h2": "Bien choisir son plaid bébé",
        "seo_texte": ["Le plaid bébé tricoté se pose sur les jambes dans la poussette, habille le transat ou le canapé. "
                      "Ses 90 x 70 cm en font un compagnon facile à emporter.",
                      "Rose, crème, beige, vert sauge ou bleu : chaque coloris a sa page, avec ses photos."]}),
    "lange-bebe": ("Lange", "Lange bébé", {
        "title": "Lange bébé, en mousseline",
        "seo": {"title": "Lange bébé en mousseline imprimé | Calinuage",
                "description": "Lange bébé en mousseline de coton et polyester, 80 x 65 cm, imprimé oursons et bordé de "
                               "franges. Léger, il sert du matin au soir. Livraison offerte."},
        "intro": "Un grand carré de mousseline imprimé d'oursons et bordé de franges, léger et doux.",
        "seo_h2": "À quoi sert un lange bébé",
        "seo_texte": ["Protège-épaule au moment du rot, petite couverture des jours chauds, tapis à langer d'appoint : "
                      "le lange en mousseline sert du matin au soir.",
                      "Coton et polyester, 80 x 65 cm : il se plie dans le sac à langer et se lave facilement."]}),
}

TAILLE = ("Comment choisir la bonne taille ?",
          "Les petites peluches, de 9 à 17 cm, suivent partout : poche, sac, cartable. Les moyennes, de 25 à 42 cm, "
          "sont parfaites pour les câlins du soir. Les grandes, jusqu'à 100 cm, deviennent les reines de la chambre.")
OFFRIR = ("Puis-je l'envoyer directement à la personne qui la reçoit ?",
          "Oui : indiquez simplement son adresse de livraison au moment de la commande.")
RETOUR = ("Et si elle ne plaît pas ?", "Vous avez 14 jours pour changer d'avis : écrivez-nous, nous vous expliquons la marche à suivre.")


def slug(t):
    import re
    import unicodedata
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def _copy_peluche(a, trait, famille):
    # la plus longue formulation qui tient sous 160 caracteres
    meta = max((m for m in [
        f"Peluche {a} {trait}, toute douce, à câliner ou à offrir. Petite ou grande, trouvez celle qui va illuminer ses yeux. Livraison offerte.",
        f"Peluche {a} {trait}, toute douce, à câliner ou à offrir. Petite ou grande, il y a forcément la sienne. Livraison offerte.",
        f"Peluche {a} {trait}, toute douce, à câliner ou à offrir. Trouvez la sienne, livraison offerte.",
    ] if len(m) <= 160), key=len)
    return {
        "title": f"Peluche {a}, toute douce à câliner",
        "seo": {"title": f"Peluche {a} toute douce à offrir | Calinuage", "description": meta},
        "intro": f"Des peluches {a} {trait}, si douces qu'on ne peut plus les lâcher.",
        "seo_h2": f"Bien choisir sa peluche {a}",
        "seo_texte": [
            f"La peluche {a} {trait} : un compagnon qu'on serre le soir, qu'on emmène en vacances et à qui "
            "l'on confie ses secrets. Chez Calinuage, chaque peluche est choisie pour sa douceur et pour sa bouille.",
            f"Petite peluche {a} à glisser dans la poche, ou grande pour les câlins du soir : choisissez la taille "
            f"selon les câlins qu'elle va recevoir. Les autres animaux de la famille {famille.lower()} vous attendent "
            "juste en dessous."],
        "faq": [TAILLE, OFFRIR, RETOUR],
    }


def _copy_doudou(a):
    meta = (f"Doudou {a} tout doux pour les câlins et le dodo, à serrer très fort ou à offrir pour une "
            "naissance. Prévu en double pour la crèche. Livraison offerte.")
    return {
        "title": f"Doudou {a}, tout doux pour les câlins",
        "seo": {"title": f"Doudou {a} tout doux | Calinuage", "description": meta},
        "intro": f"Des doudous {a} tout doux, à serrer très fort au moment du dodo.",
        "seo_h2": f"Bien choisir son doudou {a}",
        "seo_texte": [
            f"Le doudou {a} accompagne les câlins et les siestes : on le serre, on le traîne, on le cherche partout "
            "le matin. Chez Calinuage, chaque doudou est choisi pour sa douceur et pour sa bouille.",
            f"Doudou plat léger pour les premiers câlins, ou doudou {a} en peluche à serrer pour s'endormir : "
            "choisissez celui qui tient bien dans ses petites mains."],
        "faq": [OFFRIR, RETOUR],
    }


def arbre():
    """Liste ordonnee des collections : dict(handle, racine, famille, parent, regle, copy|None, libelle_menu)."""
    sortie = []
    for nom_racine, h_racine, prefixe, familles in RACINES:
        bebe = h_racine == "bebe"
        sortie.append({"handle": h_racine, "racine": h_racine, "famille": None, "parent": None,
                       "regle": [("TYPE", "EQUALS", t) for t in ("Plaid", "Lange", "Couverture")] if bebe else None,
                       "copy": RACINE_BEBE if bebe else None, "menu": nom_racine, "disjonctif": bebe})
        for famille, membres in familles:
            for a, handle, trait in membres:
                h = handle or f"{prefixe}-{slug(a)}"
                if h in BEBE:
                    copy = dict(BEBE[h][2], faq=[OFFRIR, RETOUR])
                elif h in COPY_EXISTANTE:
                    copy = None
                elif prefixe == "peluche":
                    copy = _copy_peluche(a, trait, famille)
                else:
                    copy = _copy_doudou(a)
                if h in BEBE:
                    regle = [("TYPE", "EQUALS", BEBE[h][0])]
                    menu = BEBE[h][1]
                elif prefixe == "peluche":
                    regle = [("TAG", "EQUALS", f"peluche:{slug(a)}")]
                    menu = "Ours en peluche" if h == "ours-en-peluche" else f"Peluche {a}"
                elif prefixe == "doudou" and famille == "Par animal":
                    regle = [("TAG", "EQUALS", f"animal:{slug(a)}")]
                    menu = f"Doudou {a}"
                else:
                    regle = None
                    menu = {"doudou-plat": "Doudou plat", "doudou-personnalise": "Doudou personnalisé",
                            "cadeau-naissance-garcon": "Cadeau de naissance garçon",
                            "coffret-naissance": "Coffret naissance"}[h]
                sortie.append({"handle": h, "racine": h_racine, "famille": famille, "parent": h_racine,
                               "regle": regle, "copy": copy, "menu": menu, "disjonctif": False})
    return sortie


# Racines qui se proposent l'une l'autre dans « À découvrir aussi » (Raji, 23/10 soir).
LIENS_CROISES = {"cadeau-naissance": "bebe", "bebe": "cadeau-naissance"}


def soeurs(noeuds, f):
    """Handles proposés sur la feuille f : sa famille, puis les feuilles de la racine croisée."""
    croisee = LIENS_CROISES.get(f["racine"])
    return ([x["handle"] for x in noeuds if x["parent"] and x["racine"] == f["racine"] and x["famille"] == f["famille"]]
            + [x["handle"] for x in noeuds if x["parent"] and x["racine"] == croisee])


def _rich(paragraphes):
    return json.dumps({"type": "root", "children": [
        {"type": "paragraph", "children": [{"type": "text", "value": p}]} for p in paragraphes]}, ensure_ascii=False)


def _mf(cle, valeur, type_="single_line_text_field"):
    return {"namespace": "cal", "key": cle, "type": type_, "value": valeur}


def _ok(rep, quoi):
    if rep.get("errors"):
        raise RuntimeError(f"{quoi} : {rep['errors']}")
    corps = next(iter(rep["data"].values()))
    if corps.get("userErrors"):
        raise RuntimeError(f"{quoi} : {corps['userErrors']}")
    return corps


def poser(env, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    pubs = graphql(env, "{ publications(first: 20) { nodes { id name } } }", transport=transport)["data"]["publications"]["nodes"]
    en_ligne = next(p["id"] for p in pubs if p["name"] == "Online Store")
    noeuds = arbre()
    ids = {}
    for n in noeuds:
        ex = graphql(env, "query($h: String!) { collectionByHandle(handle: $h) { id } }", {"h": n["handle"]},
                     transport=transport)["data"]["collectionByHandle"]
        if ex:
            ids[n["handle"]] = ex["id"]
            if n["copy"]:
                c = n["copy"]
                _ok(graphql(env, """mutation($c: CollectionInput!) { collectionUpdate(input: $c) { collection { id } userErrors { field message } } }""",
                            {"c": {"id": ex["id"], "title": c["title"], "seo": sj.seo(n["handle"], c["seo"]["title"], c["seo"]["description"]), "descriptionHtml": f"<p>{c['intro']}</p>"}},
                            transport=transport), n["handle"])
            continue
        if not n["copy"]:
            raise SystemExit(f"{n['handle']} absente et sans copy : la creer par catalogue.py")
        c = n["copy"]
        rep = _ok(graphql(env, """mutation($c: CollectionInput!) { collectionCreate(input: $c) { collection { id } userErrors { field message } } }""",
                          {"c": {"title": c["title"], "handle": n["handle"], "seo": sj.seo(n["handle"], c["seo"]["title"], c["seo"]["description"]), "descriptionHtml": f"<p>{c['intro']}</p>",
                                 "ruleSet": {"appliedDisjunctively": n["disjonctif"], "rules": [
                                     {"column": a, "relation": b, "condition": d} for a, b, d in n["regle"]]}}}, transport=transport), n["handle"])
        ids[n["handle"]] = rep["collection"]["id"]
        _ok(graphql(env, """mutation($id: ID!, $p: [PublicationInput!]!) { publishablePublish(id: $id, input: $p) { userErrors { field message } } }""",
                    {"id": ids[n["handle"]], "p": [{"publicationId": en_ligne}]}, transport=transport), n["handle"] + " publication")
        print("  creee :", n["handle"], flush=True)
    # « Ours en peluche » prend aussi les peluches ours (tag peluche:ours), en plus des doudous ours.
    _ok(graphql(env, """mutation($c: CollectionInput!) { collectionUpdate(input: $c) { collection { id } userErrors { field message } } }""",
                {"c": {"id": ids["ours-en-peluche"], "ruleSet": {"appliedDisjunctively": True, "rules": [
                    {"column": "TAG", "relation": "EQUALS", "condition": "animal:ours"},
                    {"column": "TAG", "relation": "EQUALS", "condition": "peluche:ours"}]}}}, transport=transport), "ours-en-peluche regle")
    # Maillage.
    for racine in {n["racine"] for n in noeuds}:
        feuilles = [n for n in noeuds if n["racine"] == racine and n["parent"]]
        mfs = [{"ownerId": ids[racine], **_mf("enfants", json.dumps([ids[f["handle"]] for f in feuilles]), "list.collection_reference")},
               {"ownerId": ids[racine], **_mf("enfants_titre", {"cadeau-naissance": "Nos idées", "bebe": "Pour bébé",
                                                                "doudou": "Nos doudous"}.get(racine, "Par animal"))}]
        for i, f in enumerate(feuilles):
            liees = [ids[h] for h in soeurs(noeuds, f)]
            prec, suiv = feuilles[i - 1], feuilles[(i + 1) % len(feuilles)]
            o = ids[f["handle"]]
            mfs += [{"ownerId": o, **_mf("parent", ids[racine], "collection_reference")},
                    {"ownerId": o, **_mf("precedente", ids[prec["handle"]], "collection_reference")},
                    {"ownerId": o, **_mf("suivante", ids[suiv["handle"]], "collection_reference")},
                    {"ownerId": o, **_mf("soeurs", json.dumps(liees), "list.collection_reference")}]
            c = f["copy"]
            if c:
                mfs += [{"ownerId": o, **_mf("intro", c["intro"])}, {"ownerId": o, **_mf("seo_h2", c["seo_h2"])},
                        {"ownerId": o, **_mf("seo_texte", sj.seo_texte_collection(f["handle"], _rich(c["seo_texte"])), "rich_text_field")},
                        {"ownerId": o, **_mf("faq", json.dumps([{"q": q, "a": a} for q, a in c["faq"]], ensure_ascii=False), "json")}]
        for i in range(0, len(mfs), 25):
            _ok(graphql(env, """mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { metafields { id } userErrors { field message } } }""",
                        {"m": mfs[i:i + 25]}, transport=transport), f"maillage {racine}")
        print(f"maillage {racine} : {len(feuilles)} sous-collections en boucle", flush=True)
    # Chaque fiche peluche lie sa sous-collection (premier tag peluche:x qui a sa collection).
    par_tag = {n["regle"][0][2]: ids[n["handle"]] for n in noeuds if n["regle"] and n["racine"] == "peluche"}
    par_tag["peluche:ours"] = ids["ours-en-peluche"]
    produits = graphql(env, '{ products(first: 100, query: "product_type:Peluche") { nodes { id tags } } }',
                       transport=transport)["data"]["products"]["nodes"]
    mfs = []
    for p in produits:
        cible = next((par_tag[t] for t in p["tags"] if t in par_tag and t != "peluche:highland"), None)
        if cible:
            mfs.append({"ownerId": p["id"], **_mf("collection", cible, "collection_reference")})
    for i in range(0, len(mfs), 25):
        _ok(graphql(env, """mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { metafields { id } userErrors { field message } } }""",
                    {"m": mfs[i:i + 25]}, transport=transport), "fiches -> collection")
    print("fiches liees a leur sous-collection :", len(mfs), "sur", len(produits), flush=True)
    return ids


if __name__ == "__main__":
    if sys.argv[1:] == ["--plan"]:
        for n in arbre():
            print(f"{n['racine']:17} {str(n['famille'])[:18]:18} /collections/{n['handle']:28} {n['menu']:28} {(n['copy'] or {}).get('title', '(copy cats_seo)')}")
    else:
        poser(charger_env("~/.shopify-calinuage.env"))
