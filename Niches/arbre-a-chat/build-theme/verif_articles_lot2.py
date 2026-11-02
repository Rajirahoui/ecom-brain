#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le lot d'articles AVANT creation : la norme de la formation et le gabarit Chateliers.

Lit `articles/lot2.json` (manifeste) et les corps HTML qu'il nomme. Verifie les cibles
des liens internes sur la boutique, sauf avec --hors-ligne.
Regles : 2 000 mots minimum, un H3 ne vit jamais seul, encart A retenir de 4 puces,
sommaire vide (le JS le remplit), un tableau, une H2 de PAA avec au moins 5 questions
reprises verbatim dans le metachamp faq, maillage vers une collection ET un produit sans
lien repete, 2 a 6 strong hors des Hn, images sur le CDN avec alt, zero cadratin,
resume 140-160 c, title 50-60 c, description 140-155 c, 3 tags, publication entre
9 h et 18 h Paris (07:00-16:00 UTC), auteur Raji R.

Usage : python3 verif_articles_lot2.py [articles/lot2.json] [--hors-ligne]
        python3 verif_articles_lot2.py --negatif          # le gate doit refuser un piege
        python3 verif_articles_lot2.py --negatif-reseau   # les cas qui demandent la boutique
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent
MANIFESTE = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / "articles" / "lot2.json"
IMAGES = json.load(open(RACINE / "images_urls.json"))
MARQUEUR = "[[PRODUIT]]"
# Fourchette de mots par format. « long » est la norme La Meute (2 000 minimum, pas de
# plafond), « court » la variante arretee le 02/11 : recette section 8, bornes fermees.
FOURCHETTES = {"court": (700, 900), "long": (2000, 10 ** 6)}
# Sections du gabarit long supprimees du format court : exigees en long, refusees en court.
SECTIONS_DU_GABARIT_LONG = (("Pour qui est ce guide", 3), ("En résumé", 3))
H2_DU_SQUELETTE = 2  # la H2 de FAQ et la H2 commerciale, hors du compte des H2 de fond


