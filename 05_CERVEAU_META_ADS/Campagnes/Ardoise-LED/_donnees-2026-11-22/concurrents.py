"""Regroupe par annonceur les pubs d'une recherche par mots-clés de la Bibliothèque Meta.

Usage : python -I concurrents.py <brut-mots-cles.json> <sortie.json>
Le brut est un dict {requête: {ssr: [...], graphql: [...], meta: {...}}}.
"""
import io
import json
import re
import sys
from datetime import datetime, timezone

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
dec = json.JSONDecoder()
JOUR = datetime.now(timezone.utc).strftime("%Y-%m-%d")  # « fin » = dernier jour de diffusion
PRODUIT = re.compile(r"ardoise|tableau|tablette|dessin|lumin|led\b|magic sketch|sketch", re.I)


def collated(text):
    key = '"collated_results":'
    i = 0
    while True:
        j = text.find(key, i)
        if j < 0:
            return
        k = j + len(key)
        try:
            arr, end = dec.raw_decode(text, k)
        except json.JSONDecodeError:
            i = k
            continue
        yield from arr
        i = end


def date(ts):
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d") if ts else None


def txt(v):
    return v.get("text") if isinstance(v, dict) else v


def main(src, dst):
    brut = json.load(open(src, encoding="utf-8"))
    pages = {}
    for q, d in brut.items():
        vus = set()
        for t in d["ssr"] + d["graphql"]:
            for it in collated(t):
                aid = str(it.get("ad_archive_id"))
                if aid in vus:
                    continue
                vus.add(aid)
                s = it.get("snapshot") or {}
                cards = s.get("cards") or []
                body = txt(s.get("body")) or (cards and txt(cards[0].get("body"))) or ""
                title = s.get("title") or (cards and cards[0].get("title")) or ""
                lien = s.get("link_url") or (cards and cards[0].get("link_url")) or ""
                pid = str(it.get("page_id") or s.get("page_id"))
                p = pages.setdefault(pid, {"page_id": pid, "page": s.get("page_name"), "requetes": {}, "pubs": {}})
                p["requetes"][q] = p["requetes"].get(q, 0) + 1
                p["pubs"][aid] = {
                    "debut": date(it.get("start_date")), "fin": date(it.get("end_date")),
                    "format": s.get("display_format"), "titre": title, "lien": lien,
                    "pertinent": bool(PRODUIT.search((body or "") + " " + (title or ""))),
                    "texte": (body or "")[:400],
                }
        print(q, d["meta"].get("count"), "résultats annoncés,", len(vus), "lues")
    out = []
    for p in pages.values():
        L = list(p["pubs"].values())
        pert = [x for x in L if x["pertinent"]]
        doms = {}
        for x in L:
            dm = re.sub(r"^https?://(www\.|m\.)?", "", x["lien"] or "").split("/")[0].lower()
            if dm:
                doms[dm] = doms.get(dm, 0) + 1
        out.append({
            "page": p["page"], "page_id": p["page_id"], "pubs_lues": len(L), "pertinentes": len(pert),
            "plus_ancienne": min((x["debut"] for x in L if x["debut"]), default=None),
            "plus_recente": max((x["debut"] for x in L if x["debut"]), default=None),
            "diffusent_auj": sum(1 for x in L if x["fin"] == JOUR),
            "domaines": sorted(doms.items(), key=lambda kv: -kv[1])[:3],
            "requetes": p["requetes"], "pubs": p["pubs"],
        })
    out.sort(key=lambda x: -x["pertinentes"])
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for x in out[:40]:
        if x["pertinentes"]:
            print(f"{x['pertinentes']:>3}/{x['pubs_lues']:<3} {x['plus_ancienne']}→{x['plus_recente']} {x['page'][:28]:<28} {x['domaines'][:2]}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
