"""Ancre ou désancre les liens entre guides selon ce qui est réellement publié.

Un article programmé rend 404 jusqu'à sa bascule. Un guide en ligne qui pointe un guide
programmé envoie donc le lecteur dans le mur, et Google indexe un lien mort. Ce script lit
l'état de publication sur la boutique, puis, dans chaque corps local :

- cible publiée, et publiée AVANT l'article qui la cite : le texte devient un lien ;
- cible encore programmée ou publiée après : le lien redevient du texte simple.

Il est idempotent : à relancer après chaque bascule (le 02, 03, 04 et 05/11), puis
`envoyer_articles.py --brouillon` pour pousser les corps.

Usage : python3 outils/reposer_liens.py [--dry-run]
"""
import argparse
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

ENV = "~/.shopify-calinuage.env"
DOMAINE = "016bth-kb.myshopify.com"
BLOG = "conseils"


def etat_publication(env):
    """handle -> date de parution effective (publishedAt), None si brouillon sans date."""
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ articles(first:50){
      nodes{ handle isPublished publishedAt } } } } }"""
    noeuds = graphql(env, requete, {"q": f"handle:{BLOG}"})["data"]["blogs"]["nodes"][0]
    return {a["handle"]: (a["isPublished"], a["publishedAt"]) for a in noeuds["articles"]["nodes"]}


def liens_du_corps(html):
    """[(handle, texte, ancré)] pour chaque lien de guide, ancré ou laissé en texte."""
    trouves = [(h, t, True) for h, t in re.findall(
        r'<a href="/blogs/conseils/([a-z0-9\-]+)">([^<]+)</a>', html)]
    deja = {t for _, t, _ in trouves}
    for h, t in re.findall(r'<span data-guide="([a-z0-9\-]+)">([^<]+)</span>', html):
        if t not in deja:
            trouves.append((h, t, False))
    return trouves


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    env = charger_env(ENV)
    verifier_boutique(env, DOMAINE)
    etat = etat_publication(env)
    manifeste = json.loads((ICI / "articles" / "manifeste.json").read_text())
    quand = {a["handle"]: a.get("publier_le") for a in manifeste["articles"]}

    change = 0
    for fiche in manifeste["articles"]:
        source = fiche["handle"]
        p = ICI / "articles" / f"{source}.html"
        html = p.read_text()
        # Date à laquelle CE guide est lu : sa programmation, sinon sa parution passée.
        ma_date = quand.get(source) or (etat.get(source) or (False, None))[1] or ""
        for cible, texte, ancre in liens_du_corps(html):
            publie, date_cible = etat.get(cible, (False, None))
            date_prevue = quand.get(cible) or date_cible or ""
            lisible = bool(date_prevue) and date_prevue <= ma_date
            if lisible and not ancre:
                html = html.replace(f'<span data-guide="{cible}">{texte}</span>',
                                    f'<a href="/blogs/conseils/{cible}">{texte}</a>')
                print(f"{source:28} + lien vers {cible}")
                change += 1
            elif not lisible and ancre:
                html = html.replace(f'<a href="/blogs/conseils/{cible}">{texte}</a>',
                                    f'<span data-guide="{cible}">{texte}</span>')
                print(f"{source:28} - lien vers {cible} (pas encore en ligne le {ma_date[:10] or 'jour de parution'})")
                change += 1
        if not args.dry_run:
            p.write_text(html)
    print(f"{change} lien(s) ajusté(s)" + (" (simulation)" if args.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
