"""Résume la page complète de chaque concurrent (pubs actives et coupées) depuis un brut multi-pages.

Usage : python -I pages.py <brut-pages.json> <sortie.json>
Le brut est un dict {nom: {ssr: [...], graphql: [...], meta: {...}}}, tri par impressions décroissantes.
"""
import io
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
dec = json.JSONDecoder()
JOUR = datetime.now(timezone.utc).strftime("%Y-%m-%d")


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


def jours(a, b):
    return (datetime.fromisoformat(b) - datetime.fromisoformat(a)).days + 1 if a and b else None


def main(src, dst):
    brut = json.load(open(src, encoding="utf-8"))
    out = {}
    for nom, d in brut.items():
        pubs, vus = [], set()
        for t in d["ssr"] + d["graphql"]:
            for it in collated(t):
                aid = str(it.get("ad_archive_id"))
                if aid in vus:
                    continue
                vus.add(aid)
                s = it.get("snapshot") or {}
                cards = s.get("cards") or []
                c0 = cards[0] if cards else {}
                pubs.append({
                    "rang": len(pubs) + 1, "id": aid, "actif": it.get("is_active"),
                    "debut": date(it.get("start_date")), "fin": date(it.get("end_date")),
                    "format": s.get("display_format"), "versions": it.get("collation_count"),
                    "titre": s.get("title") or c0.get("title"),
                    "lien": (s.get("link_url") or c0.get("link_url") or "").split("?")[0],
                    "texte": txt(s.get("body")) or txt(c0.get("body")) or "",
                    "pays": it.get("targeted_or_reached_countries"),
                })
        for p in pubs:
            p["duree_j"] = jours(p["debut"], p["fin"])
        act = [p for p in pubs if p["actif"]]
        ina = [p for p in pubs if not p["actif"]]
        liens = Counter(re.sub(r"^https?://(www\.)?", "", p["lien"]) for p in pubs if p["lien"])
        out[nom] = {"meta": d["meta"], "actives": len(act), "coupees": len(ina),
                    "diffusent_auj": sum(1 for p in act if p["fin"] == JOUR),
                    "plus_ancienne": min((p["debut"] for p in pubs if p["debut"]), default=None),
                    "liens": liens.most_common(6), "pubs": pubs}
        r = out[nom]
        print(f"\n## {nom} — {r['actives']} actives ({r['diffusent_auj']} diffusent auj.), {r['coupees']} coupées, "
              f"1re pub {r['plus_ancienne']}, compteur {d['meta'].get('count')}")
        print("   liens :", r["liens"][:4])
        print("   lancements par jour :", sorted(Counter(p["debut"] for p in pubs).items())[-12:])
        if ina:
            print("   coupées, durée de vie (j) :", sorted(p["duree_j"] for p in ina))
        for p in pubs[:8]:
            print(f"   r{p['rang']:<3} {'ACT' if p['actif'] else 'off'} {p['debut']}→{p['fin']} ({p['duree_j']} j) {p['format']:<8} "
                  f"{(p['titre'] or '')[:50]} | {p['texte'][:110].replace(chr(10), ' ')}")
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
