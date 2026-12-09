"""Glossaire fr → de, nl, en (anglais australien) : un terme, une traduction, partout.
Les termes de recherche viennent de la carte des mots-clés du design du 08/12 (Ubersuggest)."""

GLOSSAIRE = {
    "doudou plat": {"de": "Schnuffeltuch", "nl": "knuffeldoekje", "en": "baby comforter"},
    "doudou": {"de": "Schnuffeltuch", "nl": "knuffeldoekje", "en": "comforter"},
    "peluche": {"de": "Kuscheltier", "nl": "knuffel", "en": "plush toy"},
    "ours en peluche": {"de": "Teddybär", "nl": "teddybeer", "en": "teddy bear"},
    "ourson en peluche": {"de": "Teddybär", "nl": "teddybeer", "en": "teddy bear"},
    "oursons en peluche": {"de": "Teddybär", "nl": "teddybeer", "en": "teddy bear"},
    "cadeau de naissance": {"de": "Geschenk zur Geburt", "nl": "kraamcadeau", "en": "newborn gift"},
    "dès la naissance": {"de": "Ab Geburt", "nl": "Vanaf de geboorte", "en": "From birth"},
    "livraison offerte": {"de": "Kostenloser Versand", "nl": "Gratis verzending", "en": "Free shipping"},
    "6 à 10 jours ouvrés": {"de": "6 bis 10 Werktage", "nl": "6 tot 10 werkdagen", "en": "8 to 15 business days"},  # en = /en-au seul : délai Australie (Raji, 09/12)
    "personnalisé": {"de": "personalisiert", "nl": "gepersonaliseerd", "en": "personalised"},
    "lange": {"de": "Mulltuch", "nl": "hydrofiele doek", "en": "muslin wrap"},
    "gaze de coton": {"de": "Baumwollmusselin", "nl": "katoenen hydrofiel", "en": "cotton muslin"},
    "mousseline": {"de": "Musselin", "nl": "hydrofiel", "en": "muslin"},
    # Options : les valeurs de la locale cl.options.* doivent être exactement celles-ci (le thème compare).
    "Formule": {"de": "Paket", "nl": "Pakket", "en": "Bundle"},
    "coloris": {"de": "Farbe", "nl": "kleur", "en": "colour"},
    "imprimé": {"de": "Muster", "nl": "print", "en": "print"},
    "Sa jumelle": {"de": "Ihre Zwillingsschwester", "nl": "Haar tweeling", "en": "Her twin"},  # marqueur cherché par le thème dans les puces
}

import re  # noqa: E402

# Imposés à l'identique sur les options (entrees), pas cherchés dans les phrases.
TERMES_OPTIONS = {"Formule", "coloris", "imprimé", "Sa jumelle"}


def ecarts(memoire, langue):
    """(source, terme, attendu) pour chaque traduction qui ne reprend pas le terme du glossaire."""
    out = []
    termes = sorted((t for t in GLOSSAIRE if t not in TERMES_OPTIONS), key=len, reverse=True)
    for fr, trad in memoire.items():
        reste = re.sub(r"<[^>]+>", " ", fr)  # un href (/collections/ours-en-peluche) n'est pas du texte
        for terme in termes:  # le plus long d'abord : « ours en peluche » masque « peluche »
            motif = re.compile(rf"(?<!\w){re.escape(terme)}(?!\w)", re.I)
            if motif.search(reste):
                admis = [GLOSSAIRE[u][langue].lower() for u in termes if u == terme or u in terme]
                if not any(x in trad.lower() for x in admis):
                    out.append((fr, terme, GLOSSAIRE[terme][langue]))
                reste = motif.sub(" ", reste)
    return out


def option(nom, langue):
    """Nom d'option traduit à l'identique du glossaire (le thème le compare), casse de la source gardée."""
    for terme, cibles in GLOSSAIRE.items():
        if terme in TERMES_OPTIONS and terme.lower() == nom.lower():
            v = cibles[langue]
            return v[:1].upper() + v[1:] if nom[:1].isupper() else v[:1].lower() + v[1:]
    return None
