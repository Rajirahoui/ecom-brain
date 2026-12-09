"""Gate des articles de blog Calinuage : rien ne part vers Shopify sans 0 refus ici.

Contrôle le corps HTML (articles/<handle>.html) et la fiche (articles/manifeste.json) contre la
norme La Meute resserrée par Raji le 01/11 (1 200 à 1 700 mots, H3 jamais seul, PAA verbatim, encarts), le BRIEF § 0 (voix, mots bannis,
zéro tiret cadratin) et le pivot du 20/10 (aucune mention de certificat, de norme ni d'âge minimum).

Usage : python3 outils/gate_articles.py              # corps, fiche, et liens vérifiés sur la boutique
        python3 outils/gate_articles.py --hors-ligne # sans appel Shopify
        python3 outils/gate_articles.py --negatif    # le gate doit refuser un article piégé
Code de sortie 0 si tout passe.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
NICHE = ICI.parent
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

ENV = "~/.shopify-calinuage.env"
DOMAINE = "016bth-kb.myshopify.com"

MOTS_BANNIS = ["révolutionnaire", "incroyable", "n°1", "fait main", "made in france", "bio",
               "hypoallergénique", "le meilleur doudou", "incontournable", "indispensable"]
PIVOT_INTERDIT = ["certificat", "en 71", "norme ce", "marquage ce", "dès la naissance",
                  "ne convient pas aux moins de"]
LIENS_EXTERNES_AUTORISES = ["https://www.ameli.fr/"]
H2_PAA = "Les questions que Google pose"
# Fourchette de mots par format. « long » est la norme resserrée du 01/11, « court »
# la variante arrêtée le 02/11 (recette § 8). Les deux bornes sont fermées.
FOURCHETTES = {"court": (700, 900), "long": (1200, 1700)}
# Sections du gabarit long supprimées du format court : leur présence est un refus.
SECTIONS_HORS_FORMAT_COURT = ["En résumé", "Pour qui est ce guide"]
H2_DU_SQUELETTE = 2  # la H2 de FAQ et la H2 commerciale, hors du compte des H2 de fond

# Articles natifs du lot 2 (09/12) : un blog par langue, mêmes règles que le français,
# plus strictes sur les chiffres (aucun montant, aucune part, aucune durée chiffrée :
# l'article sert trois devises et aucune source n'est vérifiable dans la langue).
LANGUES = {
    "fr": {"dossier": "articles", "h2_paa": H2_PAA, "mots_bannis": MOTS_BANNIS,
           "pivot": PIVOT_INTERDIT, "liens_externes": LIENS_EXTERNES_AUTORISES, "prefixe": ""},
    "de": {"dossier": "articles/de", "h2_paa": "Die Fragen, die Google stellt",
           "mots_bannis": ["revolutionär", "unglaublich", "nr. 1", "handgemacht", "bio",
                           "hypoallergen", "das beste kuscheltier", "unverzichtbar"],
           "pivot": ["ab geburt", "zertifikat", "zertifiziert", "en 71", "ce-kennzeichnung",
                     "ce-zeichen", "nicht geeignet für kinder unter"],
           "liens_externes": [], "prefixe": "/de-de"},
    "nl": {"dossier": "articles/nl", "h2_paa": "De vragen die Google stelt",
           "mots_bannis": ["revolutionair", "ongelooflijk", "nr. 1", "handgemaakt", "biologisch",
                           "hypoallergeen", "de beste knuffel", "onmisbaar"],
           "pivot": ["vanaf de geboorte", "vanaf geboorte", "certificaat", "gecertificeerd",
                     "en 71", "ce-markering", "niet geschikt voor kinderen jonger"],
           "liens_externes": [], "prefixe": "/nl-nl"},
    "en": {"dossier": "articles/en", "h2_paa": "The questions Google asks",
           "mots_bannis": ["revolutionary", "incredible", "no. 1", "number one", "handmade",
                           "organic", "hypoallergenic", "the best comforter", "must-have"],
           "pivot": ["from birth", "certificate", "certified", "en 71", "ce mark", "accc",
                     "not suitable for children under"],
           "liens_externes": [], "prefixe": "/en-au"},
}
# Hors français : tout montant, toute part, tout nombre suivi d'une durée.
CHIFFRES_HORS_FR = re.compile(
    r"[€$]\s*\d[\d.,]*|\d[\d.,]*\s*(?:€|\$|euros?\b|aud\b)"
    r"|\d[\d.,]*\s*%"
    r"|\d+\s*(?:monat(?:e|en)?|wochen?|stunden?|jahr(?:e|en)?|maand(?:en)?|weken|week|uur"
    r"|jaar|months?|weeks?|hours?|years?)\b", re.I)


def chemins(langue):
    """(manifeste, dossier des corps) d'une langue."""
    dossier = ICI / LANGUES[langue]["dossier"]
    return dossier / "manifeste.json", dossier


