#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harnais du moteur d'offres.

Deux modes, parce que les deux mensonges possibles ne vivent pas au meme
endroit.

  --api   compare la date annoncee (metachamp offre.courante) a la date de
          fin de la remise Shopify reelle. C'est le controle qui empeche le
          minuteur de mentir, et il ne demande aucune page servie.

  <url>   controle une page reellement servie : minuteur, etiquettes, et
          surtout le TEXTE du bandeau. Un bandeau qui garde le texte de l'offre
          apres l'echeance ment tout autant qu'un decompte qui tourne encore,
          et il le fait en silence puisque le decompte, lui, a disparu.

Usage : python3 verif_offres.py --api
        python3 verif_offres.py https://chateliers.com/products/le-massif
"""
import datetime as dt
import json
import re
import sys
import urllib.request

sys.path.insert(0, ".")


def offre_en_base():
    from shopify import gql

    m = gql('{shop{metafield(namespace:"offre",key:"courante"){value type}}}')
    return (m["data"]["shop"] or {}).get("metafield")


def remises_en_base():
    from shopify import gql

    r = gql("{discountNodes(first:50){nodes{discount{"
            "... on DiscountAutomaticBxgy{title status endsAt}"
            "... on DiscountAutomaticBasic{title status endsAt}}}}}")
    return [n["discount"] for n in r["data"]["discountNodes"]["nodes"] if n["discount"]]


def controles_api():
    meta = offre_en_base()
    remises = remises_en_base()
    if meta is None:
        yield "aucune offre annoncee, donc rien a contredire", True
        yield "aucune remise ne porte d'echeance orpheline", all(
            d.get("endsAt") is None for d in remises
        )
        return
    try:
        val = json.loads(meta["value"]) if meta["type"] in ("json", "json_string") else None
    except (ValueError, TypeError):
        val = None
    if not val or not val.get("fin"):
        yield "le metachamp porte une date de fin", False
        return
    fin_annoncee = val["fin"]
    yield "la date annoncee porte un decalage horaire", bool(
        re.search(r"[+-]\d{2}:\d{2}$", fin_annoncee)
    )
    # Shopify normalise les dates en UTC : la remise rend 21:59:00Z la ou le
    # metachamp porte 23:59:00+02:00. Comparer les chaines ferait echouer un
    # controle sur deux ecritures du MEME instant.
    fin = dt.datetime.fromisoformat(fin_annoncee)
    instants = []
    for d in remises:
        e = d.get("endsAt")
        if e:
            instants.append(dt.datetime.fromisoformat(e.replace("Z", "+00:00")))
    yield "au moins une remise porte cette echeance", any(
        abs((i - fin).total_seconds()) < 60 for i in instants
    )
    maintenant = dt.datetime.now(fin.tzinfo)
    yield "l'echeance annoncee n'est pas deja passee", fin > maintenant


def controles_page(html, meta):
    minuteurs = re.findall(r'data-ch-fin="([^"]+)"', html)
    bandeaux = re.findall(r'class="ch-bandeau-msg"[^>]*>([^<]{3,80})', html)
    if meta is None:
        yield "metachamp absent, aucun minuteur rendu", len(minuteurs) == 0
        yield "metachamp absent, le bandeau garde ses deux messages fixes", len(bandeaux) == 2
        return
    val = json.loads(meta["value"])
    fin = dt.datetime.fromisoformat(val["fin"])
    passee = fin <= dt.datetime.now(fin.tzinfo)
    if passee:
        yield "echeance passee, aucun minuteur rendu", len(minuteurs) == 0
        yield "echeance passee, le texte de l'offre a disparu du bandeau", not any(
            val.get("bandeau", "\0")[:24] in b for b in bandeaux
        )
        yield "echeance passee, aucune pastille d'offre", val.get("badge", "\0") not in html
    else:
        yield "un minuteur au moins est rendu", len(minuteurs) >= 1
        yield "toutes les dates rendues sont la meme", len(set(minuteurs)) <= 1
        yield "la date rendue est celle du metachamp", all(
            m[:16] == val["fin"][:16] for m in minuteurs
        )
        yield "le texte de l'offre est dans le bandeau", any(
            val.get("bandeau", "\0")[:24] in b for b in bandeaux
        )


def page(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        if r.status != 200:
            raise SystemExit(f"HTTP {r.status} sur {url}, lire le code avant de conclure")
        html = r.read().decode("utf-8", "replace")
    if len(html) < 20000:
        raise SystemExit(
            f"{len(html)} octets seulement : page de verification ou throttle, pas un rendu. "
            "Ne rien conclure de ce contenu."
        )
    return html


if __name__ == "__main__":
    if not sys.argv[1:]:
        raise SystemExit(__doc__)
    if sys.argv[1] == "--api":
        resultats = list(controles_api())
    else:
        resultats = list(controles_page(page(sys.argv[1]), offre_en_base()))
    ko = 0
    for nom, ok in resultats:
        print(f"  {'OK ' if ok else 'KO '} {nom}")
        ko += 0 if ok else 1
    print("tout vert" if ko == 0 else f"{ko} controles en echec")
    raise SystemExit(1 if ko else 0)
