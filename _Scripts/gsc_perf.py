#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Performance Search Console : lignes par date, page, requete ou pays, et comparaison de deux fenetres.

Prerequis : ADC gcloud dont le compte figure sur la propriete, projet quota `rajiseo`
(header x-goog-user-project). Seules les proprietes visibles par ce compte repondent :
`sc-domain:calinuage.com` ne l'est pas, elle passe par le Chrome debug (voir gsc_indexer.py).

Usage :
    python3 _Scripts/gsc_perf.py sc-domain:chateliers.com --dim date --jours 28
    python3 _Scripts/gsc_perf.py sc-domain:chateliers.com --dim page --jours 7 --compare 7
    python3 _Scripts/gsc_perf.py sc-domain:chateliers.com --dim query --jours 7 --limite 40
    python3 _Scripts/gsc_perf.py ... --json sortie.json

GSC ne rend rien pour les 2 derniers jours : la fenetre s'arrete a J-2.
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
import urllib.request

API = "https://searchconsole.googleapis.com/webmasters/v3/sites/{}/searchAnalytics/query"


def token():
    t = subprocess.run(["gcloud", "auth", "application-default", "print-access-token"],
                       capture_output=True, text=True).stdout.strip()
    if not t:
        raise SystemExit("ADC absent : gcloud auth application-default login")
    return t


def interroger(site, debut, fin, dims, limite, tok, etat="final"):
    corps = {"startDate": debut, "endDate": fin, "dimensions": dims,
             "rowLimit": limite, "dataState": etat}
    r = urllib.request.Request(API.format(urllib.parse.quote(site, safe="")),
                               data=json.dumps(corps).encode(),
                               headers={"Authorization": f"Bearer {tok}",
                                        "x-goog-user-project": "rajiseo",
                                        "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r)).get("rows", [])


def total(rows):
    return (sum(r["impressions"] for r in rows), sum(r["clicks"] for r in rows))


def main():
    import urllib.parse
    globals()["urllib"].parse = urllib.parse
    ap = argparse.ArgumentParser()
    ap.add_argument("site")
    ap.add_argument("--dim", default="date",
                    choices=["date", "page", "query", "country", "device", "page,query"])
    ap.add_argument("--jours", type=int, default=28)
    ap.add_argument("--compare", type=int, default=0, help="compare avec les N jours precedents")
    ap.add_argument("--limite", type=int, default=200)
    ap.add_argument("--json")
    ap.add_argument("--fin", help="dernier jour de la fenetre, AAAA-MM-JJ")
    ap.add_argument("--etat", default="final", choices=["final", "all"],
                    help="all inclut les 2 derniers jours, non finalises")
    a = ap.parse_args()
    tok = token()
    fin = dt.date.fromisoformat(a.fin) if a.fin else dt.date.today() - (dt.timedelta(days=0) if a.etat == "all" else dt.timedelta(days=2))
    debut = fin - dt.timedelta(days=a.jours - 1)
    dims = a.dim.split(",")
    rows = interroger(a.site, str(debut), str(fin), dims, a.limite, tok, a.etat)
    imp, clics = total(rows)
    print(f"{a.site} | {debut} au {fin} | {len(rows)} lignes | {imp} impressions, {clics} clics")
    if not a.compare:
        for r in sorted(rows, key=lambda r: -r["impressions"])[:a.limite]:
            cle = " · ".join(r["keys"])
            print(f"  {r['impressions']:6.0f} imp {r['clicks']:4.0f} clics "
                  f"pos {r['position']:5.1f}  {cle[:90]}")
    else:
        fin2 = debut - dt.timedelta(days=1)
        debut2 = fin2 - dt.timedelta(days=a.compare - 1)
        avant = interroger(a.site, str(debut2), str(fin2), dims, a.limite, tok, a.etat)
        imp2, clics2 = total(avant)
        print(f"{'':10}| {debut2} au {fin2} | {len(avant)} lignes | {imp2} impressions, {clics2} clics")
        print(f"{'':10}| ecart : {imp - imp2:+d} impressions, {clics - clics2:+d} clics")
        a_avant = {" · ".join(r["keys"]): r for r in avant}
        a_apres = {" · ".join(r["keys"]): r for r in rows}
        lignes = []
        for k in set(a_avant) | set(a_apres):
            i1 = a_avant.get(k, {}).get("impressions", 0)
            i2 = a_apres.get(k, {}).get("impressions", 0)
            r = a_apres.get(k) or a_avant.get(k) or {}
            lignes.append((i2 - i1, i1, i2, r.get("position", 0), k))
        for d, i1, i2, pos, k in sorted(lignes, key=lambda x: -abs(x[0]))[:a.limite]:
            print(f"  {d:+6.0f} imp  ({i1:4.0f} -> {i2:4.0f})  pos {pos:5.1f}  {k[:85]}")
    if a.json:
        json.dump(rows, open(a.json, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    import urllib.parse
    main()
