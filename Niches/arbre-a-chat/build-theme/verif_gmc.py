#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les 15 controles de conformite GMC, tels que Google les voit sur le live.

Ce harnais est ecrit AVANT les corrections : au premier lancement il doit echouer
sur 10 des 12 premiers : seuls les deux controles de non regression (prix, metachamps)
partent
au vert. Chaque tache du plan en fait passer un groupe au vert.

Usage : python3 verif_gmc.py
Sortie : une ligne par controle, code 1 si un seul echoue.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BASE = "https://chateliers.com"
UA = {"User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"}

# La chaine de delai, une seule fois dans le code, comme sur le site.
DELAI_PREPARATION = "1 à 3 jours ouvrés"
DELAI_ACHEMINEMENT = "3 à 17 jours ouvrés"
DELAI_TOTAL = "4 à 20 jours ouvrés"

PAGES_DELAI = ["/pages/livraison", "/policies/shipping-policy"]
# « bois massif » tout nu condamnerait deux phrases legitimes : le dementi de la
# fiche 184 (« pas en bois massif ») et le conseil de bricolage d'un guide
# (« prevoyez du bois massif ou du contreplaque »). Ce qui est interdit, c'est
# d'AFFIRMER la matiere sur un produit vendu, donc on cherche les deux formules
# qui affirment, pas la matiere elle-meme.
INTERDITS_GLOBAUX = [
    "xpédié de France", "xpédiée de France", "xpédiés de France",
    "xpédié depuis la France", "xpédiée depuis la France",
    "Rétractation 14 jours",
    "à chat en bois massif", "modèle en bois massif",
]
INTERDITS_FICHES = ["PAWZ", "AliExpress", "AMT0279", "B0CQXKC4FD"]

# Trois promesses que l'execution du store ne peut pas tenir, retirees le 14/09.
# Elles reviennent des qu'un generateur de fiche rejoue une vieille donnee, donc
# elles se surveillent comme les autres.
PROMESSES_INTENABLES = [
    # le colis part du fournisseur : le vendeur ne peut rien y glisser
    "le guide et le jouet à mâcher",
    "envoyé avec chaque arbre",
    "LIVRÉ AVEC CHAQUE ARBRE",
    # aucune remise automatique ne donne le jouet
    "Il est offert, vraiment ?",
    "Il part dans le carton de toute formule complète",
    # zero arbre sur sept ne publie de charge, et deux fiches disent le contraire
    "charge et diamètre des poteaux",
    "la charge et le diamètre des poteaux",
    "diamètre des poteaux et charge par plateau",
]

resultats = []


def dit(ok, libelle, detail=""):
    resultats.append(ok)
    print(f"  {'OK   ' if ok else 'ECHEC'} {libelle}{(' : ' + detail) if detail else ''}")


def _reessayer(fn, quoi, essais=4):
    """Le storefront rend 429 des qu'on enchaine les requetes de panier.

    On patiente de facon croissante plutot que d'abandonner : un 429 dit
    « trop vite », pas « interdit », et le confondre avec un echec de controle
    ferait passer un vrai defaut pour un probleme de reseau.
    """
    for essai in range(essais):
        try:
            return fn()
        except urllib.error.HTTPError as e:
            if e.code != 429 or essai == essais - 1:
                raise
            attente = 15 * (essai + 1)
            print(f"    429 sur {quoi}, nouvelle tentative dans {attente} s")
            time.sleep(attente)


_cache = {}


def lire(chemin):
    """Une seule requete par URL sur toute la passe.

    Le harnais touche 24 URL et deux controles en relisent 20 : sans ce cache on
    recharge la meme page deux fois et le storefront finit par throttler. Un 429
    ne se voit pas au code HTTP, il se sert comme une page de 9 Ko : on le detecte
    a la taille, et on preferera echouer bruyamment qu'affirmer un faux vert.
    """
    if chemin in _cache:
        return _cache[chemin]
    # Le harnais lit 24 pages : enchainees sans pause elles declenchent le 429,
    # alors que chacune prise seule repond 200. On se cale sur un rythme de
    # crawler plutot que de courir apres des faux echecs.
    if _cache:
        time.sleep(2)
    req = urllib.request.Request(BASE + chemin, headers=UA)
    r = _reessayer(lambda: urllib.request.urlopen(req, timeout=60), chemin)
    with r:
        corps = r.read().decode("utf-8", "replace")
    if len(corps) < 40000:
        raise RuntimeError(f"{chemin} rend {len(corps)} octets, storefront probablement throttle")
    _cache[chemin] = corps
    return corps


