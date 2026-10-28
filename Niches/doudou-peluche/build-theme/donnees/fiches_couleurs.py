"""Une couleur ou un animal = une fiche (Raji, 21/10). Les tailles restent un choix sur la fiche.

La fiche d'origine (DSERS) garde la valeur vedette, ses variantes et son mapping fournisseur ; chaque
autre valeur devient un produit neuf (memes SKU fournisseur, memes prix, meme cout), a mapper a la main
dans DSERS. Les fiches d'une meme famille se lient par le metachamp cal.fratrie (pastilles).
H1 = titre = mot-cle a volume en tete (« Peluche panda kawaii 16 cm »).

Usage : python3 donnees/fiches_couleurs.py [--plan] [famille ...]
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import seo_jotaro as sj  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
GID = "gid://shopify/Product/"


def slug(t):
    t = unicodedata.normalize("NFKD", t.lower().replace("œ", "oe").replace("æ", "ae")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def _pourquoi(titre, cartes):
    return {"titre": titre, "cartes": [{"titre": a, "texte": b} for a, b in cartes]}


# --- Gabarits de copy par famille. v = libelle de la valeur (« Panda roux », « Siamois »...) ----------

def kawaii(v):
    a = v.lower()
    return dict(
        titre=f"Peluche {a} kawaii 16 cm, toute ronde",
        seo_titre=f"Peluche {a} kawaii 16 cm, toute douce | Calinuage",
        seo_desc=(f"Une petite peluche {a} kawaii de 16 cm, toute ronde et toute douce, qui tient dans une "
                  "petite main. 14 animaux à collectionner. Livraison offerte."),
        tags=[f"peluche:{slug(v)}", "taille:petite", "serie:kawaii"],
        accroche="Elle tient dans une petite main, et ne la quitte plus.",
        benefices=['Toute petite, et déjà sa préférée',
                   'Dans sa main, partout avec lui',
                   'Sa jumelle chez mamie, jamais seule'],
        pourquoi=_pourquoi('La petite amie qui ne le quitte plus', [
            ('Le coup de foudre du premier regard', f"Le paquet s'ouvre, et cette petite bouille {a} toute ronde trouve aussitôt sa place au creux de sa main. Vous le voyez sourire : c'est gagné."),
            ('Le câlin du soir, sous la joue', "Son poil long et soyeux se cale juste au bon endroit. Le soir, c'est elle qu'il réclame avant de fermer les yeux."),
            ('Une chez vous, une chez mamie', "Avec la formule 1 + 1, la seconde coûte 5 € de moins : sa petite amie l'attend partout, et les au revoir du dimanche soir sont plus doux.")]),
        histoire=[
            "Il y a les peluches qu'on range sur une étagère. Et il y a celle qu'on emmène partout, qu'on serre fort le soir et qu'on cherche dans toute la maison le matin.",
            f"Toute ronde, avec ses yeux qui brillent, cette petite peluche {a} est faite pour les câlins. Son poil long est d'une douceur folle, et ses 16 cm tiennent pile dans une petite main.",
            "Elle a treize copines dans la même série : ours, lapin, panda, pingouin, renard… À offrir seule, ou à collectionner."],
        details=["Taille : 16 cm de haut", "Toucher : peluche à poil long, rembourrage moelleux en fibre",
                 f"Animal : {a}, 13 autres animaux dans la même série"],
        dimensions="16 cm de haut", matiere="Peluche à poil long, rembourrage en fibre")


def chat_couche(v):
    m = v.lower()
    return dict(
        titre=f"Peluche chat {m} couché 25 cm",
        seo_titre=f"Peluche chat {m} couché 25 cm, tout doux | Calinuage",
        seo_desc=(f"Un petit chat {m} allongé aux grands yeux brillants : 25 cm de douceur à câliner ou à "
                  "offrir. Existe en siamois, gris et tricolore. Livraison offerte."),
        tags=["peluche:chat"],
        accroche="Il se roule contre vous, comme un vrai chaton.",
        benefices=["Un regard, et c'est le coup de foudre",
                   'Blotti contre lui, tel un vrai chaton',
                   'Son jumeau chez papi, jamais séparés'],
        pourquoi=_pourquoi("Le chaton qu'il réclamait depuis longtemps", [
            ('Le chaton rêvé, sans les griffes', "Pour l'enfant qui supplie d'avoir un chat : le jour où il le découvre, ses yeux brillent autant que les siens."),
            ('Blotti contre lui, chaque soir', "Son poil velouté se glisse contre la joue. Couché sur l'oreiller, il attend sagement l'histoire du soir."),
            ('Un chez vous, un chez papi', "Avec la formule 1 + 1, le second coûte 5 € de moins : son chaton l'attend dans chacune de ses maisons.")]),
        histoire=[
            "Les oreilles un peu en arrière, la queue relevée, de grands yeux qui vous regardent : ce petit chat est allongé, prêt pour la sieste.",
            f"Son poil est doux et velouté, sa forme ronde se glisse contre la joue. Ce chat {m} a deux frères dans la même famille : choisissez celui qui ressemble au chat de vos rêves."],
        details=["Taille : 25 cm, allongé", "Toucher : peluche douce et veloutée", f"Modèle : {m}"],
        dimensions="25 cm, allongé", matiere="Peluche douce et veloutée")


def chat_noir(v):
    o = v.lower()
    titre = "Peluche chat noir tout rond, 9 à 25 cm" if o == "noires" else "Peluche chat noir oreilles violettes, 9 à 25 cm"
    return dict(
        titre=titre,
        seo_titre={"noires": "Peluche chat noir tout rond, 9 à 25 cm | Calinuage",
                   "violettes": "Peluche chat noir oreilles violettes | Calinuage"}[o],
        seo_desc=(f"Un petit chat noir tout rond aux grands yeux dorés et aux oreilles {o}, en 9, 15 ou 25 cm. "
                  "Le compagnon kawaii qui fait craquer. Livraison offerte."),
        tags=["peluche:chat", "taille:petite"],
        accroche="Une petite boule de douceur aux grands yeux dorés.",
        benefices=["Une boule de douceur qu'il adopte",
                   'Ses yeux dorés veillent sur ses nuits',
                   'Le grand et le petit, jamais séparés'],
        pourquoi=_pourquoi("Le chat noir qu'on adopte au premier regard", [
            ('Adopté au premier regard', "Ses grands yeux dorés et sa bouille toute ronde font fondre dès l'ouverture du paquet. Il ne quitte plus les bras qui l'ont reçu."),
            ('Le gardien des nuits', "Posé sur l'oreiller, il veille de ses grands yeux dorés. Le soir, on le serre fort, et la chambre devient plus douce."),
            ('Le grand et le petit', 'Avec la formule 1 + 1, le second coûte 5 € de moins : un mini dans le cartable, un grand pour les câlins du soir.')]),
        histoire=[
            "Noir comme la nuit, rond comme une balle, avec de grands yeux dorés qui vous regardent tendrement : ce petit chat a tout pour plaire.",
            f"Son tissu velouté est doux sous les doigts, sa petite queue se dresse fièrement, et ses oreilles {o} lui donnent sa bouille à lui. Choisissez sa taille, du mini au grand câlin."],
        details=["Tailles : 9 cm, 15 cm ou 25 cm", "Toucher : peluche veloutée, forme toute ronde", f"Oreilles : {o}"],
        dimensions="9 cm, 15 cm ou 25 cm", matiere="Peluche veloutée")


def phoque(v):
    c = v.lower()
    return dict(
        titre=f"Peluche phoque {c} tout rond 40 cm",
        seo_titre=f"Peluche phoque {c} tout rond 40 cm | Calinuage",
        seo_desc=(f"Un phoque {c} tout rond de 40 cm, les yeux fermés comme s'il dormait. Il se serre comme un "
                  "oreiller, le câlin parfait de la sieste. Livraison offerte."),
        tags=["peluche:phoque"],
        accroche="Il dort déjà. Il n'attend plus que vos bras.",
        benefices=["Un câlin si doux qu'il en bâille déjà",
                   'Sa tête posée dessus, la sieste vient',
                   'Son jumeau chez mamie, même douceur'],
        pourquoi=_pourquoi('Le compagnon des siestes réussies', [
            ('Le câlin qui apaise', "Ses petits yeux fermés et son museau tout rond respirent le calme. Rien qu'à le regarder, la journée agitée retombe."),
            ('Un oreiller qui fait des câlins', 'Rond et moelleux, il se cale sous la tête ou dans les bras. Pour la sieste, la lecture ou un film sous la couette.'),
            ('Le même, chez mamie', "Avec la formule 1 + 1, le second coûte 5 € de moins : la sieste chez mamie a la même douceur qu'à la maison.")]),
        histoire=[
            "Les yeux fermés, le museau tout rond, il a l'air de faire le plus beau rêve du monde. Ce phoque en peluche est une invitation à ralentir.",
            "Avec ses 40 cm et son poil long et duveteux, il se serre comme un oreiller. On le prend pour la sieste, on le garde pour la nuit."],
        details=["Taille : 40 cm", "Toucher : poil long et duveteux, forme toute ronde", f"Coloris : {c}"],
        dimensions="40 cm", matiere="Poil long et duveteux")


def highland(v):
    c = {"Roux": "rousse", "Noir": "noire", "Blanc": "blanche"}[v]
    return dict(
        titre=f"Peluche vache highland {c} 25 cm, toute poilue",
        seo_titre=f"Peluche vache highland {c} 25 cm | Calinuage",
        seo_desc=(f"La vache des Highlands en peluche, {c} : longue frange, petites cornes et poil tout "
                  "ébouriffé. 25 cm de charme à câliner ou à offrir. Livraison offerte."),
        tags=["peluche:vache", "peluche:highland"],
        accroche="Sa frange cache ses yeux, pas son charme.",
        benefices=['Sa frange en bataille, il craque',
                   'Elle veille sur le lit, et sur lui',
                   'Sa jumelle chez papi, jamais loin'],
        pourquoi=_pourquoi("Un petit bout d'Écosse dans la chambre", [
            ('Le cadeau qui sort du lot', "Pour celui qui a déjà des ours et des lapins, la vache highland apporte une touche d'originalité qui plaît aux petits comme aux grands."),
            ('Elle veille sur ses nuits', 'Assise bien droite sur le lit, elle attend le câlin du soir. Sa longue frange cache ses yeux, pas sa tendresse.'),
            ('Une chez vous, une chez papi', "Avec la formule 1 + 1, la seconde coûte 5 € de moins : sa vache highland l'attend des deux côtés.")]),
        histoire=[
            "Comme ses cousines des Highlands, cette petite vache a la frange en bataille, de petites cornes et un long poil qui donne envie de la caresser.",
            f"Assise bien droite du haut de ses 25 cm, toute {c}, elle a tout le charme de la campagne écossaise."],
        details=["Taille : 25 cm, assise", "Toucher : poil long et doux, petites cornes en peluche", f"Coloris : {c}"],
        dimensions="25 cm, assise", matiere="Poil long et doux")


def vache(v):
    c = {"Noir": "noire et blanche", "Rose": "rose", "Bleu": "bleue", "Violet": "violette"}[v]
    return dict(
        titre=f"Peluche vache {c} 30 cm, au grand sourire",
        seo_titre=f"Peluche vache {c} 30 cm | Calinuage",
        seo_desc=(f"Une petite vache {c} au grand sourire brodé, assise et toute douce. 30 cm de tendresse "
                  "à câliner ou à offrir. Livraison offerte."),
        tags=["peluche:vache"],
        accroche="Son grand sourire est contagieux.",
        benefices=['Son sourire, et toute la maison rit',
                   "Son premier bisou du matin, c'est elle",
                   'Sa jumelle chez mamie, même sourire'],
        pourquoi=_pourquoi('La vache la plus joyeuse du pré', [
            ('Un sourire qui fait du bien', "Avec son museau tout rond et son large sourire, elle donne envie de sourire à son tour."),
            ('Le premier bisou du matin', "Le matin, c'est la première qu'il embrasse ; le soir, la dernière qu'il serre. Ses gros sabots moelleux appellent les câlins."),
            ('Une chez vous, une chez mamie', "Avec la formule 1 + 1, la seconde coûte 5 € de moins : son grand sourire l'attend dans chaque maison.")]),
        histoire=[
            "Le museau tout rond, de petites cornes et un sourire qui ne la quitte jamais : cette vache en peluche, c'est la bonne humeur faite câlin.",
            f"Assise sur ses gros sabots moelleux, toute {c}, elle a la taille parfaite pour se blottir dans les bras."],
        details=["Taille : 30 cm, assise", "Toucher : poil doux, sabots moelleux", f"Coloris : {c}"],
        dimensions="30 cm, assise", matiere="Poil doux")


def dinosaure(v):
    c = v.lower()
    return dict(
        titre=f"Peluche dinosaure T-rex {c}, de 40 à 100 cm",
        seo_titre=f"Peluche dinosaure T-rex {c}, 40 à 100 cm | Calinuage",
        seo_desc=(f"Un T-rex {c} au grand sourire, de 40 à 100 cm. Le dinosaure géant qui fait rêver tous les "
                  "fans de dinos, version câlin. Livraison offerte."),
        tags=["peluche:dinosaure"],
        accroche="Un T-rex terrible, mais de tendresse.",
        benefices=['Son propre T-rex, le rêve devenu vrai',
                   'Terrible le jour, tendre au coucher',
                   'Son jumeau chez mamie, même aventure'],
        pourquoi=_pourquoi('Le roi des dinosaures, version câlin', [
            ('Le rêve des fans de dinos', "Pour l'enfant qui connaît tous les dinosaures par cœur, recevoir son propre T-rex, c'est le cadeau de l'année."),
            ('Terrible le jour, tendre le soir', 'Le jour, il impressionne les copains. Le soir, ses dents en tissu et son ventre moelleux en font le meilleur des câlins.'),
            ('Un chez vous, un chez mamie', "Avec la formule 1 + 1, le second coûte 5 € de moins : son T-rex l'attend partout où il dort.")]),
        histoire=[
            "De grosses pattes, une longue queue et un sourire plein de dents : ce T-rex-là ne chasse qu'une chose, les câlins.",
            "Choisissez sa taille : 40 cm pour dormir avec lui, jusqu'à 100 cm pour un géant qui en impose dans la chambre."],
        details=["Tailles : 40, 55, 70 ou 100 cm", "Toucher : peluche douce, ventre moelleux", f"Coloris : {c}"],
        dimensions="40, 55, 70 ou 100 cm", matiere="Peluche douce")


def allongee(v):
    a = v.lower()
    return dict(
        titre=f"Peluche {a} allongée 35 cm, toute molle",
        seo_titre=f"Peluche {a} allongée 35 cm, toute douce | Calinuage",
        seo_desc=(f"Une peluche {a} allongée de 35 cm, au poil soyeux et au corps tout mou, prête pour la "
                  "sieste. Le câlin qui s'étire. Livraison offerte."),
        tags=[f"peluche:{slug(v)}"],
        accroche="Allongée de tout son long, elle attend le câlin du soir.",
        benefices=["Elle s'étire, et le câlin commence",
                   'Contre elle, ses yeux se ferment seuls',
                   'Sa jumelle chez papi, le même câlin'],
        pourquoi=_pourquoi('La peluche qui fait la sieste avec lui', [
            ('Toute molle, toute douce', "Ses pattes s'étirent, son corps se laisse aller dans les bras. Elle épouse chaque câlin, comme un petit animal endormi."),
            ('Pour la sieste et le soir', 'Posée sur la couette, elle invite au repos. Il se blottit contre elle, et ses yeux se ferment tout seuls.'),
            ('Une chez vous, une chez papi', "Avec la formule 1 + 1, la seconde coûte 5 € de moins : le même câlin l'attend dans chaque maison.")]),
        histoire=[
            f"Elle s'étire de tout son long sur le lit, les pattes en avant, comme un animal qui fait la sieste au soleil. Cette peluche {a} allongée est une invitation au câlin.",
            "Son poil soyeux et son corps tout mou se lovent dans les bras. Avec ses 35 cm, elle accompagne la sieste, l'histoire du soir et les longues nuits."],
        details=["Taille : 35 cm, allongée", "Toucher : poil soyeux, corps tout mou", f"Animal : {a}"],
        dimensions="35 cm, allongée", matiere="Poil soyeux")


# famille : fiche d'origine (cle de fiches_peluches), option scindee, valeur vedette, titre des pastilles,
# gabarit, cles des slides « famille » du carrousel reprises sur les pages soeurs.
FAMILLES = {
    "kawaii-16": dict(option="Animal", vedette="Ours", pastilles="Animal", gabarit=kawaii, slides=["01", "07"]),
    "chat-couche-25": dict(option="Modèle", vedette="Siamois", pastilles="Modèle", gabarit=chat_couche, slides=["05", "07"]),
    "chat-noir-rond": dict(option="Oreilles", vedette="Noires", pastilles="Oreilles", gabarit=chat_noir, slides=["05", "07"]),
    "phoque-40": dict(option="Coloris", vedette="Bleu", pastilles="Coloris", gabarit=phoque, slides=["01", "07"]),
    "highland-25": dict(option="Coloris", vedette="Roux", pastilles="Coloris", gabarit=highland, slides=[]),
    "vache-30": dict(option="Coloris", vedette="Noir", pastilles="Coloris", gabarit=vache, slides=[]),
    "dinosaure": dict(option="Coloris", vedette="Vert", pastilles="Coloris", gabarit=dinosaure, slides=["05", "07"]),
    "allongee-35": dict(option="Animal", vedette="Lion", pastilles="Animal", gabarit=allongee, slides=["01", "07"]),
}


# Valeurs relevees le 21/10 sur les fiches d'origine (le script relit Shopify et refuse un ecart).
VALEURS = {
    "kawaii-16": ["Ours", "Éléphant", "Lapin", "Pingouin", "Panda", "Loutre", "Tigre", "Mouton", "Cochon", "Chien", "Renard", "Panda roux", "Poussin", "Chat"],
    "chat-couche-25": ["Tricolore", "Siamois", "Gris"],
    "chat-noir-rond": ["Noires", "Violettes"],
    "phoque-40": ["Brun", "Bleu", "Blanc"],
    "highland-25": ["Noir", "Roux", "Blanc"],
    "vache-30": ["Noir", "Rose", "Bleu", "Violet"],
    "dinosaure": ["Gris", "Vert"],
    "allongee-35": ["Lion", "Lapin", "Cochon", "Éléphant", "Vache"],
}


def handle_de(titre):
    return slug(titre.split(",")[0])


def fiche(famille, valeur, familles=None):
    f = (familles or FAMILLES)[famille]["gabarit"](valeur)
    f["handle"] = handle_de(f["titre"])
    f["pastille"] = valeur
    return f


SEULES = {"fiches_peluches": ("FICHES", ["lapin-grognon", "westie-42", "requin", "loup-17"]),
          "fiches_nouvelles": ("FICHES_NOUV", ["girafe", "tortue", "herisson", "avocat", "ours-coeur"]),
          "fiches_bebe": ("FICHES_BEBE", ["lange-oursons"])}


def pages_publiees():
    """(handle, cle de famille ou de fiche, fiche) de chaque page produit en ligne : familles scindees + fiches seules."""
    import importlib
    import fiches_bebe as fb
    import fiches_nouvelles as fn
    pages = [(fiche(fam, v, fams)["handle"], fam, fiche(fam, v, fams))
             for fams, valeurs in ((FAMILLES, VALEURS), (fn.FAMILLES_NOUV, fn.VALEURS_NOUV), (fb.FAMILLES_BEBE, fb.VALEURS_BEBE))
             for fam, vals in valeurs.items() for v in vals]
    for module, (catalogue, cles) in SEULES.items():
        fiches = getattr(importlib.import_module(module), catalogue)
        pages += [(fiches[c]["handle"], c, fiches[c]) for c in cles]
    return pages


def _description(f):
    return sj.description_fiche(f.get("handle"), "".join(f"<p>{p}</p>" for p in f["histoire"])
                                + "<ul>" + "".join(f"<li>{d}</li>" for d in f["details"]) + "</ul>")


def _mf(cle, valeur, type_="single_line_text_field"):
    return {"namespace": "cal", "key": cle, "type": type_, "value": valeur}


def metachamps(f, famille, familles=None):
    conf = (familles or FAMILLES)[famille]
    return [_mf("format", conf.get("format", "peluche")), _mf("accroche", f["accroche"]),
            _mf("benefices", json.dumps(f["benefices"], ensure_ascii=False), "list.single_line_text_field"),
            _mf("pourquoi", json.dumps(f["pourquoi"], ensure_ascii=False), "json"),
            *[_mf(k, f[k]) for k in ("dimensions", "matiere") if f[k]],  # vide = refuse par Shopify
            _mf("pastille", f["pastille"]), _mf("fratrie_titre", conf["pastilles"])]


def _ok(rep, quoi):
    if rep.get("errors"):
        raise RuntimeError(f"{quoi} : {rep['errors']}")
    corps = next(iter(rep["data"].values()))
    erreurs = corps.get("userErrors") or []
    if erreurs:
        raise RuntimeError(f"{quoi} : {erreurs}")
    return corps


LIRE = """query($id: ID!) { product(id: $id) { id handle options { name } media(first: 60) { nodes { id alt } }
  variants(first: 100) { nodes { id price sku selectedOptions { name value } inventoryItem { unitCost { amount } }
  media(first: 1) { nodes { id } } } } } }"""


def poser_famille(env, famille, transport=None, familles=None, valeurs=None):
    """familles / valeurs : tables d'un autre catalogue (bebe) ; statut, type et format y sont portes.
    Famille ACTIVE : creation puis bascule d'un coup. Sinon : creation seule, bascule plus tard."""
    membres = creer_famille(env, famille, transport, familles, valeurs)
    if (familles or FAMILLES)[famille].get("statut", "ACTIVE") == "ACTIVE":
        basculer_famille(env, famille, membres, transport, familles)
    else:
        print(f"famille {famille} : {len(membres)} fiches, en brouillon, origine intacte", flush=True)
    return membres


