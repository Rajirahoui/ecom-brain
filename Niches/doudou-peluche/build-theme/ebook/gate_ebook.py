"""Gate du guide « Les 7 premiers jours » : rien n'entre dans le PDF sans 0 refus ici.

Contrôle les 12 pages de `contenu.PAGES` contre le BRIEF § 0 (voix, mots bannis, zéro tiret
cadratin), le pivot du 20/10 (aucune mention de certificat, de norme ni d'âge minimum) et les
anti-objectifs du design : zéro promesse de sommeil, zéro prix, zéro lien produit.

Les listes de mots viennent de `outils/gate_articles.py`, source unique de la niche.

Usage : python3 ebook/gate_ebook.py              # contrôle, liens compris
        python3 ebook/gate_ebook.py --hors-ligne # sans ouvrir les liens
Code de sortie 0 si tout passe.
"""
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "outils"))
from gate_articles import MOTS_BANNIS, PIVOT_INTERDIT  # noqa: E402  source unique des listes

PAGES_ATTENDUES = 12

# Le design interdit la promesse de sommeil : le guide accompagne un rituel, il ne promet rien.
PROMESSES_SOMMEIL = ["fera dormir", "fait dormir", "endort votre enfant", "dormira mieux",
                     "nuits completes", "nuit complete", "favorise le sommeil", "aide a dormir",
                     "aide a s'endormir", "garantit"]
# Un prix dans un fichier deja parti par e-mail ne se corrige plus (design, tache 1).
PRIX = re.compile(r"[€$£]|\d+\s*(euros?|eur\b|centimes?)|\d+,\d{2}\s*(eur|e)\b", re.I)
# Un lien produit dans un PDF deja parti ne se corrige plus, et le guide est un cadeau.
LIEN_PRODUIT = re.compile(r"/products?/", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿]")
# Champs sans texte client. `sources` en porte (les libelles), il est traite a part ;
# `contact` et `lien_contact` sont des adresses, controlees comme liens, pas comme copy.
IGNORES = {"type", "cle", "image", "numero", "lien_contact", "contact"}

NAVIGATEUR = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"}


def normaliser(texte):
    """Minuscules, apostrophes typographiques ramenees a l'apostrophe droite, accents retires.

    Sans ca, « DES LA NAISSANCE » et « n’a pas de certificat » passent sous le radar.
    """
    plat = texte.replace("’", "'").replace("ʼ", "'")
    # NFKD, pas NFD : il rabat l'espace insecable et l'espace fine sur l'espace ordinaire
    # et casse les ligatures. Sans lui, « des<NBSP>la naissance » et « certificat » ligature passent.
    plat = unicodedata.normalize("NFKD", plat)
    plat = "".join(c for c in plat if unicodedata.category(c) != "Mn")
    return plat.lower()


def _textes(page):
    """Tous les morceaux de texte client d'une page, a plat."""
    for cle, valeur in page.items():
        if cle in IGNORES:
            continue
        if isinstance(valeur, str):
            yield cle, valeur
        elif cle == "sources":
            for libelle, _url in valeur:   # le libelle est imprime page 12, l'url ne l'est pas
                yield cle, libelle
        elif isinstance(valeur, (list, tuple)):
            for element in valeur:
                for morceau in (element if isinstance(element, (list, tuple)) else [element]):
                    if isinstance(morceau, str):
                        yield cle, morceau


def _lien_vivant(url):
    """Rend None si le lien repond 200 sans changer de domaine, sinon la raison du refus."""
    depart = urllib.parse.urlsplit(url).netloc
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=NAVIGATEUR), timeout=20) as r:
            if r.status != 200:
                return f"code {r.status}"
            arrivee = urllib.parse.urlsplit(r.url).netloc
            return None if arrivee == depart else f"redirige vers {arrivee}"
    except (urllib.error.URLError, OSError, ValueError) as e:
        return f"injoignable ({type(e).__name__})"


def controler(pages, hors_ligne=False):
    """Rend la liste des refus. Vide = le guide peut entrer dans le PDF."""
    refus = []
    if len(pages) != PAGES_ATTENDUES:
        refus.append(f"{len(pages)} pages au lieu de {PAGES_ATTENDUES} pages")
    for page in pages:
        ou = page.get("cle", "?")
        for cle, texte in _textes(page):
            plat = normaliser(texte)
            if "—" in texte:
                refus.append(f"{ou}.{cle} : tiret cadratin")
            for mot in MOTS_BANNIS:
                if normaliser(mot) in plat:
                    refus.append(f"{ou}.{cle} : mot banni « {mot} »")
            for mot in PIVOT_INTERDIT:
                if normaliser(mot) in plat:
                    refus.append(f"{ou}.{cle} : pivot du 20/10, « {mot} »")
            for mot in PROMESSES_SOMMEIL:
                if normaliser(mot) in plat:
                    refus.append(f"{ou}.{cle} : promesse de sommeil, « {mot} »")
            if PRIX.search(plat):
                refus.append(f"{ou}.{cle} : prix dans le guide")
            if LIEN_PRODUIT.search(plat):
                refus.append(f"{ou}.{cle} : lien produit dans le guide")
            if EMOJI.search(texte):
                refus.append(f"{ou}.{cle} : emoji")
        if not hors_ligne:
            liens = list(page.get("sources", []))
            if page.get("lien_contact"):   # imprime page 12, il doit repondre comme les autres
                liens.append(("lien de contact", page["lien_contact"]))
            for libelle, url in liens:
                raison = _lien_vivant(url)
                if raison:
                    refus.append(f"{ou} : lien mort, « {libelle} » {raison}")
    return refus


if __name__ == "__main__":
    sys.path.insert(0, str(ICI))
    import contenu

    mauvais = controler(contenu.PAGES, hors_ligne="--hors-ligne" in sys.argv)
    for r in mauvais:
        print("REFUS", r)
    print(f"{len(mauvais)} refus")
    sys.exit(1 if mauvais else 0)