def texte(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def sections_h2(body):
    """Pour chaque H2, le nombre de H3 qui le suivent avant le H2 suivant."""
    morceaux = re.split(r"<h2\b", body)
    return [len(re.findall(r"<h3\b", m)) for m in morceaux[1:]]


def controles_corps(a, body):
    faq = a["faq"]
    forme = a.get("format", "long")
    lo, hi = FOURCHETTES[forme]
    e = []
    mots = len(texte(body).split())
    if not lo <= mots <= hi:
        e.append(f"{mots} mots, attendu {lo} a {hi}" if forme == "court"
                 else f"{mots} mots, {lo} minimum")
    if "<h1" in body:
        e.append("un <h1> dans le corps")
    solitaires = [i for i, n in enumerate(sections_h2(body), 1) if n == 1]
    if solitaires:
        e.append(f"H3 solitaire sous les H2 n° {solitaires}")
    h2 = len(re.findall(r"<h2\b", body))
    if forme == "court":
        if not 3 <= h2 - H2_DU_SQUELETTE <= 5:
            e.append(f"{h2} H2, attendu 5 a 7 (soit 3 a 5 de fond, FAQ et commerciale exclues)")
    elif h2 < 6:
        e.append("moins de 6 H2")
    ret = re.findall(r'<div class="ch-retenir">(.*?)</div>', body, re.S)
    if len(ret) != 1 or len(re.findall(r"<li\b", ret[0])) != 4:
        e.append("encart A retenir absent ou sans 4 puces")
    toc = re.findall(r'<div class="ch-toc"[^>]*>(.*?)</div>', body, re.S)
    if len(toc) != 1 or re.sub(r"<span[^>]*>.*?</span>|\s", "", toc[0]):
        e.append("sommaire absent ou non vide")
    if body.count("<table") != 1:
        e.append(f"{body.count('<table')} tableau(x), attendu exactement 1")
    m = re.search(r"<h2[^>]*>Les questions que Google pose[^<]*</h2>(.*?)(?=<h2\b|$)", body, re.S)
    if not m:
        e.append("H2 des PAA absente")
    else:
        qs = [texte(q) for q in re.findall(r"<h3[^>]*>(.*?)</h3>", m.group(1), re.S)]
        if forme == "court":
            if not 4 <= len(qs) <= 5:
                e.append(f"{len(qs)} PAA dans le corps, attendu 4 a 5")
        elif len(qs) < 5:
            e.append(f"{len(qs)} PAA, 5 minimum")
        manquantes = [q["q"] for q in faq if q["q"] not in qs]
        if manquantes:
            e.append(f"faq non reprise en H3 : {manquantes}")
        if not all(q.endswith("?") for q in qs):
            e.append("une PAA sans point d'interrogation")
    hrefs = re.findall(r'href="([^"]+)"', body)
    if not any(h.startswith("/collections/") for h in hrefs):
        e.append("aucun lien collection")
    if forme != "court" and not any(h.startswith("/products/") for h in hrefs):
        # En format court, l'exigence se juge en ligne : elle ne tient que si la
        # collection visee porte un produit ACTIVE (voir controler_cibles).
        e.append("aucun lien produit")
    doublons = sorted({h for h in hrefs if hrefs.count(h) > 1})
    if doublons:
        e.append(f"liens repetes vers la meme cible : {doublons}")
    strongs = len(re.findall(r"<strong\b", body))
    if not 2 <= strongs <= 6:
        e.append(f"{strongs} strong, attendu 2 a 6")
    if re.search(r"<h[23][^>]*>[^<]*<strong", body):
        e.append("strong dans un Hn")
    for img in re.findall(r"<img\b[^>]*>", body):
        if 'cdn.shopify.com' not in img or not re.search(r'alt="[^"]+"', img):
            e.append(f"image hors CDN ou sans alt : {img[:80]}")
    if "—" in body:
        e.append("cadratin dans le corps")
    reste = body.replace(MARQUEUR, "")
    if re.search(r"\[[A-Z_ ]{3,}\]", reste):
        e.append("crochet de placeholder")
    if a.get("enrichi"):
        e += controles_enrichis(a, body, hrefs)
    return mots, e


def bloc_h2(body, titre):
    """Le HTML d'une section H2 dont le titre contient `titre`, jusqu'au H2 suivant."""
    m = re.search(r"<h2[^>]*>[^<]*%s[^<]*</h2>(.*?)(?=<h2\b|$)" % re.escape(titre), body, re.S | re.I)
    return m.group(1) if m else None


def controles_enrichis(a, body, hrefs):
    """Blocs ajoutes le 2026-09-11 : reponse rapide, carte produit, figures, personas, resume."""
    e = []
    rep = re.findall(r'<div class="ch-reponse">(.*?)</div>\s*(?=<|$)', body, re.S)
    if len(rep) != 1:
        e.append(f"{len(rep)} bloc ch-reponse, 1 attendu")
    elif len(re.findall(r"<li\b", rep[0])) != 3:
        e.append("bloc ch-reponse sans 3 puces")
    elif not re.search(r"<span class=\"ch-reponse-t\">", rep[0]):
        e.append("bloc ch-reponse sans son intitule")
    if body.count(MARQUEUR) != 1:
        e.append(f"{body.count(MARQUEUR)} marqueur {MARQUEUR}, 1 attendu")
    handle = a.get("produit_encart")
    if not handle:
        e.append("produit_encart absent du manifeste")
    elif f"/products/{handle}" in body:
        e.append(f"produit_encart {handle} aussi lie en texte : lien en double")
    for img in re.findall(r"<img\b[^>]*>", body):
        pos = body.index(img)
        avant, apres = body[max(0, pos - 400):pos], body[pos:pos + 400]
        if "<figure" not in avant or "<figcaption" not in apres:
            e.append(f"image sans figure/figcaption : {img[:60]}")
    court = a.get("format", "long") == "court"
    for titre, mini in SECTIONS_DU_GABARIT_LONG:
        b = bloc_h2(body, titre)
        if court:
            if b is not None:
                e.append(f"section « {titre} » : supprimee du format court")
        elif b is None:
            e.append(f"section « {titre} » absente")
        elif len(re.findall(r"<li\b", b)) < mini:
            e.append(f"section « {titre} » : moins de {mini} puces")
    return e


def controles_fiche(a):
    e = []
    if not 140 <= len(a["summary"]) <= 160:
        e.append(f"resume {len(a['summary'])} c, attendu 140-160")
    if not 50 <= len(a["title_tag"]) <= 60:
        e.append(f"title {len(a['title_tag'])} c, attendu 50-60")
    if not 140 <= len(a["description_tag"]) <= 155:
        e.append(f"description {len(a['description_tag'])} c, attendu 140-155")
    if len(a["tags"]) != 3 or any(t != t.lower() for t in a["tags"]):
        e.append("3 tags en minuscules attendus")
    if a["author"] != "Raji R.":
        e.append("auteur")
    if a["image"] + ".webp" not in IMAGES:
        e.append(f"image a la une inconnue : {a['image']}")
    if not a["image_alt"]:
        e.append("alt de l'image a la une vide")
    bornes = "4 a 5" if a.get("format", "long") == "court" else "5 minimum"
    assez = (4 <= len(a["faq"]) <= 5) if a.get("format", "long") == "court" else len(a["faq"]) >= 5
    if not assez or not all(q["q"].endswith("?") and q["a"] for q in a["faq"]):
        e.append(f"faq : {bornes} entrees, questions terminees par ?")
    if a["collection"] not in ("arbres-a-chat", "griffoirs", "arbres-muraux", "accessoires", "pieces-de-rechange"):
        e.append("collection inconnue")
    m = re.match(r"2026-(\d\d)-(\d\d)T(\d\d):(\d\d):00Z$", a["publish"])
    if not m or not (7 <= int(m.group(3)) < 16):
        e.append(f"publication hors 9 h-18 h Paris : {a['publish']}")
    for champ in ("summary", "title_tag", "description_tag"):
        if "—" in a[champ]:
            e.append(f"cadratin dans {champ}")
    return e


# Piege du format court : 9 H2 (7 de fond + les deux sections supprimees du format),
# environ 2 100 mots donc au-dessus du plafond de 900, zero tableau, un cadratin.
# La fiche porte `enrichi` : sans lui `controles_enrichis` ne tourne pas, et c'est elle
# qui juge les deux sections supprimees.
ARTICLE_PIEGE_COURT = (
    '<div class="ch-retenir"><li></li><li></li><li></li><li></li></div>'
    '<div class="ch-toc"><span class="ch-toc-t">SOMMAIRE</span></div>'
    + "".join(f"<h2>Section {i}</h2><p>{'mot ' * 300}</p>" for i in range(1, 8))
    + "<h2>En résumé</h2><ul><li>un</li><li>deux</li><li>trois</li></ul>"
    + "<h2>Pour qui est ce guide</h2><ul><li>un</li><li>deux</li><li>trois</li></ul>"
    + "<p>Un tiret cadratin — ici.</p>"
)
FICHE_PIEGE_COURT = {"format": "court", "faq": [], "enrichi": True}


PAA_PIEGE_COURT = (
    '<div class="ch-retenir"><li></li><li></li><li></li><li></li></div>'
    '<div class="ch-toc"><span class="ch-toc-t">SOMMAIRE</span></div>'
    '<h2>Les questions que Google pose</h2>'
    + "".join(f"<h3>Question {i} ?</h3><p>Reponse.</p>" for i in range(1, 7))
)


def negatif():
    # En format court la FAQ est bornee des deux cotes : 6 questions est un refus,
    # 4 n'en est pas un. Le controle du corps doit dire la meme chose que celui
    # de la fiche, sinon un article a 4 PAA passe la fiche et echoue sur le corps.
    _, e6 = controles_corps({"format": "court", "faq": []}, PAA_PIEGE_COURT)
    trop = [x for x in e6 if "PAA" in x]
    if not trop:
        print("ECHEC : 6 PAA en format court devrait etre refuse")
        return 1
    print("  6 PAA en court :", trop[0])

    mots, e = controles_corps(FICHE_PIEGE_COURT, ARTICLE_PIEGE_COURT)
    # Motifs choisis pour n'etre satisfaits QUE par le controle visé : « H2 » tout court
    # etait deja leve par « H2 des PAA absente », qui n'a rien a voir avec le compte.
    attendus = ["700 a 900", "attendu 5 a 7", "tableau(x), attendu exactement 1",
                "En résumé", "Pour qui est ce guide", "cadratin"]
    for x in e:
        print("  piege :", x)
    manquants = [x for x in attendus if not any(x in r for r in e)]
    if manquants:
        print("ECHEC du controle negatif, non detecte :", manquants)
        return 1
    print(f"Controle negatif : {len(e)} refus leves sur l'article piege ({mots} mots), "
          f"dont tous les attendus.")
    return 0


def liens_internes(body):
    return set(re.findall(r'href="(/(?:collections|products)/[^"#?]+)"', body))


def liens_guides(body):
    return set(re.findall(r'href="/blogs/conseils/([a-z0-9\-]+)"', body))


def etat_du_blog():
    from shopify import gql
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ articles(first:250){
      nodes{ handle isPublished publishedAt } } } } }"""
    noeuds = gql(requete, {"q": "handle:conseils"})["data"]["blogs"]["nodes"][0]
    return {a["handle"]: a for a in noeuds["articles"]["nodes"]}


def controler_cibles(liens_par_handle):
    """{handle d'article: [erreurs]} pour chaque cible de lien interne citee.

    Un lien vers une collection absente ou un produit DRAFT est un lien mort pour le
    lecteur. Forme reprise du gate Calinuage (outils/gate_articles.py) plutot que
    reinventee : une requete par cible, avec cache.
    """
    from shopify import gql
    requete = """query($h:String!){ collectionByHandle(handle:$h){ id }
                 productByHandle(handle:$h){ id status } }"""
    erreurs, cache = {}, {}
    for handle, liens in liens_par_handle.items():
        erreurs[handle] = []
        for lien in sorted(liens):
            genre, cible = lien.strip("/").split("/", 1)
            if lien not in cache:
                cache[lien] = gql(requete, {"h": cible})["data"]
            d = cache[lien]
            if genre == "collections" and not d["collectionByHandle"]:
                erreurs[handle].append(f"collection inexistante : {lien}")
            if genre == "products":
                prod = d["productByHandle"]
                if not prod:
                    erreurs[handle].append(f"produit inexistant : {lien}")
                elif prod["status"] != "ACTIVE":
                    erreurs[handle].append(f"produit {prod['status']} : {lien}")
    return erreurs


def collection_a_un_produit_actif(handle):
    """La collection porte-t-elle au moins un produit ACTIVE ?

    C'est la condition de la carte produit : sans produit a mettre en carte, le lien
    de collection seul suffit, et exiger une carte forcerait a inventer une cible.
    """
    from shopify import gql
    requete = """query($h:String!){ collectionByHandle(handle:$h){
                   products(first:50){ nodes{ status } } } }"""
    col = gql(requete, {"h": handle})["data"]["collectionByHandle"]
    if not col:
        return False
    return any(n["status"] == "ACTIVE" for n in col["products"]["nodes"])


def negatif_liens_guides():
    """Un article du lot doit lier un autre guide, et ce guide doit paraitre AVANT lui.

    Les deux sens comptent : sans lien le maillage n'existe pas, avec un lien vers un
    guide publie plus tard le lecteur recoit un 404.
    """
    from shopify import gql
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ articles(first:250){
      nodes{ handle isPublished publishedAt } } } } }"""
    noeuds = gql(requete, {"q": "handle:conseils"})["data"]["blogs"]["nodes"][0]
    etat = {a["handle"]: a for a in noeuds["articles"]["nodes"]}
    rates = []

    err = controler_liens_guides({"a": ("2026-11-10T08:00:00Z", set(), "court")}, etat)
    if not any("aucun lien" in x for x in err.get("a", [])):
        rates.append(f"un article court sans lien de guide n'est pas refuse : {err}")
    err = controler_liens_guides({"a": ("2026-11-10T08:00:00Z", set(), "long")}, etat)
    if err.get("a"):
        rates.append(f"un article long sans lien de guide est refuse a tort : {err}")

    tard = next((h for h, a in etat.items()
                 if not a["isPublished"] and a["publishedAt"] > "2026-11-10"), None)
    if tard:
        err = controler_liens_guides({"a": ("2026-11-06T08:00:00Z", {tard}, "long")}, etat)
        if not any("apr" in x for x in err.get("a", [])):
            rates.append(f"un lien vers un guide publie plus tard n'est pas refuse : {err}")

    tot = next((h for h, a in etat.items() if a["isPublished"]), None)
    err = controler_liens_guides({"a": ("2026-11-20T08:00:00Z", {tot}, "court")}, etat)
    if err.get("a"):
        rates.append(f"un lien vers un guide deja paru est refuse a tort : {err}")

    for r in rates:
        print("   -", r)
    print("ECHEC des cas de liens de guides" if rates else "Cas de liens de guides : conformes.")
    return 1 if rates else 0


def controler_liens_guides(par_handle, etat):
    """{handle: [erreurs]} — par_handle vaut {handle: (date, {cibles}, format)}.

    Deux exigences de portee differente :
    - le lien vers un autre guide est une regle du FORMAT COURT (recette section 8).
      Les lots longs lui sont anterieurs, on ne les refuse pas retroactivement.
    - le lien vers un guide publie plus tard est un 404 pour le lecteur, quel que
      soit le format et quel que soit l'age de l'article.
    """
    erreurs = {}
    for handle, (ma_date, cibles, forme) in par_handle.items():
        e = []
        if forme == "court" and not cibles:
            e.append("aucun lien vers un autre guide : le lot ne se tient pas")
        for c in sorted(cibles):
            a = etat.get(c)
            if not a:
                e.append(f"lien vers un guide inexistant : {c}")
            elif a["publishedAt"] and a["publishedAt"] > ma_date:
                e.append(f"lien vers {c}, publie le {a['publishedAt'][:10]}, "
                         f"apres ce guide : 404 pour le lecteur")
        erreurs[handle] = e
    return erreurs


def negatif_reseau():
    """Les cas qui demandent la boutique. Separes de `negatif()`, qui reste hors reseau :
    un controle negatif qui exige le reseau ne peut pas servir de pre-vol.
    """
    from shopify import gql
    draft = gql('{ products(first:1, query:"status:draft"){ nodes{ handle } } }')
    draft = draft["data"]["products"]["nodes"]
    actif = gql('{ products(first:1, query:"status:active"){ nodes{ handle } } }')
    actif = actif["data"]["products"]["nodes"][0]["handle"]
    rates = []

    err = controler_cibles({"a": {"/collections/nexiste-pas-du-tout"}})
    if not any("collection inexistante" in r for r in err.get("a", [])):
        rates.append(f"collection inexistante non refusee : {err}")

    if draft:
        err = controler_cibles({"a": {f"/products/{draft[0]['handle']}"}})
        if not any("DRAFT" in r for r in err.get("a", [])):
            rates.append(f"produit DRAFT non refuse : {err}")
    else:
        print("  (aucun produit DRAFT sur la boutique, cas non couvert aujourd'hui)")

    err = controler_cibles({"a": {f"/products/{actif}", "/collections/arbres-a-chat"}})
    if err.get("a"):
        rates.append(f"cibles valides refusees a tort : {err}")

    if not collection_a_un_produit_actif("arbres-a-chat"):
        rates.append("arbres-a-chat devrait porter au moins un produit ACTIVE")
    if collection_a_un_produit_actif("nexiste-pas-du-tout"):
        rates.append("une collection inexistante ne porte aucun produit ACTIVE")

    if rates:
        print("ECHEC des cas reseau :")
        for r in rates:
            print("   -", r)
        return 1
    print("Cas reseau : conformes.")
    return 0


def main():
    if "--negatif" in sys.argv:
        return negatif()
    if "--negatif-reseau" in sys.argv:
        return negatif_reseau() or negatif_liens_guides()
    lot = json.load(open(MANIFESTE, encoding="utf-8"))
    hors_ligne = "--hors-ligne" in sys.argv
    fautes, liens, mots_de, guides = {}, {}, {}, {}
    for a in lot:
        chemin = RACINE / "articles" / f"{a['handle']}.html"
        if not chemin.exists():
            fautes[a["handle"]] = [f"corps absent ({chemin.name})"]
            continue
        body = chemin.read_text(encoding="utf-8")
        mots_de[a["handle"]], e = controles_corps(a, body)
        fautes[a["handle"]] = e + controles_fiche(a)
        liens[a["handle"]] = liens_internes(body)
        guides[a["handle"]] = (a["publish"], liens_guides(body), a.get("format", "long"))

    if not hors_ligne and liens:
        for handle, erreurs in controler_cibles(liens).items():
            fautes[handle] += erreurs
        for handle, erreurs in controler_liens_guides(guides, etat_du_blog()).items():
            fautes[handle] += erreurs
        # La carte produit n'est exigee en format court que si la collection visee
        # porte un produit ACTIVE : sinon le lien de collection seul suffit.
        for a in lot:
            if a.get("format", "long") != "court" or a["handle"] not in liens:
                continue
            if any(l.startswith("/products/") for l in liens[a["handle"]]):
                continue
            if collection_a_un_produit_actif(a["collection"]):
                fautes[a["handle"]].append(
                    f"aucun lien produit, alors que {a['collection']} porte un produit ACTIVE")

    echecs = 0
    for a in lot:
        handle = a["handle"]
        e = fautes.get(handle, [])
        if e:
            echecs += 1
            print(f"FAIL  {handle} ({mots_de.get(handle, 0)} mots)")
            for x in e:
                print("      -", x)
        else:
            print(f"PASS  {handle} ({mots_de[handle]} mots, publie {a['publish']})")
    print(f"\n{len(lot) - echecs}/{len(lot)} articles conformes")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
