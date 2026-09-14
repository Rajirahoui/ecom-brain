#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire d'un theme GMC minimal tout ce qui vend plus que le produit seul.
Douze substitutions sur cinq fichiers (spec 2026-09-14 § 2) :
  ch-fiche-produit.liquid : 2 blocs formules, 2 bumps herbe a chat
  ch-fiche.liquid (Massif) : 2 blocs formules, 2 bumps herbe a chat
  ch-header.liquid         : le bandeau image du tiroir « guide ... offert »
  ch-panier.liquid         : la ligne « guide ... offert avec chaque arbre »
  ch-guide7.liquid         : deux kickers « GUIDE OFFERT » -> « GUIDE À LIRE EN LIGNE »
Les fichiers sont LUS SUR LE THEME CIBLE (jamais la copie locale), chaque
substitution affirme son nombre d'occurrences, les bornes se trouvent par
equilibrage de balises (incident du 03/09 : une regex gourmande a emporte
428 lignes), et un plafond de lignes perdues par fichier refuse toute derive.
Le script refuse un theme MAIN et un theme dont le nom ne commence pas par
« GMC minimal ».
Usage :
    python3 gmc_minimal.py --theme <id>            # dry-run : comptes et lignes perdues
    python3 gmc_minimal.py --theme <id> --ecrire   # pousse, sauvegarde, relit
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from empreintes_theme import gid  # noqa: E402

RACINE = Path(__file__).parent
SAUVEGARDE = RACINE / "backup-gmc-2026-09-14"
PREFIXE_NOM = "GMC minimal"

FICHIERS = [
    "sections/ch-fiche-produit.liquid",
    "sections/ch-fiche.liquid",
    "sections/ch-header.liquid",
    "sections/ch-panier.liquid",
    "sections/ch-guide7.liquid",
]
# Lignes qu'un fichier a le droit de perdre, au plus. Au dela, on n'ecrit pas.
PLAFOND_LIGNES = {
    "sections/ch-fiche-produit.liquid": 60,
    "sections/ch-fiche.liquid": 60,
    "sections/ch-header.liquid": 15,
    "sections/ch-panier.liquid": 6,
    "sections/ch-guide7.liquid": 0,
}
# Ce qui ne doit plus exister dans le fichier apres transformation.
INTERDITS = {
    "sections/ch-fiche-produit.liquid": ['data-ch-bloc="formules"', "render 'ch-formules'",
                                         'data-ch-bloc="bump"', 'class="ch-bump"'],
    "sections/ch-fiche.liquid": ['data-ch-bloc="formules"', "render 'ch-formules'",
                                 "<!-- Bump -->", 'class="ch-bump"'],
    "sections/ch-header.liquid": ["7 premiers jours offert", "Lisible en ligne, envoyé avec chaque arbre"],
    "sections/ch-panier.liquid": ["offert avec chaque arbre"],
    "sections/ch-guide7.liquid": ["GUIDE OFFERT"],
}

OUVERTURE_FORMULES = '<div data-ch-bloc="formules">'
IF_BUMP_PRODUIT = "{%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}"
ENDIF_BUMP_PRODUIT = "{%- endif -%}"
ANCRE_BUMP_MASSIF = "<!-- Bump -->"
IF_BUMP_MASSIF = "{% if herbe_v and herbe_v.available %}"
ENDIF_BUMP_MASSIF = "{% endif %}"
OUVERTURE_BANDEAU = '<div style="position: relative; height: 96px; overflow: hidden; flex-shrink: 0;">'
OUVERTURE_REASS = '<div class="ch-pan-reass-l">'


def fin_element(texte, debut, balise):
    """Index juste apres la balise fermante qui equilibre l'element ouvert a `debut`."""
    ouvre = re.compile(r"<" + balise + r"\b")
    ferme = re.compile(r"</" + balise + r"\s*>")
    profondeur, pos = 0, debut
    while True:
        mo = ouvre.search(texte, pos)
        mf = ferme.search(texte, pos)
        if not mf:
            raise ValueError(f"<{balise}> ouvert a {debut} jamais ferme")
        if mo and mo.start() < mf.start():
            profondeur += 1
            pos = mo.end()
        else:
            profondeur -= 1
            pos = mf.end()
            if profondeur == 0:
                return pos


