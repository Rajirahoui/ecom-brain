"""Harnais GMC de Calinuage : pages légales, politiques, livraison et footer, lus sur le live.

Écrit avant les corrections (plan du 22/10) : il doit échouer tant que les politiques,
le footer et la livraison ne sont pas posés. Seul juge de fin de chantier.
Usage : python3 outils/verif_legal.py     Code de sortie 0 si tout passe.
"""
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI / "donnees"))
from delai_retour import JOURS, ecarts  # noqa: E402

BASE = "https://calinuage.com"
EMAIL = "contact@calinuage.com"
DELAIS = ["1 à 3 jours ouvrés", "3 à 17 jours ouvrés", "4 à 20 jours ouvrés"]
# À 14 jours seul le délai légal s'affiche ; à 30, l'extension commerciale doit être écrite.
RETOUR_ATTENDU = "trente (30) jours" if JOURS == 30 else "quatorze (14) jours"

PAGES = ["/pages/livraison", "/pages/retours", "/pages/cgv", "/pages/cgu", "/pages/mentions-legales",
         "/pages/confidentialite", "/pages/contact", "/pages/suivi-de-commande", "/pages/plan-du-site"]
POLITIQUES = ["/policies/legal-notice", "/policies/terms-of-service", "/policies/privacy-policy",
              "/policies/refund-policy", "/policies/shipping-policy", "/policies/contact-information"]
AVEC_DELAI = ["/pages/livraison", "/policies/shipping-policy"]
AVEC_DELAI_RETOUR = ["/pages/retours", "/policies/refund-policy"]
AVEC_EMAIL = ["/pages/mentions-legales", "/pages/cgv", "/pages/contact", "/pages/retours", "/pages/confidentialite"]

# Bloc identité du pied de page, au caractère près (00_CERVEAU_MERE/01_Constantes_Operateur § 1), comme Chateliers.
IDENTITE_PIED = ["Raji Rahoui, entrepreneur individuel (EI)", "SIREN : 109 561 860", "178 Chemin des Postes, 59120 Loos, France",
                 'href="tel:+33781233628"', "+33 7 81 23 36 28", f'href="mailto:{EMAIL}"',
                 "du lundi au vendredi, de 9 h à 18 h (heure de Paris)"]

INTERDITS = ["Chateliers", "chateliers", "Nos meubles", "votre arbre", "Arbres à chat", "Maine", "—",
             "loris09890", "/apps/track123"]


def texte_client(html):
    """Le HTML sans scripts ni styles : ce que lit le client et ce que lit Google."""
    return re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S | re.I)


def controler_page(chemin, html):
    propre = texte_client(html)
    echecs = []
    for chaine in INTERDITS:
        if chaine in propre:
            i = propre.index(chaine)
            echecs.append(f"{chemin} : chaîne interdite {chaine!r} : …{propre[max(0, i - 60):i + 40]!r}")
    # délai de confort différent de JOURS, toutes casses, alts compris
    echecs += [f"{chemin} : délai de retour {e!r}, attendu {JOURS} jours" for e in ecarts(propre, JOURS)]
    return echecs


def controler_footer(html):
    m = re.search(r"<footer[^>]*>(.*?)</footer>", html, flags=re.S)
    pied = m.group(1) if m else ""
    return [f"footer : identité absente {x!r}" for x in IDENTITE_PIED if x not in pied]


def liens_footer(html):
    m = re.search(r"<footer[^>]*>(.*?)</footer>", html, flags=re.S)
    return re.findall(r'href="([^"]+)"', m.group(1)) if m else []


_cache = {}


def lire(chemin, mini=20000):
    """Une requête par URL ; un 429 ou une page minuscule = storefront bridé, on échoue bruyamment."""
    if chemin in _cache:
        return _cache[chemin]
    req = urllib.request.Request(BASE + chemin, headers={"User-Agent": "Mozilla/5.0 (verif_legal)"})
    for essai in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                code, corps = r.status, r.read().decode("utf-8", "replace")
            break
        except urllib.error.HTTPError as e:
            if e.code == 429 and essai < 3:
                time.sleep(8 * (essai + 1))
                continue
            code, corps = e.code, ""
            break
    if code == 200 and len(corps) < mini:
        raise RuntimeError(f"{chemin} rend {len(corps)} octets : storefront probablement bridé")
    _cache[chemin] = (code, corps)
    time.sleep(1)
    return code, corps