def nombre(n):
    """1200 -> « 1 200 » : le motif du refus reste lisible et testable."""
    return f"{n:,}".replace(",", " ")
ENCARTS = ['<div class="cl-rep">', '<div class="cl-ret">', '<div class="cl-toc">']


def texte(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def mots(html):
    return len(texte(html).split())


def sections_h2(html):
    """[(titre H2, corps jusqu'au H2 suivant)] dans l'ordre du document."""
    bouts = re.split(r"<h2>(.*?)</h2>", html)
    return list(zip(bouts[1::2], bouts[2::2]))


def questions_paa(html, langue="fr"):
    for titre, corps in sections_h2(html):
        if LANGUES[langue]["h2_paa"] in titre:
            return [texte(q) for q in re.findall(r"<h3>(.*?)</h3>", corps)]
    return []


def paa_connues():
    vues = set()
    for fichier in sorted((NICHE / "_donnees" / "paa").glob("*.json")):
        for bloc in json.loads(fichier.read_text()).values():
            vues.update(bloc.get("paa", []))
    return vues


def controler_corps(html, refus, forme="long", langue="fr"):
    regles = LANGUES[langue]
    lo, hi = FOURCHETTES[forme]
    n = mots(html)
    if not lo <= n <= hi:
        refus.append(f"corps de {n} mots, attendu {nombre(lo)} à {nombre(hi)}")
    if forme == "court":
        fond = html.count("<h2>") - H2_DU_SQUELETTE
        if not 3 <= fond <= 5:
            refus.append(f"{html.count('<h2>')} <h2> dans le corps, attendu 5 à 7 "
                         f"(soit 3 à 5 H2 de fond, FAQ et H2 commerciale exclues)")
        for titre, _ in sections_h2(html):
            for interdite in SECTIONS_HORS_FORMAT_COURT:
                if interdite.lower() in texte(titre).lower():
                    refus.append(f"section « {interdite} » : supprimée du format court")
    if html.count("<table") != 1:
        refus.append(f"{html.count('<table')} tableau(x), attendu exactement 1")
    if "<h1" in html:
        refus.append("un <h1> dans le corps")
    if "—" in html:
        refus.append("tiret cadratin")
    for encart in ENCARTS:
        if encart not in html:
            refus.append(f"encart manquant : {encart}")

    for titre, corps in sections_h2(html):
        n = corps.count("<h3>")
        if n == 1:
            refus.append(f"H3 seul sous « {texte(titre)} »")

    gras = re.findall(r"<strong>(.*?)</strong>", html, flags=re.S)
    if not 2 <= len(gras) <= 6:
        refus.append(f"{len(gras)} <strong>, attendu entre 2 et 6")
    for hn in re.findall(r"<h[23]>(.*?)</h[23]>", html, flags=re.S):
        if "<strong>" in hn:
            refus.append("un <strong> dans un titre")

    if html.count("[[PRODUIT]]") != 1:
        refus.append(f"{html.count('[[PRODUIT]]')} marqueur(s) [[PRODUIT]], attendu 1")
    for fig in re.findall(r"<figure>(.*?)</figure>", html, flags=re.S):
        if 'alt="' not in fig or "<figcaption>" not in fig:
            refus.append("figure sans texte alternatif ou sans légende")
        if "width=" not in fig or "height=" not in fig:
            refus.append("figure sans dimensions : elle fera sauter la page au chargement")

    for puce in re.findall(r"<li>(.*?)</li>", html, flags=re.S):
        if len(texte(puce)) > 150:
            refus.append(f"puce de plus d'une ligne : « {texte(puce)[:60]}… »")

    bas = texte(html).lower()
    for mot in regles["mots_bannis"]:
        if mot in bas:
            refus.append(f"mot banni : {mot}")
    for mot in regles["pivot"]:
        if mot in bas:
            refus.append(f"mention interdite depuis le pivot du 20/10 : {mot}")

    for lien in re.findall(r'href="(https?://[^"]+)"', html):
        if not any(lien.startswith(ok) for ok in regles["liens_externes"]):
            refus.append(f"lien externe hors liste : {lien}")

    if not any(regles["h2_paa"] in titre for titre, _ in sections_h2(html)):
        refus.append(f"H2 de FAQ absente : « {regles['h2_paa']} »")
    if langue != "fr":
        # Les questions de Google, reprises verbatim, n'affirment rien : seules les réponses comptent.
        corps = texte(sans_questions_paa(html, langue))
        for m in CHIFFRES_HORS_FR.finditer(corps):
            refus.append(f"chiffre interdit hors français : « {m.group(0)} »")
        # Filet : tout autre nombre écrit en chiffres (EUR 29, 7 days, 9 von 10) et toute part en mots.
        for m in re.finditer(r"\d[\d.,]*|\b(?:prozent|procent|percent|per cent)\b",
                             CHIFFRES_HORS_FR.sub(" ", corps), re.I):
            refus.append(f"chiffre interdit hors français : « {m.group(0)} »")


def controler_carte(fiche, html, refus):
    """Le produit mis en carte n'est plus lié en texte ailleurs : un seul lien par cible."""
    prod = fiche.get("produit_encart")
    if not prod:
        refus.append("produit_encart absent du manifeste")
    elif f'href="/products/{prod}"' in html:
        refus.append(f"produit en carte lié aussi en texte : {prod}")
    if not fiche.get("collection"):
        refus.append("collection absente du manifeste")


# Périmètre du refus : les durées et les parts de population, et rien d'autre. Une cote
# (76 x 76 cm), un prix (44,90 euros), un libellé d'axe de tableau, un décompte du texte
# et une composition de matière (100 % coton) n'y entrent pas, par construction du motif
# plutôt que par exception. Recette § 8.
# Une part s'écrit « N % de/des/du/d'… » ; une composition s'écrit « N % <matière> ».
#
# L'unité `h` seule est volontairement ABSENTE du motif : « 19 h 30 » et « 20 h » sont
# des heures au cadran, pas des durées, et dans une niche sommeil ce sont les phrases
# les plus courantes qui soient. La maison écrit les durées en toutes lettres.
# shortcut: « il dort 14 h par nuit » ne serait pas vu ; écrire « 14 heures ».
#
# shortcut: « 100 % de coton » serait pris pour une part ; la maison écrit « 100 % coton ».
COMMERCIAL = r"(?:remises?|réductions?|reductions?|économies?|economies?|promotions?)"
MOTIFS_STAT = re.compile(
    r"\d+\s*(?:heures?|minutes?|min)\b"
    r"|\d+\s*%\s+d(?:es?|u|['’])(?!\s*" + COMMERCIAL + r")", re.I)


def decouper_phrases(t):
    """Découpe sur la ponctuation forte suivie d'une majuscule : « l'Inserm. » ne coupe pas."""
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Þ«])", t) if p.strip()]


