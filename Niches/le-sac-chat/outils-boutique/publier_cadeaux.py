"""Met en ligne le bloc « Inclus avec votre sac » (snippet + 14 gabarits de fiche), préparé le 2026-11-01.

Refuse de publier tant que l'envoi des cadeaux n'est pas en ligne : le bloc promet un code cadeau de
20 € et l'ebook par e-mail, et c'est le flow Klaviyo « Le Sac Chat · Vos cadeaux (ebook + code 20 €) »
qui tient la promesse (Niches/le-sac-chat/emails/, Flows email.md).

Usage :
    python3 publier_cadeaux.py            # vérifications seulement
    python3 publier_cadeaux.py --ecrire   # publie sur le thème en ligne puis relit
"""
import glob
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from admin import gql  # noqa: E402

THEME = "gid://shopify/OnlineStoreTheme/194385117524"
A_PUBLIER = os.path.join(ICI, "cadeaux-a-publier")
AVANT = os.path.join(ICI, "sauvegardes-2026-11-01", "theme-avant-cadeaux", "templates")


def lire(noms):
    q = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f, first:50){ nodes{ filename
        body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }"""
    n = gql(q, {"id": THEME, "f": noms})["theme"]["files"]["nodes"]
    return {x["filename"]: (x["body"] or {}).get("content") for x in n}


def ecrire(paires):
    d = gql("""mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$t, files:$f){
        upsertedThemeFiles{ filename } userErrors{ message filename } } }""",
            {"t": THEME, "f": [{"filename": nom, "body": {"type": "TEXT", "value": open(local, encoding="utf-8").read()}} for local, nom in paires]})
    return d["themeFilesUpsert"]


def main(publier):
    sys.path.insert(0, os.path.join(ICI, "..", "emails"))
    from klaviyo_api import api
    ids = json.load(open(os.path.join(ICI, "..", "emails", "klaviyo-ids.json"), encoding="utf-8"))
    fid = ids["flows"]["Le Sac Chat · Vos cadeaux (ebook + code 20 €)"]
    statut = api("GET", "/api/flows/%s/" % fid)["data"]["attributes"]["status"]
    if statut != "live":
        sys.exit("Le flow Klaviyo des cadeaux est « %s », pas « live » : on ne publie pas." % statut)
    gabarits = sorted(glob.glob(os.path.join(A_PUBLIER, "templates", "*.json")))
    noms = ["templates/" + os.path.basename(g) for g in gabarits]
    en_ligne = lire(noms)
    bouge = [n for n in noms if en_ligne.get(n) != open(os.path.join(AVANT, os.path.basename(n)), encoding="utf-8").read()]
    if bouge:
        sys.exit(f"Ces gabarits ont changé en ligne depuis la préparation, à refaire à la main : {bouge}")
    print(f"{len(noms)} gabarits inchangés en ligne, flow des cadeaux en ligne.")
    if not publier:
        return
    print(ecrire([(os.path.join(A_PUBLIER, "snippets", "cadeaux-inclus.liquid"), "snippets/cadeaux-inclus.liquid")]))
    print(ecrire([(g, n) for g, n in zip(gabarits, noms)]))
    relu = lire(noms)
    ok = sum(1 for n in noms if "custom_liquid_cadeaux" in (relu.get(n) or ""))
    print(f"relus avec le bloc : {ok}/{len(noms)}")


if __name__ == "__main__":
    main("--ecrire" in sys.argv)