def _lire_origine(env, famille, transport=None, familles=None):
    import fiches_peluches
    conf = (familles or FAMILLES)[famille]
    src = conf.get("fiches", fiches_peluches.FICHES)[famille]["id"]
    p = graphql(env, LIRE, {"id": src}, transport=transport)["data"]["product"]
    par_valeur = {}
    for v in p["variants"]["nodes"]:
        par_valeur.setdefault(next(s["value"] for s in v["selectedOptions"] if s["name"] == conf["option"]), []).append(v)
    return src, p, par_valeur


def creer_famille(env, famille, transport=None, familles=None, valeurs=None):
    """Pages neuves des valeurs non vedettes, au statut de la famille ; l'origine n'est pas touchee.
    Rend {valeur: id produit}, dans l'ordre des variantes d'origine (l'origine pour la vedette)."""
    import fiches_peluches
    import carrousel_peluches as cp
    conf = (familles or FAMILLES)[famille]
    vals = (valeurs or VALEURS)[famille]
    statut = conf.get("statut", "ACTIVE")
    src = conf.get("fiches", fiches_peluches.FICHES)[famille]["id"]
    p = graphql(env, LIRE, {"id": src}, transport=transport)["data"]["product"]
    opt = conf["option"]
    autres_opts = [o["name"] for o in p["options"] if o["name"] != opt]
    par_valeur = {}
    lues = {next(s["value"] for s in v["selectedOptions"] if s["name"] == opt) for v in p["variants"]["nodes"]}
    if not lues <= set(vals):
        raise SystemExit(f"{famille} : valeurs inattendues {lues - set(vals)}")
    for v in p["variants"]["nodes"]:
        val = next(s["value"] for s in v["selectedOptions"] if s["name"] == opt)
        par_valeur.setdefault(val, []).append(v)
    alts = dict(cp.GALERIES[famille]["ordre"])
    noms = {s[0]: s[1] for s in cp.PRODUITS[famille]["slides"]}
    alts_famille = {alts[noms[c]] for c in conf["slides"]}
    slides_famille = [m["id"] for m in p["media"]["nodes"] if m["alt"] in alts_famille]
    membres = {}  # valeur -> id produit
    for valeur, variantes in par_valeur.items():
        f = fiche(famille, valeur, familles)
        if valeur == conf["vedette"]:
            membres[valeur] = src
            continue
        photo = [variantes[0]["media"]["nodes"][0]["id"]] if variantes[0]["media"]["nodes"] else []
        existant = graphql(env, "query($h: String!) { productByIdentifier(identifier: {handle: $h}) { id } }",
                           {"h": f["handle"]}, transport=transport)["data"]["productByIdentifier"]
        entree = {
            "title": f["titre"], "handle": f["handle"], "status": statut, "productType": conf.get("type", "Peluche"),
            "vendor": "Calinuage", "tags": f["tags"], "descriptionHtml": _description(f),
            "seo": sj.seo(f["handle"], f["seo_titre"], f["seo_desc"]), "metafields": metachamps(f, famille, familles),
            "files": [{"id": i} for i in photo + slides_famille],
        }
        if conf.get("gabarit_theme"):
            entree["templateSuffix"] = conf["gabarit_theme"]
        if autres_opts:
            entree["productOptions"] = [{"name": o, "values": [{"name": n} for n in dict.fromkeys(
                s["value"] for v in variantes for s in v["selectedOptions"] if s["name"] == o)]} for o in autres_opts]
        entree["variants"] = [{
            "optionValues": [{"optionName": s["name"], "name": s["value"]} for s in v["selectedOptions"] if s["name"] != opt]
                            or [{"optionName": "Title", "name": "Default Title"}],
            "price": v["price"], "sku": v["sku"], "inventoryPolicy": "CONTINUE",
            "inventoryItem": {"tracked": False, "cost": (v["inventoryItem"]["unitCost"] or {}).get("amount")},
            **({"file": {"id": photo[0]}} if photo else {}),
        } for v in variantes]
        if not autres_opts:
            entree["productOptions"] = [{"name": "Title", "values": [{"name": "Default Title"}]}]
        if existant:
            entree["id"] = existant["id"]
        rep = _ok(graphql(env, """mutation($p: ProductSetInput!) { productSet(synchronous: true, input: $p) {
          product { id handle } userErrors { field message } } }""", {"p": entree}, transport=transport), f"{famille} {valeur}")
        membres[valeur] = rep["product"]["id"]
        print(f"  {'mise a jour' if existant else 'creee'} : {rep['product']['handle']}", flush=True)
    return membres


