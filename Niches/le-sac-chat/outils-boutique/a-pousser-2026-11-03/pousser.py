"""Pousse les 2 fichiers prêts (badge Économisez, étoiles réelles, liens du texte SEO, bouton Notre histoire).

Refuse si la version en ligne a bougé depuis la préparation (comparée à sauvegardes-2026-11-03/theme-avant-badge/).
Usage : python3 a-pousser-2026-11-03/pousser.py
"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, ".."))
from admin import gql
T = "gid://shopify/OnlineStoreTheme/194385117524"
AVANT = os.path.join(ICI, "..", "sauvegardes-2026-11-03", "theme-avant-badge")
FS = ["sections/grille-produit.liquid", "templates/index.json"]
lire = lambda p: open(p, encoding="utf-8", newline="").read()
r = gql('query($f:[String!]){ theme(id:"%s"){ files(filenames:$f){ nodes{ filename body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }' % T, {"f": FS})
for n in r["theme"]["files"]["nodes"]:
    if n["body"]["content"] != lire(os.path.join(AVANT, n["filename"])):
        sys.exit("A bougé en ligne depuis la préparation : " + n["filename"])
d = gql("""mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){ upsertedThemeFiles{ filename } userErrors{ message filename } } }""",
        {"t": T, "f": [{"filename": f, "body": {"type": "TEXT", "value": lire(os.path.join(ICI, f))}} for f in FS]})
print(d)