def _positions(texte, marqueur, attendu, contenant=None, balise=None):
    positions = [m.start() for m in re.finditer(re.escape(marqueur), texte)]
    if contenant is not None:
        positions = [p for p in positions
                     if contenant in texte[p:fin_element(texte, p, balise)]]
    if len(positions) != attendu:
        raise ValueError(f"{marqueur!r}"
                         + (f" contenant {contenant!r}" if contenant else "")
                         + f" : {len(positions)} occurrence(s), {attendu} attendue(s)")
    return positions


def retirer_elements(texte, ouverture, balise, attendu, contenant=None):
    """Retire chaque element `balise` dont la balise ouvrante est exactement `ouverture`
    (et dont le contenu porte `contenant`, si donne). Affirme le nombre."""
    for debut in reversed(_positions(texte, ouverture, attendu, contenant, balise)):
        texte = texte[:debut] + texte[fin_element(texte, debut, balise):]
    return texte


def retirer_if_autour_label(texte, ouverture_if, fermeture_if, attendu, ancre=None):
    """Retire `{% if %}<label>...</label>{% endif %}`, depuis l'ancre qui precede le if
    quand il y en a une. Entre le if et le label, et entre </label> et le endif :
    des blancs seulement, sinon on refuse (le bloc n'a pas la forme attendue)."""
    marqueur = ancre or ouverture_if
    for debut in reversed(_positions(texte, marqueur, attendu)):
        i_if = texte.index(ouverture_if, debut)
        if texte[debut + len(marqueur):i_if].strip():
            raise ValueError(f"{marqueur!r} n'est pas suivi directement du if")
        i_label = texte.index("<label", i_if)
        if texte[i_if + len(ouverture_if):i_label].strip():
            raise ValueError("du contenu entre le if et le <label>")
        fin_label = fin_element(texte, i_label, "label")
        i_endif = texte.index(fermeture_if, fin_label)
        if texte[fin_label:i_endif].strip():
            raise ValueError("du contenu entre </label> et le endif")
        texte = texte[:debut] + texte[i_endif + len(fermeture_if):]
    return texte


def remplacer(texte, avant, apres, attendu):
    n = texte.count(avant)
    if n != attendu:
        raise ValueError(f"{avant!r} : {n} occurrence(s), {attendu} attendue(s)")
    return texte.replace(avant, apres)


def _fiche_produit(t):
    t = retirer_elements(t, OUVERTURE_FORMULES, "div", 2)
    return retirer_if_autour_label(t, IF_BUMP_PRODUIT, ENDIF_BUMP_PRODUIT, 2)


def _massif(t):
    t = retirer_elements(t, OUVERTURE_FORMULES, "div", 2)
    return retirer_if_autour_label(t, IF_BUMP_MASSIF, ENDIF_BUMP_MASSIF, 2, ancre=ANCRE_BUMP_MASSIF)


def _header(t):
    return retirer_elements(t, OUVERTURE_BANDEAU, "div", 1, contenant="7 premiers jours offert")


def _panier(t):
    return retirer_elements(t, OUVERTURE_REASS, "div", 1, contenant="offert avec chaque arbre")


def _guide7(t):
    t = remplacer(t, "GUIDE OFFERT AVEC CHAQUE ARBRE", "GUIDE À LIRE EN LIGNE", 1)
    return remplacer(t, "GUIDE OFFERT, À LIRE EN LIGNE", "GUIDE À LIRE EN LIGNE", 1)


TRANSFORMATIONS = {
    "sections/ch-fiche-produit.liquid": _fiche_produit,
    "sections/ch-fiche.liquid": _massif,
    "sections/ch-header.liquid": _header,
    "sections/ch-panier.liquid": _panier,
    "sections/ch-guide7.liquid": _guide7,
}