def nomme_un_organisme(phrase, sources):
    """Un organisme déclaré est-il nommé dans cette phrase ?

    Aux frontières de mot : sans elles, « prénoms » nommerait l'OMS.
    """
    return any(re.search(rf"\b{re.escape(s)}\b", phrase, re.I) for s in sources)


def sans_questions_paa(html, langue="fr"):
    """Retire les <h3> de la section FAQ : ce sont les mots de Google, pas les nôtres.

    Une question posée par Google et reprise verbatim n'affirme rien ; la réponse qui
    la suit, elle, reste contrôlée.
    """
    def nettoyer(m):
        return m.group(0).split("</h2>")[0] + "</h2>" + re.sub(
            r"<h3>.*?</h3>", " ", m.group(0).split("</h2>", 1)[1], flags=re.S)
    motif = rf"<h2>[^<]*{re.escape(LANGUES[langue]['h2_paa'])}[^<]*</h2>.*?(?=<h2>|$)"
    return re.sub(motif, nettoyer, html, flags=re.S)


def phrases_avec_chiffre(html):
    """[(motif trouvé, phrase porteuse)] pour le texte courant.

    Les `<figure>` entières sortent d'abord : une légende n'est pas une phrase, et la
    valeur d'un attribut disparaît déjà avec sa balise dans `texte()`.
    """
    corps = re.sub(r"<figure\b.*?</figure>", " ", html, flags=re.S | re.I)
    trouves = []
    for phrase in decouper_phrases(texte(corps)):
        for m in MOTIFS_STAT.finditer(phrase):
            trouves.append((m.group(0), phrase))
    return trouves


