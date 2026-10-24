#!/usr/bin/env python3
"""Publie la copy des fiches (puces cal.benefices, cartes cal.pourquoi) et RIEN d'autre (Raji, 24/10).

poser_fiche est exclu ici : il supprime les medias absents de f["photos"] (les carrousels maison)
et repose le statut DRAFT sur des fiches mises en ligne a la main.

  python3 outils/poser_copy.py            a blanc : resout les 105 pages et liste leurs puces
  python3 outils/poser_copy.py --ecrire   publie, puis relit statut, medias et puces
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI / "donnees"))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

LIRE = """query($h: String!) { productByIdentifier(identifier: {handle: $h}) { id status mediaCount { count }
  benefices: metafield(namespace: "cal", key: "benefices") { value }
  pourquoi: metafield(namespace: "cal", key: "pourquoi") { value } } }"""
ECRIRE = """mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { userErrors { field message } } }"""
LOT = 12  # 2 metachamps par page, metafieldsSet en accepte 25


def entrees(pid, f):
    return [{"ownerId": pid, "namespace": "cal", "key": "benefices", "type": "list.single_line_text_field",
             "value": json.dumps(f["benefices"], ensure_ascii=False)},
            {"ownerId": pid, "namespace": "cal", "key": "pourquoi", "type": "json",
             "value": json.dumps(f["pourquoi"], ensure_ascii=False)}]


def _lire(env, pages, transport):
    return {h: graphql(env, LIRE, {"h": h}, transport=transport)["data"]["productByIdentifier"] for h, _, _ in pages}


def poser_copy(env, pages=None, transport=None, ecrire=False):
    import fiches_couleurs as fc
    pages = pages if pages is not None else fc.pages_publiees()
    verifier_boutique(env, "016bth-kb.myshopify.com", transport=transport)
    avant = _lire(env, pages, transport)
    absents = [h for h, p in avant.items() if not p]
    if absents:
        raise SystemExit(f"handles introuvables, rien n'est ecrit : {absents}")
    if not ecrire:
        for h, _, f in pages:
            print(f"{h:<52} {avant[h]['status']:<7} {' · '.join(f['benefices'])}")
        print(f"{len(pages)} pages resolues, a blanc")
        return
    for i in range(0, len(pages), LOT):
        m = [e for h, _, f in pages[i:i + LOT] for e in entrees(avant[h]["id"], f)]
        rep = graphql(env, ECRIRE, {"m": m}, transport=transport)
        err = rep.get("errors") or ((rep.get("data") or {}).get("metafieldsSet") or {}).get("userErrors")
        if err or not rep.get("data"):
            raise SystemExit(f"lot {i // LOT + 1} ({pages[i][0]} et suivantes), lots precedents ecrits : {err}")
    apres = _lire(env, pages, transport)
    for h, _, f in pages:
        a, b = avant[h], apres[h]
        if (a["status"], a["mediaCount"]["count"]) != (b["status"], b["mediaCount"]["count"]):
            raise SystemExit(f"{h} : statut ou medias changes {a} -> {b}")
        if any(not b[k] or json.loads(b[k]["value"]) != f[k] for k in ("benefices", "pourquoi")):
            raise SystemExit(f"{h} : puces ou cartes relues differentes")
    print(f"{len(pages)} pages publiees, statuts et medias inchanges")


if __name__ == "__main__":
    poser_copy(charger_env("~/.shopify-calinuage.env"), ecrire="--ecrire" in sys.argv)