def transformer(filename, texte):
    """Applique la transformation du fichier, puis verifie plafond de lignes et interdits."""
    apres = TRANSFORMATIONS[filename](texte)
    perdues = texte.count("\n") - apres.count("\n")
    if perdues > PLAFOND_LIGNES[filename]:
        raise ValueError(f"{filename} : {perdues} lignes perdues, plafond {PLAFOND_LIGNES[filename]}")
    restes = [m for m in INTERDITS[filename] if m in apres]
    if restes:
        raise ValueError(f"{filename} : encore present apres transformation : {restes}")
    return apres


# ---- acces au theme ----------------------------------------------------------

THEME = "query($id: ID!) { theme(id: $id) { id name role } }"
LIRE = """query($id: ID!, $f: [String!]) { theme(id: $id) { files(filenames: $f, first: 20) {
  nodes { filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
POUSSER = """mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) {
    upsertedThemeFiles { filename } userErrors { filename code message } } }"""


def theme_cible(brut):
    r = gql(THEME, {"id": gid(brut)})
    t = r.get("data", {}).get("theme")
    if not t:
        raise SystemExit(f"ARRET : theme {brut} introuvable ({r.get('errors')})")
    if t["role"] == "MAIN":
        raise SystemExit("ARRET : ce theme est EN LIGNE, ce script ne l'ecrit jamais")
    if not t["name"].startswith(PREFIXE_NOM):
        raise SystemExit(f"ARRET : nom {t['name']!r}, attendu un nom commencant par {PREFIXE_NOM!r}")
    print(f"theme cible : {t['name']}  {t['id']}  ({t['role']})")
    return t["id"]


def lire(theme_gid, noms):
    r = gql(LIRE, {"id": theme_gid, "f": noms})
    out = {n["filename"]: n["body"]["content"] for n in r["data"]["theme"]["files"]["nodes"]}
    absents = [n for n in noms if n not in out]
    if absents:
        raise SystemExit(f"ARRET : absents du theme cible : {absents}")
    return out


def main(argv):
    if "--theme" not in argv:
        print(__doc__)
        return 2
    brut = argv[argv.index("--theme") + 1]
    ecrire = "--ecrire" in argv
    tgid = theme_cible(brut)
    originaux = lire(tgid, FICHIERS)
    nouveaux = {}
    for f in FICHIERS:
        nouveaux[f] = transformer(f, originaux[f])
        print(f"  {f:36} {len(originaux[f]):>7} -> {len(nouveaux[f]):>7} octets, "
              f"{originaux[f].count(chr(10)) - nouveaux[f].count(chr(10))} lignes perdues")
    if not ecrire:
        print("\ndry-run : rien pousse. Relancer avec --ecrire.")
        return 0

    SAUVEGARDE.mkdir(exist_ok=True)
    for f in FICHIERS:
        (SAUVEGARDE / f.replace("/", "__")).write_text(originaux[f], encoding="utf-8")
    print(f"\noriginaux sauvegardes dans {SAUVEGARDE.name}/")

    files = [{"filename": f, "body": {"type": "TEXT", "value": nouveaux[f]}} for f in FICHIERS]
    r = gql(POUSSER, {"id": tgid, "files": files})
    d = r["data"]["themeFilesUpsert"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    confirmes = {x["filename"] for x in d["upsertedThemeFiles"]}
    manques = [f for f in FICHIERS if f not in confirmes]
    if manques:
        print("ARRET : accepte sans confirmation pour", manques)
        return 1

    relus = lire(tgid, FICHIERS)
    ecarts = [f for f in FICHIERS if relus[f] != nouveaux[f]]
    if ecarts:
        print("ARRET : relecture distante differente du contenu pousse :", ecarts)
        return 1
    print("relecture distante : 5/5 fichiers identiques au contenu pousse")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
