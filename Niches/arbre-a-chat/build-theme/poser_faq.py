#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose les PAA verbatim dans le corps ET dans le metachamp faq du manifeste.

Le gabarit veut la meme question a deux endroits : en H3 sous la H2 « Les questions que
Google pose sur cette recherche », et dans `custom.faq` pour le JSON-LD FAQPage. Les ecrire
a la main deux fois, c'est se tromper une fois. Ce script les ecrit depuis une seule source.

La source est un JSON { handle: [ {"q": "...", "a": "<p>...</p>"}, ... ] }. Le `a` peut
contenir du HTML pour le corps ; le metachamp recoit la meme reponse debarrassee des balises,
parce que Google lit du texte dans un FAQPage.

Refuse et n'ecrit rien si une question est deja utilisee ailleurs dans le blog, ou deux fois
dans le lot : le doublon de FAQ est la faute que le lot 3 a failli commettre (carte § 15.6).

Usage :
    python3 poser_faq.py faq_lot5.json articles/lot5.json --dry-run
    python3 poser_faq.py faq_lot5.json articles/lot5.json
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent
H2_PAA = "Les questions que Google pose sur cette recherche"


def sans_balises(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def questions_deja_en_ligne(handles_du_lot):
    """Les questions des articles deja crees, hors ceux que ce lot va ecrire."""
    sys.path.insert(0, str(RACINE))
    from shopify import gql  # import tardif : le dry-run hors ligne doit rester possible
    q = ('{ articles(first: 60) { nodes { handle '
         'metafield(namespace: "custom", key: "faq") { value } } } }')
    prises = {}
    for n in gql(q)["data"]["articles"]["nodes"]:
        if n["handle"] in handles_du_lot or not n.get("metafield"):
            continue
        for e in json.loads(n["metafield"]["value"]):
            prises[e["q"]] = n["handle"]
    return prises


def bloc_paa(faq):
    lignes = [f"<h2>{H2_PAA}</h2>"]
    for e in faq:
        corps = e["a"] if e["a"].lstrip().startswith("<") else f"<p>{e['a']}</p>"
        lignes.append(f"<h3>{e['q']}</h3>")
        lignes.append(corps)
    return "\n".join(lignes)


def remplacer_bloc(body, faq):
    motif = re.compile(r"<h2>%s</h2>.*?(?=<h2\b)" % re.escape(H2_PAA), re.S)
    if not motif.search(body):
        raise SystemExit(f"H2 « {H2_PAA} » introuvable ou non suivie d'une H2")
    return motif.sub(bloc_paa(faq) + "\n\n", body, count=1)


def main(argv):
    sec = argv[0] if argv else "faq_lot5.json"
    manifeste = Path(argv[1]) if len(argv) > 1 else RACINE / "articles" / "lot5.json"
    essai = "--dry-run" in argv

    source = json.load(open(RACINE / sec, encoding="utf-8"))
    lot = json.load(open(manifeste, encoding="utf-8"))
    handles = {a["handle"] for a in lot}

    erreurs, vues = [], {}
    for handle, faq in source.items():
        if handle not in handles:
            erreurs.append(f"{handle} : absent du manifeste")
        if len(faq) < 5:
            erreurs.append(f"{handle} : {len(faq)} questions, 5 minimum")
        for e in faq:
            if not e["q"].endswith("?"):
                erreurs.append(f"{handle} : question sans point d'interrogation : {e['q']}")
            if e["q"] in vues:
                erreurs.append(f"doublon dans le lot : « {e['q']} » ({vues[e['q']]} et {handle})")
            vues[e["q"]] = handle
    if not essai:
        prises = questions_deja_en_ligne(handles)
        for q, h in ((q, h) for q, h in vues.items() if q in prises):
            erreurs.append(f"deja en ligne sur {prises[q]} : « {q} »")

    if erreurs:
        for e in erreurs:
            print("REFUS ", e)
        return 1

    for a in lot:
        faq = source.get(a["handle"])
        if not faq:
            print("PASSE ", a["handle"], ": aucune faq fournie")
            continue
        chemin = RACINE / "articles" / f"{a['handle']}.html"
        body = remplacer_bloc(chemin.read_text(encoding="utf-8"), faq)
        a["faq"] = [{"q": e["q"], "a": sans_balises(e["a"])} for e in faq]
        if essai:
            print(f"(essai) {a['handle']} : {len(faq)} questions, corps {len(body)} c")
        else:
            chemin.write_text(body, encoding="utf-8")
            print(f"ECRIT  {a['handle']} : {len(faq)} questions")
    if not essai:
        manifeste.write_text(json.dumps(lot, ensure_ascii=False, indent=1), encoding="utf-8")
        print("manifeste mis a jour :", manifeste)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