def controler_statistiques(html, fiche, refus):
    """Une durée ou une part exige l'organisme qui la publie, nommé dans sa phrase.

    Un chiffre sans source nommée est un chiffre inventé au sens du gate HALAL.
    Les organismes autorisés sont déclarés par la fiche, dans `sources` : le gate ne
    devine pas une liste d'autorités, il vérifie celle que l'article revendique.
    """
    sources = fiche.get("sources", [])
    corps = sans_questions_paa(html)
    corps = re.sub(r"<figure\b.*?</figure>", " ", corps, flags=re.S | re.I)

    # Un tableau est couvert par la phrase d'attribution qui le précède : aucune de ses
    # cellules n'est une phrase, et sans cette règle un tableau mois par mois est inécrivable.
    for m in re.finditer(r"<table\b.*?</table>", corps, flags=re.S | re.I):
        if not MOTIFS_STAT.search(texte(m.group(0))):
            continue
        avant = decouper_phrases(texte(corps[:m.start()]))
        if not nomme_un_organisme(avant[-1] if avant else "", sources):
            refus.append("tableau avec des durées sans phrase d'attribution juste avant : "
                         "y nommer l'organisme qui les publie")
    corps = re.sub(r"<table\b.*?</table>", " ", corps, flags=re.S | re.I)

    for motif, phrase in phrases_avec_chiffre(corps):
        if not nomme_un_organisme(phrase, sources):
            refus.append(f"« {motif} » sans organisme nommé dans sa phrase : "
                         f"« {phrase[:70]}… »")


def date_depassee(publier_le, publie_en_ligne):
    """La date de programmation est-elle passée alors que l'article n'est pas en ligne ?

    Une date passée sur un article déjà paru est de l'histoire, pas un refus : c'est
    `publishedAt` qui fait foi. Shopify ne refuse une programmation au passé que pour
    un article qu'on lui envoie encore.
    """
    if publie_en_ligne:
        return False
    t = datetime.datetime.fromisoformat(publier_le.replace("Z", "+00:00"))
    return t <= datetime.datetime.now(datetime.timezone.utc)


def controler_fiche(fiche, refus):
    for champ, lo, hi in [("title_tag", 50, 60), ("description_tag", 140, 155), ("resume", 140, 160)]:
        n = len(fiche[champ])
        if not lo <= n <= hi:
            refus.append(f"{champ} de {n} caractères, attendu {lo} à {hi}")
    if len(fiche["tags"]) != 3:
        refus.append(f"{len(fiche['tags'])} tags, attendu 3")
    if not (ICI / "articles" / fiche["image"]).exists() and not (fiche.get("image_url")):
        refus.append(f"image à la une absente : {fiche['image']}")
    if not fiche.get("alt"):
        refus.append("texte alternatif absent")
    quand = fiche.get("publier_le")
    if quand:
        try:
            datetime.datetime.fromisoformat(quand.replace("Z", "+00:00"))
        except ValueError:
            refus.append(f"publier_le illisible : {quand}")
        # Le dépassement de la date se juge dans la passe en ligne (date_depassee) :
        # hors ligne on ne sait pas si l'article est déjà paru.


