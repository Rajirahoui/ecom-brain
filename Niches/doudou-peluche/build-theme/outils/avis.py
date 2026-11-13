#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Avis fournisseur sur les fiches Calinuage, sur le modele de Chateliers.

Les fonctions qui lisent l'API d'avis du fournisseur, fusionnent les pages et
apparient une photo a chaque carte sont celles de Chateliers, deja eprouvees
(`Niches/arbre-a-chat/build-theme/avis_source.py`, `avis_collecte.py`,
`avis_metachamps.py`). Seul ce qui touche la boutique Calinuage vit ici.

Trois etapes, chacune ecrit un fichier date dans `build-theme/avis/` :

  releve   une mesure par ANNONCE fournisseur, pas par fiche : quatorze fiches
           kawaii partagent une seule annonce, la relever quatorze fois ne
           donnerait que quatorze copies.
  (selection et revue photo : a la main, dans selection-<date>.json et
           photos/retenues.json. Un tri automatique ne sait pas juger le sens
           d'une phrase ni voir une personne sur une photo.)
  poser    ecrit cal.note, cal.avis_n et cal.avis sur chaque fiche ACTIVE dont
           l'annonce a au moins une note.

Usage : python3 outils/avis.py releve [--pages 6]
        python3 outils/avis.py poser            essai a blanc
        python3 outils/avis.py poser --ecrire
"""
import json
import sys
import time
from datetime import date
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
CHATELIERS = ICI.parents[1] / "arbre-a-chat" / "build-theme"
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(CHATELIERS))
from avis_source import avis_utiles, statistiques  # noqa: E402
from avis_collecte import interroger, fusionner  # noqa: E402
from avis_metachamps import apparier  # noqa: E402
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

AVIS = ICI / "avis"
MAX_AVIS = 6
ENV = "~/.shopify-calinuage.env"


def refs():
    f = sorted(AVIS.glob("refs-*.json"))[-1]
    return json.loads(f.read_text())["fiches"]


def releve(pages_max):
    par_ref = {}
    for h, r in refs().items():
        par_ref.setdefault(r, []).append(h)
    annonces = {}
    for ref, fiches in sorted(par_ref.items()):
        time.sleep(0.8)
        rep = interroger(ref)
        st = statistiques(rep)
        lots = [avis_utiles(rep)]
        for p in range(2, pages_max + 1):
            if st["notes"] == 0:
                break
            time.sleep(0.8)
            try:
                lot = avis_utiles(interroger(ref, p))
            except Exception as e:  # noqa: BLE001
                print(f"  {ref} page {p} : {e!r}, on s'arrete la")
                break
            if not lot:
                break
            lots.append(lot)
        annonces[ref] = {**st, "fiches": sorted(fiches), "avis": fusionner(lots)}
        print(f"  {ref} : {st['note']} sur {st['notes']} notes, "
              f"{len(annonces[ref]['avis'])} avis 4-5 etoiles, {len(fiches)} fiche(s)")
    sortie = AVIS / f"releve-{date.today().isoformat()}.json"
    sortie.write_text(json.dumps({"releve_le": date.today().isoformat(),
                                  "annonces": annonces}, ensure_ascii=False, indent=1))
    print(f"ecrit : {sortie}")


def derniere_selection():
    """La selection la plus recente et LE releve qu'elle cite (index stables)."""
    f = sorted(AVIS.glob("selection-*.json"))[-1]
    jour = f.stem.split("selection-")[1]
    return (json.loads(f.read_text()),
            json.loads((AVIS / f"releve-{jour}.json").read_text()))


def charges(selection, releve_, urls):
    """{handle: charge du metachamp cal.avis}. Pur, donc eprouvable sans reseau.

    Les fiches soeurs d'une annonce affichent les memes avis (il n'en existe pas
    d'autres) ; l'ordre des cartes tourne d'une fiche a l'autre pour que les
    pages ne soient pas des copies.
    """
    out = {}
    for ref, a in releve_["annonces"].items():
        cartes = selection.get(ref, [])[:MAX_AVIS]
        if a["notes"] == 0 or not cartes:
            continue
        pool = a["avis"]
        for c in cartes:
            if pool[c["index"]]["texte"] != c["texte"]:
                raise SystemExit(f"ARRET : {ref} index {c['index']}, selection et releve divergent.")
        for i, handle in enumerate(a["fiches"]):
            d = i % len(cartes)
            tour = cartes[d:] + cartes[:d]
            photos = apparier(urls.get(ref, {}), [pool[c["index"]] for c in tour])
            out[handle] = {
                "note": a["note"], "notes": a["notes"],
                "charge": {
                    "releve_le": releve_["releve_le"], "ecrits": a["ecrits"],
                    "ventilation": a["ventilation"],
                    "avis": [{k: pool[c["index"]][k] for k in ("texte", "pays", "date", "etoiles", "traduit")}
                             | {"photo": p} for c, p in zip(tour, photos)],
                },
            }
    return out


def agregat(releve_, affichees):
    """Note de la boutique pour l'accueil : moyenne ponderee par le nombre de notes,
    UNE fois par annonce (quatorze fiches kawaii ne comptent pas quatorze fois), et
    seulement sur les annonces dont au moins une fiche affiche ses avis."""
    tenues = [a for a in releve_["annonces"].values()
              if a["notes"] and affichees & set(a["fiches"])]
    n = sum(a["notes"] for a in tenues)
    return {"note": round(sum(a["note"] * a["notes"] for a in tenues) / n, 1), "n": n,
            "annonces": len(tenues), "releve_le": releve_["releve_le"]}


M_SET = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""


def poser(ecrire):
    env = charger_env(ENV)
    verifier_boutique(env, "016bth-kb.myshopify.com")
    selection, rel = derniere_selection()
    f_urls = AVIS / "photos" / "urls.json"
    urls = json.loads(f_urls.read_text()) if f_urls.exists() else {}
    a_poser = charges(selection, rel, urls)
    noeuds = graphql(env, '{ products(first:250, query:"status:active"){nodes{ id handle }}}')
    ids = {n["handle"]: n["id"] for n in noeuds["data"]["products"]["nodes"]}
    lot = []
    for h, x in sorted(a_poser.items()):
        if h not in ids:
            print(f"  {h} : pas ACTIVE, ignoree")
            continue
        print(f"  {h} : {x['note']} sur {x['notes']}, {len(x['charge']['avis'])} avis, "
              f"{sum(1 for c in x['charge']['avis'] if c['photo'])} photo(s)")
        lot += [
            {"ownerId": ids[h], "namespace": "cal", "key": "note",
             "type": "number_decimal", "value": str(x["note"])},
            {"ownerId": ids[h], "namespace": "cal", "key": "avis_n",
             "type": "number_integer", "value": str(x["notes"])},
            {"ownerId": ids[h], "namespace": "cal", "key": "avis",
             "type": "json", "value": json.dumps(x["charge"], ensure_ascii=False)},
        ]
    ag = agregat(rel, {h for h in a_poser if h in ids})
    print(f"\n{len(lot) // 3} fiche(s), {len(lot)} metachamp(s)")
    print(f"accueil : {ag['note']}/5 sur {ag['n']} notes, {ag['annonces']} annonces")
    if not ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return
    for i in range(0, len(lot), 25):
        r = graphql(env, M_SET, {"m": lot[i:i + 25]})
        if r["data"]["metafieldsSet"]["userErrors"]:
            raise SystemExit(f"ARRET : {r['data']['metafieldsSet']['userErrors']}")
    shop = graphql(env, "{ shop { id } }")["data"]["shop"]["id"]
    r = graphql(env, M_SET, {"m": [{"ownerId": shop, "namespace": "cal", "key": "avis_agregat",
                                     "type": "json", "value": json.dumps(ag)}]})
    if r["data"]["metafieldsSet"]["userErrors"]:
        raise SystemExit(f"ARRET : {r['data']['metafieldsSet']['userErrors']}")
    print("Ecrit.")


if __name__ == "__main__":
    if sys.argv[1:2] == ["releve"]:
        releve(int(sys.argv[sys.argv.index("--pages") + 1]) if "--pages" in sys.argv else 6)
    elif sys.argv[1:2] == ["poser"]:
        poser("--ecrire" in sys.argv)
    else:
        print(__doc__)
