#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les sept fiches de la campagne sont-elles pretes pour Google Shopping ?

Par fiche : ACTIVE, en ligne sur la boutique, publiee sur le canal Google,
variante unique au bon identifiant, prix egal a la spec, aucun prix barre
incoherent. Imprime l'URL de la premiere image (celle que Shopping affiche)
pour le controle a l'oeil du gate HALAL.

Controle negatif obligatoire : la meme evaluation sur une fiche ecartee et
non publiee (256 cm beige) doit sortir "non publiee sur le canal Google".
Sinon le script refuse de conclure : un controle qui ne voit pas un defaut
connu ne prouve rien sur les autres.

Usage : python3 verif_flux_google_ads.py     (lecture seule)
"""
import sys

from google_ads_catalogue import FICHES
from shopify import gql

TEMOIN = "arbre-a-chat-sol-plafond-256-cm-beige"

Q_PUBLICATIONS = "{ publications(first: 50) { nodes { id name } } }"

Q_PRODUITS = """
query($q: String!, $pub: ID!) {
  products(first: 20, query: $q) { nodes {
    id handle status onlineStoreUrl
    publishedOnPublication(publicationId: $pub)
    featuredImage { url }
    variants(first: 5) { nodes { id price compareAtPrice } }
  } }
}"""


def publication_google(noeuds):
    """L'unique publication dont le nom contient « google ». Zero ou deux : refus."""
    trouvees = [n for n in noeuds if "google" in n["name"].lower()]
    if len(trouvees) != 1:
        raise SystemExit(f"publication Google introuvable ou ambigue : {[n['name'] for n in trouvees]}")
    return trouvees[0]["id"]


def evaluer(noeud, attendu):
    """Liste des ecarts d'une fiche ; liste vide = conforme."""
    if noeud is None:
        return ["fiche introuvable"]
    ecarts = []
    if noeud["status"] != "ACTIVE":
        ecarts.append(f"statut {noeud['status']}")
    if not noeud.get("onlineStoreUrl"):
        ecarts.append("absente de la boutique en ligne")
    if not noeud.get("publishedOnPublication"):
        ecarts.append("non publiee sur le canal Google")
    variantes = noeud["variants"]["nodes"]
    if len(variantes) != 1:
        ecarts.append(f"{len(variantes)} variantes au lieu de 1")
        return ecarts
    v = variantes[0]
    if attendu.get("variante") and not v["id"].endswith(f"/{attendu['variante']}"):
        ecarts.append(f"variante {v['id']} au lieu de {attendu['variante']}")
    if attendu.get("prix") is not None and abs(float(v["price"]) - attendu["prix"]) > 0.001:
        ecarts.append(f"prix {v['price']} au lieu de {attendu['prix']:.2f}")
    if v.get("compareAtPrice") and float(v["compareAtPrice"]) <= float(v["price"]):
        ecarts.append(f"prix barre {v['compareAtPrice']} inferieur ou egal au prix")
    return ecarts


def main():
    pub = publication_google(gql(Q_PUBLICATIONS)["data"]["publications"]["nodes"])
    handles = [f["handle"] for f in FICHES] + [TEMOIN]
    r = gql(Q_PRODUITS, {"q": " OR ".join(f"handle:{h}" for h in handles), "pub": pub})
    if r.get("errors"):
        raise SystemExit(f"API : {r['errors']}")
    par_handle = {n["handle"]: n for n in r["data"]["products"]["nodes"]}

    temoin = evaluer(par_handle.get(TEMOIN), {})
    if "non publiee sur le canal Google" not in temoin:
        print(f"CONTROLE NEGATIF EN ECHEC : {TEMOIN} -> {temoin}")
        print("Le controle ne voit pas un defaut connu : aucune conclusion.")
        return 2
    print(f"controle negatif ok : {TEMOIN} -> {temoin}")

    echecs = 0
    for f in FICHES:
        n = par_handle.get(f["handle"])
        ecarts = evaluer(n, f)
        image = ((n or {}).get("featuredImage") or {}).get("url", "AUCUNE")
        print(f"{'ok   ' if not ecarts else 'ECHEC'} {f['groupe']:7} {f['handle']}  {'; '.join(ecarts)}")
        print(f"      image : {image}")
        echecs += bool(ecarts)
    print(f"{echecs} fiche(s) en echec sur {len(FICHES)}")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