def basculer_famille(env, famille, membres, transport=None, familles=None):
    """Origine : copy de la vedette, variantes des autres valeurs retirees ; fratrie ; pages neuves ACTIVE et publiees."""
    conf = (familles or FAMILLES)[famille]
    src, p, par_valeur = _lire_origine(env, famille, transport, familles)
    ordre = list(membres.values())
    if len(ordre) < 2:  # relance de --creer après bascule : on viderait les pastilles de l'origine
        raise SystemExit(f"{famille} : fratrie d'un seul membre, bascule refusee")
    # Ordre sûr (revue du 23/10) : pages neuves en ligne, puis fratrie, puis seulement l'origine réduite.
    for pid in ordre:
        if pid != src:
            _ok(graphql(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { id } userErrors { field message } } }""",
                        {"p": {"id": pid, "status": "ACTIVE"}}, transport=transport), f"{famille} activation")
    pubs = graphql(env, "{ publications(first: 20) { nodes { id name } } }", transport=transport)["data"]["publications"]["nodes"]
    en_ligne = next(x["id"] for x in pubs if x["name"] == "Online Store")
    for pid in ordre:
        if pid != src:
            _ok(graphql(env, """mutation($id: ID!, $p: [PublicationInput!]!) { publishablePublish(id: $id, input: $p) { userErrors { field message } } }""",
                        {"id": pid, "p": [{"publicationId": en_ligne}]}, transport=transport), f"{famille} publication")
    # Fratrie : chaque fiche liste toute la famille, dans l'ordre des valeurs d'origine.
    for pid in ordre:
        _ok(graphql(env, """mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { metafields { id } userErrors { field message } } }""",
                    {"m": [{"ownerId": pid, "namespace": "cal", "key": "fratrie", "type": "list.product_reference",
                            "value": json.dumps(ordre)}]}, transport=transport), f"{famille} fratrie")
    # Fiche vedette : copy et H1 du gabarit, variantes des autres valeurs retirees.
    f = fiche(famille, conf["vedette"], familles)
    _ok(graphql(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { id } userErrors { field message } } }""",
                {"p": {"id": src, "title": f["titre"], "handle": f["handle"], "redirectNewHandle": True,
                       "descriptionHtml": _description(f), "tags": f["tags"],
                       "seo": sj.seo(f["handle"], f["seo_titre"], f["seo_desc"]),
                       "metafields": metachamps(f, famille, familles),
                       **({"templateSuffix": conf["gabarit_theme"]} if conf.get("gabarit_theme") else {})}},
                transport=transport), f"{famille} vedette")
    a_retirer = [v["id"] for val, vs in par_valeur.items() if val != conf["vedette"] for v in vs]
    if a_retirer:
        _ok(graphql(env, """mutation($pid: ID!, $ids: [ID!]!) { productVariantsBulkDelete(productId: $pid, variantsIds: $ids) {
          product { id } userErrors { field message } } }""", {"pid": src, "ids": a_retirer}, transport=transport), f"{famille} variantes")
        # Photos des valeurs parties : elles vivent desormais sur leur propre fiche.
        parties = [vs[0]["media"]["nodes"][0]["id"] for val, vs in par_valeur.items()
                   if val != conf["vedette"] and vs[0]["media"]["nodes"]]
        if parties:
            _ok(graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { files { id } userErrors { field message } } }""",
                        {"f": [{"id": i, "referencesToRemove": [src]} for i in dict.fromkeys(parties)]}, transport=transport), f"{famille} photos")
    print(f"famille {famille} : {len(ordre)} fiches en ligne", flush=True)


def actualiser_famille(env, famille, membres, transport=None, familles=None):
    """Réécrit titre, texte, SEO et métachamps de toutes les pages d'une famille déjà basculée (handles inchangés)."""
    for valeur, pid in membres.items():
        f = fiche(famille, valeur, familles)
        _ok(graphql(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) { product { id } userErrors { field message } } }""",
                    {"p": {"id": pid, "title": f["titre"], "descriptionHtml": _description(f),
                           "seo": sj.seo(f["handle"], f["seo_titre"], f["seo_desc"]),
                           "metafields": metachamps(f, famille, familles)}}, transport=transport), f"{famille} {valeur}")
    print(f"famille {famille} : {len(membres)} pages actualisees", flush=True)


def plan(familles):
    for fam in familles:
        conf = FAMILLES[fam]
        print("==", fam, "| vedette :", conf["vedette"])


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--plan":
        plan(args[1:] or list(FAMILLES))
    else:
        env = charger_env("~/.shopify-calinuage.env")
        verifier_boutique(env, BOUTIQUE)
        for fam in args or list(FAMILLES):
            poser_famille(env, fam)