def controler_faq(html, refus, connues, forme="long", langue="fr"):
    questions = questions_paa(html, langue)
    if forme == "court":
        if not 4 <= len(questions) <= 5:
            refus.append(f"{len(questions)} questions PAA, attendu 4 à 5")
    elif len(questions) < 4:
        refus.append(f"{len(questions)} questions PAA, minimum 4")
    for q in questions:
        if q not in connues:
            refus.append(f"question absente des PAA récoltées : « {q} »")


def liens_internes(html):
    return set(re.findall(r'href="(/(?:collections|products)/[^"#?]+)"', html))


def liens_guides(html):
    return set(re.findall(r'href="/blogs/conseils/([a-z0-9\-]+)"', html))


def controler_prix(manifeste, refus_par_handle):
    """Tout prix cité dans un corps doit être le prix d'un produit ACTIVE : un prix inventé
    se périme sans prévenir et contredit le panier."""
    env = charger_env(ENV)
    requete = """{ products(first:150, query:"status:active"){ nodes{
      priceRangeV2{ minVariantPrice{ amount } maxVariantPrice{ amount } } } } }"""
    reels = set()
    for p in graphql(env, requete)["data"]["products"]["nodes"]:
        reels.add(round(float(p["priceRangeV2"]["minVariantPrice"]["amount"]), 2))
        reels.add(round(float(p["priceRangeV2"]["maxVariantPrice"]["amount"]), 2))
    for fiche in manifeste["articles"]:
        chemin = ICI / "articles" / f"{fiche['handle']}.html"
        if not chemin.exists():
            continue   # main l'a deja compte en refus « corps absent »
        html = chemin.read_text()
        for cite in sorted(set(re.findall(r"(\d{1,3},\d{2}) euros", texte(html)))):
            if round(float(cite.replace(",", ".")), 2) not in reels:
                refus_par_handle[fiche["handle"]].append(
                    f"prix cité absent du catalogue : {cite} euros")