def fiches():
    """Toutes les fiches publiées, lues dans le sitemap produits (le délai de confort vit aussi dans les alts)."""
    index = lire("/sitemap.xml", mini=0)[1]
    chemins = []
    for carte in re.findall(r"<loc>(https://[^<]*sitemap_products[^<]*)</loc>", index):
        xml = lire(carte.replace(BASE, "").replace("&amp;", "&"), mini=0)[1]
        chemins += [u.replace(BASE, "") for u in re.findall(r"<loc>(https://[^<]*/products/[^<]*)</loc>", xml)]
    return chemins


def controles_api():
    from boutique import charger_env, graphql
    env = charger_env("~/.shopify-calinuage.env")
    d = graphql(env, """{ shop { shopPolicies { type body } }
      deliveryProfiles(first: 5) { nodes { profileLocationGroups { locationGroupZones(first: 20) { nodes {
        zone { name } methodDefinitions(first: 20) { nodes { name active
          rateProvider { ... on DeliveryRateDefinition { price { amount } } } methodConditions { field } } } } } } } } }""")["data"]
    echecs = []
    types = {p["type"] for p in d["shop"]["shopPolicies"] if (p["body"] or "").strip()}
    for t in ["LEGAL_NOTICE", "TERMS_OF_SERVICE", "PRIVACY_POLICY", "REFUND_POLICY", "SHIPPING_POLICY", "CONTACT_INFORMATION"]:
        if t not in types:
            echecs.append(f"API : politique {t} absente ou vide")
    zones = [z for p in d["deliveryProfiles"]["nodes"] for g in p["profileLocationGroups"]
             for z in g["locationGroupZones"]["nodes"]]
    if [z["zone"]["name"] for z in zones] != ["France"]:
        echecs.append(f"API : zones de livraison {[z['zone']['name'] for z in zones]}, attendu ['France']")
    for z in zones:
        methodes = [m for m in z["methodDefinitions"]["nodes"] if m["active"]]
        prix = [(m["name"], (m["rateProvider"] or {}).get("price", {}).get("amount"), bool(m["methodConditions"])) for m in methodes]
        if len(methodes) != 1 or float(prix[0][1] or -1) != 0 or prix[0][2]:
            echecs.append(f"API : zone {z['zone']['name']} : méthodes {prix}, attendu une seule à 0 € sans condition")
    return echecs


def main():
    echecs = []
    chemins = PAGES + POLITIQUES + ["/", "/collections/peluche", "/pages/aide", "/cart"] + fiches()
    for chemin in chemins:
        code, html = lire(chemin)
        if code != 200:
            echecs.append(f"{chemin} : HTTP {code}")
            continue
        echecs += controler_page(chemin, html)
    for chemin in AVEC_DELAI:
        echecs += [f"{chemin} : délai absent {d!r}" for d in DELAIS if d not in lire(chemin)[1]]
    for chemin in AVEC_DELAI_RETOUR:
        if RETOUR_ATTENDU not in lire(chemin)[1]:
            echecs.append(f"{chemin} : {RETOUR_ATTENDU!r} absent")
        if JOURS == 14 and "trente (30) jours" in lire(chemin)[1]:
            echecs.append(f"{chemin} : extension 30 jours encore écrite alors que le site affiche 14")
    for chemin in AVEC_EMAIL:
        if EMAIL not in lire(chemin)[1]:
            echecs.append(f"{chemin} : {EMAIL} absent")
    echecs += controler_footer(lire("/")[1])
    liens = liens_footer(lire("/")[1])
    if "/pages/plan-du-site" not in liens:
        echecs.append("footer : lien Plan du site absent")
    for lien in liens:
        if lien.startswith("/") and lien.split("#")[0] not in _cache:
            code, _ = lire(lien.split("#")[0])
            if code != 200:
                echecs.append(f"footer : {lien} rend HTTP {code}")
    echecs += controles_api()
    for e in echecs:
        print("ECHEC", e)
    print(f"{len(echecs)} échec(s)" if echecs else "OK : pages légales, politiques, livraison et footer conformes")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
