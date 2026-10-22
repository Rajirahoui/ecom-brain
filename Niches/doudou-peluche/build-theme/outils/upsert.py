"""Pousse des fichiers du thème Calinuage un par un (themeFilesUpsert), sans écraser une autre session.

pousser.sh refuse un thème publié ; depuis le 22/10 « Calinuage v2 » est MAIN. Ici, pour chaque fichier :
live == local : rien à faire ; live absent ou == version du dernier commit : on pousse ;
sinon quelqu'un a écrit le live hors du dépôt : refus, rapatrier d'abord.
Usage : python3 outils/upsert.py sections/cl-pied.liquid templates/index.json ...
        python3 outils/upsert.py --rapatrie BASE.json templates/index.json
          (le fichier a été rapatrié du live puis modifié : on pousse si le live est encore BASE.json)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

THEME = f"gid://shopify/OnlineStoreTheme/{(ICI / 'theme' / '.theme_id').read_text().strip()}"


def _norm(texte):
    """Shopify préfixe les gabarits JSON d'un commentaire et les reformate : on compare leur contenu."""
    if texte is None or not texte.lstrip().startswith(("/*", "{")):
        return texte
    try:
        return json.loads(re.sub(r"^\s*/\*.*?\*/", "", texte, flags=re.S))
    except ValueError:
        return texte


def verdict(local, live, commit):
    local, live, commit = _norm(local), _norm(live), _norm(commit)
    if live == local:
        return "identique"
    if live is None or live == commit:
        return "pousser"
    return "refus"


def lire_live(env, nom):
    r = graphql(env, """query($id: ID!, $f: [String!]) { theme(id: $id) { files(filenames: $f) { nodes {
      body { ... on OnlineStoreThemeFileBodyText { content } } } } } }""", {"id": THEME, "f": [nom]})
    nodes = r["data"]["theme"]["files"]["nodes"]
    return nodes[0]["body"]["content"] if nodes else None


def version_commit(nom):
    r = subprocess.run(["git", "show", f"HEAD:./{nom}"], cwd=ICI / "theme", capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def main(noms, base=None):
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, "016bth-kb.myshopify.com")
    code = 0
    for nom in noms:
        local = (ICI / "theme" / nom).read_text()
        v = verdict(local, lire_live(env, nom), Path(base).read_text() if base else version_commit(nom))
        if v == "refus":
            print(f"REFUS {nom} : le live diffère du local et du dernier commit, rapatrier d'abord")
            code = 1
            continue
        if v == "pousser":
            r = graphql(env, """mutation($id: ID!, $f: [OnlineStoreThemeFilesUpsertFileInput!]!) {
              themeFilesUpsert(themeId: $id, files: $f) { upsertedThemeFiles { filename } userErrors { filename message } } }""",
                        {"id": THEME, "f": [{"filename": nom, "body": {"type": "TEXT", "value": local}}]})
            err = r.get("errors") or r["data"]["themeFilesUpsert"]["userErrors"]
            if err:
                print(f"ERREUR {nom} : {err}")
                code = 1
                continue
        print(f"{v:<9} {nom}")
    return code


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--rapatrie"]:
        sys.exit(main(args[2:3], base=args[1]))
    sys.exit(main(args))