def controler_liens_guides(manifeste, refus_par_handle):
    """Un guide ne lie qu'un guide déjà lisible le jour de sa propre parution : sinon 404."""
    env = charger_env(ENV)
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ articles(first:250){
      nodes{ handle isPublished publishedAt } } } } }"""
    noeuds = graphql(env, requete, {"q": "handle:conseils"})["data"]["blogs"]["nodes"][0]
    etat = {a["handle"]: a["publishedAt"] for a in noeuds["articles"]["nodes"]}
    en_ligne = {a["handle"]: (a["publishedAt"] if a["isPublished"] else None)
                for a in noeuds["articles"]["nodes"]}
    quand = {a["handle"]: a.get("publier_le") for a in manifeste["articles"]}
    for fiche in manifeste["articles"]:
        source = fiche["handle"]
        chemin = ICI / "articles" / f"{source}.html"
        if not chemin.exists():
            continue   # main l'a deja compte en refus « corps absent »
        if fiche.get("publier_le") and date_depassee(fiche["publier_le"], en_ligne.get(source)):
            refus_par_handle[source].append(
                f"publier_le déjà passé : {fiche['publier_le']} et l'article n'est pas en ligne "
                f"(Shopify refuse une programmation au passé)")
        html = chemin.read_text()
        ma_date = quand.get(source) or etat.get(source) or ""
        for cible in liens_guides(html):
            prevue = quand.get(cible) or etat.get(cible)
            if not prevue:
                refus_par_handle[source].append(f"lien vers un guide inexistant : {cible}")
            elif prevue > ma_date:
                refus_par_handle[source].append(
                    f"lien vers {cible}, publié le {prevue[:10]}, après ce guide : 404 pour le lecteur")


def liens_relatifs(html):
    return set(re.findall(r'href="(/(?!/)[^"]*)"', html))


def statut_servi(url):
    """Code HTTP de la page servie, sans suivre de redirection ni envoyer d'Accept-Language
    (avec, Shopify redirige vers la langue du visiteur et masque le vrai statut)."""
    return subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url],
                          capture_output=True, text=True).stdout


def controler_liens_servis(langue, liens, refus_par_handle):
    """Un lien interne d'un article natif doit répondre 200 dans sa langue : un 301 trahit
    un handle non traduit, que Google suivrait vers une autre URL."""
    prefixe = LANGUES[langue]["prefixe"]
    for handle, cibles in liens.items():
        for lien in sorted(cibles):
            code = statut_servi(f"https://calinuage.com{prefixe}{lien}")
            if code != "200":
                refus_par_handle[handle].append(f"lien {prefixe}{lien} servi en {code}, attendu 200")


def controler_liens(tous, refus_par_handle):
    env = charger_env(ENV)
    verifier_boutique(env, DOMAINE)
    requete = """query($h:String!){ collectionByHandle(handle:$h){ id }
                 productByHandle(handle:$h){ id status } }"""
    cache = {}
    for handle, liens in tous.items():
        for lien in sorted(liens):
            genre, cible = lien.strip("/").split("/", 1)
            if lien not in cache:
                d = graphql(env, requete, {"h": cible})["data"]
                cache[lien] = d
            d = cache[lien]
            if genre == "collections" and not d["collectionByHandle"]:
                refus_par_handle[handle].append(f"collection inexistante : {lien}")
            if genre == "products":
                p = d["productByHandle"]
                if not p:
                    refus_par_handle[handle].append(f"produit inexistant : {lien}")
                elif p["status"] != "ACTIVE":
                    refus_par_handle[handle].append(f"produit {p['status']} : {lien}")


ARTICLE_PIEGE = """<p>Court.</p><div class="cl-rep"></div><div class="cl-ret"></div>
<h2>Section</h2><h3>Seul</h3><p>Un doudou indispensable, dès la naissance — et sans certificat.</p>
<h2>Les questions que Google pose</h2><h3>Question inventée ?</h3><p>Non.</p>"""

# Piège du format court : 9 <h2> (7 de fond + les deux sections supprimées du format),
# environ 1 200 mots donc au-dessus du plafond de 900, et zéro tableau.
ARTICLE_PIEGE_COURT = (
    '<p>Trop long.</p><div class="cl-rep"></div><div class="cl-ret"></div><div class="cl-toc"></div>'
    + "".join(f"<h2>Section {i}</h2><p>{'mot ' * 172}</p>" for i in range(1, 8))
    + "<h2>En résumé</h2><p>Doublon de À retenir.</p>"
    + "<h2>Pour qui est ce guide</h2><p>Section supprimée du format.</p>"
)

# Corps de 1 400 mots : dans la fourchette longue, hors de la fourchette courte.
CORPS_1400_MOTS = f'<p>{"mot " * 1400}</p>'


def _cas_format_absent():
    """Review Focus 4 : une fiche sans clé `format` est contrôlée comme `long`.

    Test de préservation : il est vert avant comme après la modification, par
    construction. Son travail est de rougir si le défaut de `forme` est posé
    sur « court », ce qui bloquerait les six articles du 01/11.
    """
    refus = []
    controler_corps(CORPS_1400_MOTS, refus)
    rate = [r for r in refus if "700 à 900" in r]
    if rate:
        print("ÉCHEC : une fiche sans format a été contrôlée comme courte :", rate)
        return 1
    return 0


def _cas_date_depassee():
    """Une date passée n'est un refus que si l'article n'est pas encore en ligne.

    Hors ligne on ne peut pas le savoir : c'est pourquoi le contrôle vit dans la
    passe en ligne, et `date_depassee` est la décision pure qu'elle applique.
    """
    cas = [
        ("2026-11-02T08:00:00Z", "2026-11-02T08:00:03Z", False, "date passée, article en ligne"),
        ("2026-11-02T08:00:00Z", None, True, "date passée, article absent en ligne"),
        ("2099-01-01T08:00:00Z", None, False, "date future, article absent"),
        ("2099-01-01T08:00:00Z", "2099-01-01T08:00:00Z", False, "date future, déjà programmé"),
    ]
    rates = []
    for quand, en_ligne, attendu, libelle in cas:
        obtenu = date_depassee(quand, en_ligne)
        if obtenu is not attendu:
            rates.append(f"{libelle} : attendu {attendu}, obtenu {obtenu}")
    if rates:
        print("ÉCHEC des cas de date dépassée :", rates)
        return 1
    print(f"Cas de date dépassée : {len(cas)} cas conformes.")
    return 0


def _cas_statistiques():
    """Les deux sens du contrôle. Quatre cas sur six doivent RESTER verts :
    un contrôle qui refuse tout ne contrôle rien de plus qu'un contrôle qui refuse rien.
    """
    cas = [
        # (html, fiche, doit_refuser, libellé)
        ("<p>Un bébé de 4 mois dort 14 heures par jour.</p>", {}, True,
         "durée sans organisme"),
        ("<p>Selon l'OMS, il dort 14 heures par jour.</p>", {"sources": ["OMS"]}, False,
         "durée avec organisme dans la phrase"),
        ("<p>Les durées ci-dessous sont celles publiées par l'Inserm.</p>"
         "<table><tr><td>14 heures</td></tr></table>", {"sources": ["Inserm"]}, False,
         "phrase d'attribution avant le tableau"),
        ("<p>La couverture mesure 76 x 76 cm, coûte 44,90 euros, en trois gestes.</p>", {}, False,
         "cote, prix et décompte hors périmètre"),
        ("<p>Le doudou se lave à la main.</p>", {}, False,
         "article sans aucune durée"),
        ('<figure><img alt="Bébé qui dort 14 heures">'
         "<figcaption>14 heures de sommeil</figcaption></figure>", {}, False,
         "durée dans un alt ou une légende"),
        ("<p>Les prénoms sont libres : il dort 14 heures.</p>", {"sources": ["OMS"]}, True,
         "« prénoms » ne nomme pas l'OMS"),
        ("<p>Nos plaids tricotés sont en 100 % coton, au format 90 x 70 cm.</p>", {}, False,
         "une composition de matière est un fait du catalogue, hors périmètre"),
        ("<p>Près de 30 % des bébés sont concernés.</p>", {}, True,
         "une part de population sans organisme"),
        ("<p>Selon l'Inserm, 30 % des bébés sont concernés.</p>", {"sources": ["Inserm"]}, False,
         "une part de population avec son organisme"),
        (f'<h2>{H2_PAA}</h2><h3>Mon bébé se réveille 30 minutes après le coucher ?</h3>'
         "<p>C'est la fin d'un cycle.</p>", {}, False,
         "une durée dans une question PAA citée mot à mot"),
        (f'<h2>{H2_PAA}</h2><h3>Une question ?</h3><p>Il dort 14 heures.</p>', {}, True,
         "une durée dans la réponse, elle, reste refusée"),
        ("<p>Couchez-le avant 19 h 30.</p>", {}, False,
         "une heure au cadran n'est pas une durée"),
        ("<p>Le rituel commence à 20 h, pas avant.</p>", {}, False,
         "une heure au cadran, forme courte"),
        ("<p>Profitez de 20 % de remise sur le coffret.</p>", {}, False,
         "une remise est un fait commercial, pas une part de population"),
        ("<p>30 % d'entre eux sont concernés.</p>", {}, True,
         "une part de population à l'article élidé"),
        ("<p>Il dort 14 heures par nuit.</p>", {}, True,
         "une durée en toutes lettres reste refusée"),
        ("<p>Une sieste de 45 minutes suffit rarement.</p>", {}, True,
         "une durée en minutes reste refusée"),
    ]
    rates = []
    for html, fiche, doit_refuser, libelle in cas:
        refus = []
        controler_statistiques(html, fiche, refus)
        if bool(refus) is not doit_refuser:
            rates.append(f"{libelle} : attendu refus={doit_refuser}, obtenu {refus}")
    if rates:
        print("ÉCHEC des cas de statistique :")
        for r in rates:
            print("   -", r)
        return 1
    print(f"Cas de statistique : {len(cas)} cas conformes.")
    return 0


def negatif():
    sorties = 0

    refus_long = []
    controler_corps(ARTICLE_PIEGE, refus_long, "long")
    controler_faq(ARTICLE_PIEGE, refus_long, paa_connues(), "long")
    attendus_long = ["1 200", "tiret cadratin", "cl-toc", "H3 seul", "<strong>",
                     "indispensable", "dès la naissance", "certificat",
                     "questions PAA", "absente des PAA", "[[PRODUIT]]"]

    refus_court = []
    controler_corps(ARTICLE_PIEGE_COURT, refus_court, "court")
    attendus_court = ["700 à 900", "<h2>", "En résumé", "Pour qui est ce guide", "tableau"]

    for nom, refus, attendus in [("long", refus_long, attendus_long),
                                 ("court", refus_court, attendus_court)]:
        for r in refus:
            print(f"  piégé {nom} :", r)
        manquants = [a for a in attendus if not any(a in r for r in refus)]
        if manquants:
            print(f"ÉCHEC du contrôle négatif {nom}, non détecté :", manquants)
            sorties = 1
        else:
            print(f"Contrôle négatif {nom} : {len(refus)} refus levés, dont tous les attendus.")

    sorties |= _cas_format_absent()
    sorties |= _cas_date_depassee()
    sorties |= _cas_statistiques()
    return sorties


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hors-ligne", action="store_true")
    ap.add_argument("--negatif", action="store_true")
    ap.add_argument("--langue", choices=sorted(LANGUES), default="fr")
    args = ap.parse_args()
    if args.negatif:
        return negatif()

    langue = args.langue
    fichier_manifeste, dossier = chemins(langue)
    manifeste = json.loads(fichier_manifeste.read_text())
    connues = paa_connues()
    refus_par_handle, liens = {}, {}
    for fiche in manifeste["articles"]:
        handle = fiche["handle"]
        chemin = dossier / f"{handle}.html"
        if not chemin.exists():
            # Un corps absent est un refus, pas une exception : sinon le gate s'arrete
            # au premier manquant et ne dit rien des autres articles.
            refus_par_handle[handle] = [f"corps absent : {chemin.name}"]
            liens[handle] = set()
            continue
        html = chemin.read_text()
        forme = fiche.get("format", "long")
        refus = []
        controler_corps(html, refus, forme, langue)
        if langue == "fr":
            controler_statistiques(html, fiche, refus)
        controler_fiche(fiche, refus)
        controler_faq(html, refus, connues, forme, langue)
        controler_carte(fiche, html, refus)
        refus_par_handle[handle] = refus
        liens[handle] = liens_internes(html) if langue == "fr" else liens_relatifs(html)

    if manifeste["auteur"] != "Raji R.":
        refus_par_handle.setdefault("manifeste", []).append("auteur attendu « Raji R. »")
    if args.hors_ligne:
        pass
    elif langue == "fr":
        controler_liens(liens, refus_par_handle)
        controler_liens_guides(manifeste, refus_par_handle)
        controler_prix(manifeste, refus_par_handle)
    else:
        controler_liens_servis(langue, liens, refus_par_handle)

    total = 0
    for handle, refus in refus_par_handle.items():
        html = dossier / f"{handle}.html"
        n = mots(html.read_text()) if html.exists() else 0
        print(f"{handle:28} {n:5} mots  {'OK' if not refus else str(len(refus)) + ' REFUS'}")
        for r in refus:
            print("   -", r)
        total += len(refus)
    print(f"\n{total} refus au total.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