THEME = "gid://shopify/OnlineStoreTheme/199887847807"


def fichiers_theme():
    """Tous les fichiers du theme live, pagines.

    theme.files plafonne a 250 et le theme en compte plus de 500 : sans
    pagination, un audit rend « rien a signaler » en ratant la fin.
    """
    q = """query($id:ID!,$c:String){ theme(id:$id){ files(first:250, after:$c){
             pageInfo{hasNextPage endCursor}
             nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
    out, c = {}, None
    while True:
        d = gql(q, {"id": THEME, "c": c})["data"]["theme"]["files"]
        for n in d["nodes"]:
            out[n["filename"]] = (n["body"] or {}).get("content", "") or ""
        if not d["pageInfo"]["hasNextPage"]:
            break
        c = d["pageInfo"]["endCursor"]
    return out


def handles_actifs():
    q = """{ products(first:50){ nodes{ handle status onlineStoreUrl title descriptionHtml
            variants(first:20){ nodes{ price } }
            metafields(first:25){ nodes{ namespace key } } } } }"""
    return gql(q)["data"]["products"]["nodes"]


_panier = None


def panier():
    """Un seul panier pour toute la passe, remplis une fois.

    Un panier vide ne renvoie aucun tarif : sans article, les trois pays se
    ressembleraient et les controles passeraient au vert sans rien prouver.
    Trois ajouts d'affilee declenchent en revanche le 429, d'ou l'ajout unique.
    """
    global _panier
    if _panier is not None:
        return _panier
    q = """{ products(first:1, query:"status:active"){ nodes{ variants(first:1){ nodes{ id } } } } }"""
    vid = gql(q)["data"]["products"]["nodes"][0]["variants"]["nodes"][0]["id"].split("/")[-1]
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    corps = json.dumps({"items": [{"id": int(vid), "quantity": 1}]}).encode()
    req = urllib.request.Request(BASE + "/cart/add.js", data=corps,
                                 headers={**UA, "Content-Type": "application/json"})
    _reessayer(lambda: op.open(req, timeout=60), "/cart/add.js")
    _panier = op
    return op


def tarifs(pays, cp):
    """Tarifs reels du checkout pour un pays, sur le panier deja rempli."""
    op = panier()
    qs = urllib.parse.urlencode({"shipping_address[country]": pays, "shipping_address[zip]": cp})
    demande = urllib.request.Request(BASE + "/cart/shipping_rates.json?" + qs, headers=UA)
    r = _reessayer(lambda: op.open(demande, timeout=60), f"shipping_rates {pays}")
    with r:
        return json.load(r)["shipping_rates"]


print("Controles GMC sur le live")

# 1 a 4 : les pays vendus et les promesses du checkout.
# Un 429 sur le panier n'est pas un verdict : il ne doit ni faire passer un
# controle au vert, ni empecher les huit suivants de tourner. On marque
# NON MESURE, ce qui compte comme echec sans se faire passer pour un defaut.
def non_mesure(libelle, pourquoi):
    resultats.append(False)
    print(f"  ?     {libelle} : NON MESURE, {pourquoi}")


try:
    # La France se demande EN PREMIER, sur un panier neuf. Interroger d'abord un
    # pays sans zone laisse le panier dans un etat ou la requete suivante rend une
    # liste vide : on lirait « la France ne livre plus », ce qui est faux et ce qui
    # ferait courir apres un incident inexistant.
    fr = tarifs("FR", "59120")
    noms = sorted(r["name"] for r in fr)
    dit(noms == ["Livraison offerte"] and fr and fr[0]["price"] == "0.00",
        "3. France : une seule methode, offerte", str(noms))
    dit(bool(fr) and all(not r["delivery_days"] for r in fr),
        "4. Aucune date de livraison promise au checkout",
        str([(r["name"], r["delivery_days"]) for r in fr]))

    try:
        dit(tarifs("BE", "1000") == [], "1. Belgique ne recoit aucun tarif")
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise
        dit(True, "1. Belgique ne recoit aucun tarif", "checkout refuse le pays")
    try:
        dit(tarifs("CH", "1200") == [], "2. Suisse ne recoit aucun tarif")
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise
        dit(True, "2. Suisse ne recoit aucun tarif", "checkout refuse le pays")
except urllib.error.HTTPError as e:
    if e.code != 429:
        raise
    for libelle in ("3. France : une seule methode, offerte",
                    "4. Aucune date de livraison promise au checkout",
                    "1. Belgique ne recoit aucun tarif",
                    "2. Suisse ne recoit aucun tarif")[len(resultats):]:
        non_mesure(libelle, "storefront throttle sur le panier, relancer plus tard")

# 5 : le delai decompose, au mot pres, sur les deux URL
corps_delai = {c: lire(c) for c in PAGES_DELAI}
manque = [c for c in PAGES_DELAI
          if not all(v in corps_delai[c] for v in (DELAI_PREPARATION, DELAI_ACHEMINEMENT, DELAI_TOTAL))]
dit(not manque, "5. Delai decompose present sur page et policy", str(manque))

# 6 : plus de noindex sur les deux pages que GMC crawle
rx = re.compile(r'name="robots"[^>]*noindex')
encore = [c for c in PAGES_DELAI if rx.search(corps_delai[c])]
dit(not encore, "6. Ni la page Livraison ni la policy ne sont en noindex", str(encore))

# 7 : plus aucune trace d'Express
avec_express = [c for c in PAGES_DELAI if "Express" in corps_delai[c]]
dit(not avec_express, "7. Plus de mention Express", str(avec_express))

# 8 : les chaines interdites, dans TOUT le contenu, pas seulement sur 24 URL.
# La premiere version ne lisait que l'accueil, trois pages et les fiches. Elle a
# laisse passer « expedie depuis la France » dans un article de blog, que Raji a
# vu avant le harnais. On interroge donc l'API plutot que le storefront : c'est
# exhaustif, et ca ne se fait pas throttler.
produits = handles_actifs()
actifs = [p for p in produits if p["status"] == "ACTIVE" and p["onlineStoreUrl"]]

CONTENU = """{
  products(first:60){ nodes{ handle status descriptionHtml
      metafields(first:40){ nodes{ namespace key value } } } }
  pages(first:40){ nodes{ handle body } }
  articles(first:60){ nodes{ handle title body summary } }
  collections(first:30){ nodes{ handle descriptionHtml
      metafields(first:20){ nodes{ namespace key value } } } }
}"""


def corpus():
    """(ou, texte) pour chaque morceau de contenu que Google peut lire."""
    d = gql(CONTENU)["data"]
    for p in d["products"]["nodes"]:
        yield f"produit/{p['handle']}", p["descriptionHtml"] or ""
        for m in p["metafields"]["nodes"]:
            yield f"produit/{p['handle']}/{m['namespace']}.{m['key']}", str(m["value"])
    for pg in d["pages"]["nodes"]:
        yield f"page/{pg['handle']}", pg["body"] or ""
    for a in d["articles"]["nodes"]:
        yield f"article/{a['handle']}", f"{a['title']} {a['body'] or ''} {a['summary'] or ''}"
    for c in d["collections"]["nodes"]:
        yield f"collection/{c['handle']}", c["descriptionHtml"] or ""
        for m in c["metafields"]["nodes"]:
            yield f"collection/{c['handle']}/{m['namespace']}.{m['key']}", str(m["value"])


fautes = []
for ou, texte in corpus():
    for mot in INTERDITS_GLOBAUX:
        if mot in texte:
            fautes.append((ou, mot))
# Le theme porte le reste : bandeaux, pieds de page, socles de fiche.
for f, contenu in fichiers_theme().items():
    for mot in INTERDITS_GLOBAUX:
        if mot in contenu:
            fautes.append((f"theme/{f}", mot))
dit(not fautes, "8. Aucune chaine interdite, contenu et theme", str(fautes[:8]))

# Le controle porte sur le HTML SERVI, pas sur la description admin : les trois
# references fournisseur vivent dans des metachamps (specs.matieres, fiche.bandes),
# donc un controle qui ne lirait que descriptionHtml rendrait un faux vert.
refs = []
for p in actifs:
    c = lire(f"/products/{p['handle']}")
    for mot in INTERDITS_FICHES:
        if mot.lower() in c.lower():
            refs.append((p["handle"], mot))
    for mot in INTERDITS_FICHES:
        if mot.lower() in p["descriptionHtml"].lower() or mot.lower() in p["title"].lower():
            refs.append((p["handle"], mot + " (admin)"))
dit(not refs, "9. Aucune reference fournisseur dans les fiches", str(sorted(set(refs))))

# 10 : le titre du Massif
massif = [p for p in produits if p["handle"] == "le-massif"][0]
dit(massif["title"] == "Le Massif · arbre à chat en bois", "10. Titre du Massif", massif["title"])

# 11 : non regression, prix JSON-LD egal au prix admin
ecarts = []
for p in actifs:
    c = lire(f"/products/{p['handle']}")
    bloc = re.findall(r'type="application/ld\+json"[^>]*>(.*?)</script>', c, re.S)
    prix_page = None
    for b in bloc:
        try:
            d = json.loads(b)
        except Exception:
            continue
        for d2 in (d if isinstance(d, list) else [d]):
            if d2.get("@type") == "Product":
                o = d2.get("offers")
                o = o[0] if isinstance(o, list) else o
                prix_page = float(o.get("price") or o.get("lowPrice"))
    prix_admin = min(float(v["price"]) for v in p["variants"]["nodes"])
    if prix_page is None or abs(prix_page - prix_admin) > 0.005:
        ecarts.append((p["handle"], prix_admin, prix_page))
dit(not ecarts, "11. Prix JSON-LD egal au prix admin", str(ecarts))

# 12 : non regression, les trois metachamps GMC sur tous les produits
attendus = {"custom_product", "condition", "google_product_category"}
sans = [p["handle"] for p in produits
        if not attendus <= {m["key"] for m in p["metafields"]["nodes"]
                            if m["namespace"] == "mm-google-shopping"}]
dit(not sans, "12. Metachamps GMC sur tous les produits", str(sans))

# 13 : les promesses intenables, dans le contenu et dans le theme
tenues = []
for ou, texte in corpus():
    for mot in PROMESSES_INTENABLES:
        if mot in texte:
            tenues.append((ou, mot))
for f, contenu in fichiers_theme().items():
    for mot in PROMESSES_INTENABLES:
        if mot in contenu:
            tenues.append((f"theme/{f}", mot))
dit(not tenues, "13. Aucune promesse que l'execution ne tient pas", str(tenues[:6]))

# 14 : tout ce qui s'affiche OFFERT doit etre livre par une remise ou par le carton.
# Le jouet est un SKU vendu 4,90 EUR : s'il reapparait dans une liste d'offerts
# sans remise qui le donne, le client paie et ne recoit rien.
JOUET = "jouet-a-macher-a-lherbe-a-chat"
donnes = set()
for n in gql("""{ automaticDiscountNodes(first:20){ nodes{ automaticDiscount{
                   ... on DiscountAutomaticBxgy { status customerGets{ items{
                     ... on DiscountProducts { products(first:25){ nodes{ handle } } } } } } } } } }"""
             )["data"]["automaticDiscountNodes"]["nodes"]:
    d = n["automaticDiscount"]
    if d.get("status") != "ACTIVE":
        continue
    for p in ((d.get("customerGets") or {}).get("items") or {}).get("products", {}).get("nodes", []):
        donnes.add(p["handle"])

annonces = []
for p in gql("""{ products(first:60){ nodes{ handle
                   metafields(first:40){ nodes{ namespace key value } } } } }"""
             )["data"]["products"]["nodes"]:
    for m in p["metafields"]["nodes"]:
        if m["key"] not in ("offerts", "paliers"):
            continue
        try:
            data = json.loads(m["value"])
        except Exception:
            continue
        # On ne regarde QUE les listes d'offerts. Sur la fiche du jouet lui-meme,
        # son handle apparait legitimement comme composant d'un palier : le
        # confondre avec une promesse de cadeau rendrait un faux echec a vie.
        listes = [data] if m["key"] == "offerts" else [x.get("offerts") or [] for x in data]
        for liste in listes:
            if "jouet" in liste and JOUET not in donnes:
                annonces.append((p["handle"], m["key"]))
dit(not annonces, "14. Rien n'est annonce offert sans etre donne", str(sorted(set(annonces))[:6]))

# 15 : le site promet « Paiement securise, en une fois ». Aucun moyen de paiement
# fractionne ne doit donc s'afficher. Klarna a ete retire le 14/09 par Raji ; ce
# controle empeche qu'il revienne, lui ou un equivalent, sans que personne le voie.
# Les icones servies par Shopify refletent les moyens reellement actives.
FRACTIONNE = ["klarna", "clearpay", "afterpay", "alma", "oney", "cofidis", "scalapay", "sezzle"]
accueil = lire("/")
presents = [m for m in FRACTIONNE if f"payment_icons/{m}-" in accueil]
promet = "en une fois" in accueil
dit(not (promet and presents),
    "15. Aucun paiement fractionne alors que le site promet en une fois",
    f"promesse={promet} fractionnes={presents}")


print(f"\n{sum(resultats)}/{len(resultats)} controles au vert")
sys.exit(0 if all(resultats) else 1)
