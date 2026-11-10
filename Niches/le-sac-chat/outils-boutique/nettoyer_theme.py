"""Nettoyage du thème le-sac-chat, phase 1 : rien de visible, rien de SEO.

Ce que fait la phase 1 :
  1. supprime les sections et les snippets que rien n'utilise (liste figée dans nettoyage-2026-11-03/morts.json :
     aucun gabarit, aucun groupe de sections, aucun {% section %}, aucun render/include, et leur nom n'apparaît
     dans aucun JS ni CSS) ;
  2. ne charge jQuery (162 Ko, bloquant) et popup.js que sur les fiches produit, seules pages qui s'en servent
     (main-product et dynamic-tabs) ;
  3. retire lozad.min.js (bloquant, chargé depuis jsdelivr) : aucun code ne l'initialise ;
  4. retire de texte-image.liquid le second chargement de la police Quicksand, déjà chargée par theme.liquid.

Toujours sur un thème donné (la copie de test d'abord). Sauvegarde de chaque fichier touché avant écriture.

Usage :
    python3 nettoyer_theme.py <id_theme>            # aperçu
    python3 nettoyer_theme.py <id_theme> --ecrire
"""
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from admin import gql  # noqa: E402

DOSSIER = os.path.join(ICI, "nettoyage-2026-11-03")
MORTS = json.load(open(os.path.join(DOSSIER, "morts.json"), encoding="utf-8"))

REMPLACEMENTS = {
    "layout/theme.liquid": [
        ('    <script type="text/javascript" src="https://cdn.jsdelivr.net/npm/lozad/dist/lozad.min.js"></script>\n', ""),
        ('    <script type="text/javascript" src="{{ \'jquery.js\' | asset_url }}"></script>\n',
         "    {%- comment -%} jQuery ne sert qu'aux fiches produit (main-product, dynamic-tabs, popup.js) {%- endcomment -%}\n"
         "    {%- if template.name == 'product' -%}\n"
         "      <script type=\"text/javascript\" src=\"{{ 'jquery.js' | asset_url }}\"></script>\n"
         "    {%- endif -%}\n"),
        ("    <script src=\"{{ 'popup.js' | asset_url }}\" defer=\"defer\"></script>\n",
         "    {%- if template.name == 'product' -%}\n"
         "      <script src=\"{{ 'popup.js' | asset_url }}\" defer=\"defer\"></script>\n"
         "    {%- endif -%}\n"),
    ],
    "sections/texte-image.liquid": [
        ('<link href="https://fonts.googleapis.com/css2?family=Quicksand:wght@400;600;700&display=swap" rel="stylesheet">\n', ""),
    ],
}


def lire(theme, noms):
    out = {}
    for i in range(0, len(noms), 50):
        r = gql("""query($t:ID!,$f:[String!]){ theme(id:$t){ files(filenames:$f, first:50){ nodes{ filename
            body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }""", {"t": theme, "f": noms[i:i + 50]})
        out.update({n["filename"]: n["body"]["content"] for n in r["theme"]["files"]["nodes"]})
    return out


def preparer(theme):
    contenus = lire(theme, list(REMPLACEMENTS))
    nouveaux = {}
    for f, regles in REMPLACEMENTS.items():
        s = contenus[f]
        nl = "\r\n" if "\r\n" in s else "\n"
        for old, new in regles:
            old, new = old.replace("\n", nl), new.replace("\n", nl)
            if s.count(old) != 1:
                sys.exit(f"{f} : {s.count(old)} occurrence(s) de {old[:70]!r}, on arrête")
            s = s.replace(old, new)
        nouveaux[f] = s
    supprimer = [f"sections/{x}.liquid" for x in MORTS["sections"]] + [f"snippets/{x}.liquid" for x in MORTS["snippets"]]
    return contenus, nouveaux, supprimer


def main():
    theme = sys.argv[1]
    if not theme.startswith("gid://"):
        theme = f"gid://shopify/OnlineStoreTheme/{theme}"
    ecrire = "--ecrire" in sys.argv
    avant, apres, supprimer = preparer(theme)
    existants = lire(theme, supprimer)
    print(f"{len(apres)} fichiers modifiés, {len(existants)}/{len(supprimer)} fichiers morts présents")
    if not ecrire:
        return
    sauv = os.path.join(DOSSIER, "sauvegarde-" + theme.split("/")[-1])
    for f, c in {**avant, **existants}.items():
        p = os.path.join(sauv, f)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8", newline="").write(c)
    d = gql("""mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){
        upsertedThemeFiles{ filename } userErrors{ message filename } } }""",
            {"t": theme, "f": [{"filename": f, "body": {"type": "TEXT", "value": c}} for f, c in apres.items()]})
    print("modifiés :", d["themeFilesUpsert"])
    noms = list(existants)
    for i in range(0, len(noms), 50):
        d = gql("""mutation($t:ID!,$f:[String!]!){ themeFilesDelete(themeId:$t, files:$f){
            deletedThemeFiles{ filename } userErrors{ message filename } } }""", {"t": theme, "f": noms[i:i + 50]})
        r = d["themeFilesDelete"]
        print(f"supprimés : {len(r['deletedThemeFiles'])}, erreurs : {r['userErrors']}")


if __name__ == "__main__":
    main()
