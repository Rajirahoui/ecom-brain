#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chaque palier pack est-il facture au prix que la fiche annonce ? (2026-09-17)

Le bloc formules affiche un prix de pack calcule (`fiche.paliers`), mais c'est
Shopify qui facture, via les quatre remises automatiques CH-REMISE-*. Les deux
peuvent diverger sans prevenir : le 13/09, une cinquieme regle « jouet offert »
partageait ses produits declencheurs avec les quatre regles de famille, et
Shopify ne consomme une ligne que pour UNE regle -- le jouet repartait facture.
Ce controle rejoue donc un VRAI panier par palier pack et compare au centime.

Usage : python3 verif_panier_formules.py
Sortie : une ligne par palier, code 1 si au moins un ecart.
"""
import subprocess
import tempfile
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BASE = "https://chateliers.com"
LIRE = """{ products(first:250){nodes{ handle status
  metafield(namespace:"fiche", key:"paliers"){ value }
  variants(first:50){nodes{ id title }} }}}"""


UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
POT = Path(tempfile.gettempdir()) / "chateliers-panier-cookies.txt"


def curl(url, corps=None, essais=8):
    """curl, pas urllib : la protection du storefront rend 429 a urllib alors
    qu'elle sert curl en 200 a la meme seconde depuis la meme adresse (constate
    le 17/09). Elle ne filtre donc pas que l'IP. Reprise sur 429, attente
    doublee puis plafonnee."""
    base = ["curl", "-s", "-A", UA, "-b", str(POT), "-c", str(POT),
            "-w", "\n%{http_code}"]
    if corps is not None:
        base += ["-H", "Content-Type: application/json", "-d", corps]
    attente = 5
    for n in range(essais):
        sortie = subprocess.run(base + [url], capture_output=True, text=True).stdout
        corps_rep, _, code = sortie.rpartition("\n")
        if code == "200":
            return json.loads(corps_rep) if corps_rep.strip().startswith(("{", "[")) else {}
        if code != "429" or n == essais - 1:
            raise SystemExit(f"ARRET : {url} rend HTTP {code}")
        print(f"    429 sur {url.rsplit('/', 1)[-1]}, attente de {attente} s", flush=True)
        time.sleep(attente)
        attente = min(attente * 2, 180)


def ouvreur():
    POT.unlink(missing_ok=True)
    curl(f"{BASE}/")
    return None


def panier(o, lignes):
    curl(f"{BASE}/cart/clear.js", "{}")
    time.sleep(1)
    corps = json.dumps({"items": [{"id": int(i), "quantity": 1} for i in lignes]})
    curl(f"{BASE}/cart/add.js", corps)
    time.sleep(1)
    return curl(f"{BASE}/cart.js")


def main():
    d = gql(LIRE)["data"]["products"]["nodes"]
    par_handle = {n["handle"]: n for n in d}
    # Le panier feuille + souris est le SEUL du catalogue ou deux articles sont
    # remisables a la fois : c'est celui dont le prix ne se deduit pas de la
    # declaration des regles. On le mesure en premier, pour qu'un retour du
    # throttle ne prive pas du resultat qui compte.
    PRIORITAIRES = ["griffoir-mural-sisal-forme-souris", "griffoir-mural-sisal-forme-feuille"]
    d = sorted(d, key=lambda n: PRIORITAIRES.index(n["handle"]) if n["handle"] in PRIORITAIRES else 99)
    o = ouvreur()
    echecs = []
    vus = 0
    for n in d:
        if n["status"] != "ACTIVE" or not n["metafield"]:
            continue
        for pal in json.loads(n["metafield"]["value"]):
            if pal.get("cle") == "seul":
                continue
            lignes = []
            manque = False
            for c in pal["composants"]:
                p = par_handle.get(c["handle"])
                if not p:
                    manque = True
                    break
                vs = p["variants"]["nodes"]
                v = next((x for x in vs if x["title"] == c.get("variante")), vs[0])
                lignes.append(v["id"].split("/")[-1])
            if manque:
                echecs.append(f"{n['handle']}/{pal['cle']} : composant inconnu")
                continue
            time.sleep(3)
            c = panier(o, lignes)
            total = c["total_price"] / 100
            attendu = float(pal["prix"])
            vus += 1
            regles = sorted({r["title"] for it in c["items"] for r in it["discounts"]})
            ok = abs(total - attendu) < 0.01
            print(f"  {'ok   ' if ok else 'ECHEC'} {n['handle']}/{pal['cle']} : "
                  f"panier {total:.2f} = annonce {attendu:.2f}  {regles}")
            if not ok:
                echecs.append(f"{n['handle']}/{pal['cle']} : {total:.2f} contre {attendu:.2f}")
    print(f"\n{vus} palier(s) pack eprouve(s), {len(echecs)} ecart(s)")
    for e in echecs:
        print("  " + e)
    return 1 if echecs else 0


sys.exit(main())
