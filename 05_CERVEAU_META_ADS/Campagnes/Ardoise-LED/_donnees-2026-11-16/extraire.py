"""Extrait les pubs (collated_results) d'un dump brut de la Bibliotheque Meta.

Usage : python -I extraire.py <dump.json> <sortie.json>
"""
import json
import sys
from datetime import datetime, timezone

dec = json.JSONDecoder()


def blobs(dump_path):
    raw = open(dump_path, encoding="utf-8").read()
    data = json.loads(raw)
    if isinstance(data, str):
        data = json.loads(data)
    for t in data.get("ssr", []):
        yield t
    for t in data.get("graphql", []):
        yield t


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
        for item in arr:
            yield item
        i = end


def date(ts):
    if not ts:
        return None
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d")


def txt(v):
    if isinstance(v, dict):
        return v.get("text") or v.get("markup", {}).get("__html")
    return v


def carte(c):
    return {
        "body": txt(c.get("body")),
        "title": c.get("title"),
        "link_description": c.get("link_description"),
        "caption": c.get("caption"),
        "cta_text": c.get("cta_text"),
        "link_url": c.get("link_url"),
        "image": c.get("original_image_url") or c.get("resized_image_url"),
        "video_hd": c.get("video_hd_url"),
        "video_sd": c.get("video_sd_url"),
        "video_preview": c.get("video_preview_image_url"),
    }


def main(src, dst):
    pubs = {}
    ordre = []
    for t in blobs(src):
        for it in collated(t):
            aid = str(it.get("ad_archive_id"))
            if aid in pubs:
                continue
            s = it.get("snapshot") or {}
            pubs[aid] = {
                "rang": len(ordre) + 1,
                "ad_archive_id": aid,
                "collation_id": it.get("collation_id"),
                "collation_count": it.get("collation_count"),
                "debut": date(it.get("start_date")),
                "fin": date(it.get("end_date")),
                "actif": it.get("is_active"),
                "plateformes": it.get("publisher_platform"),
                "page": s.get("page_name"),
                "format": s.get("display_format"),
                "body": txt(s.get("body")),
                "title": s.get("title"),
                "link_description": s.get("link_description"),
                "caption": s.get("caption"),
                "cta_text": s.get("cta_text"),
                "cta_type": s.get("cta_type"),
                "link_url": s.get("link_url"),
                "images": [i.get("original_image_url") or i.get("resized_image_url") for i in (s.get("images") or [])],
                "videos": [
                    {"hd": v.get("video_hd_url"), "sd": v.get("video_sd_url"), "apercu": v.get("video_preview_image_url")}
                    for v in (s.get("videos") or [])
                ],
                "cartes": [carte(c) for c in (s.get("cards") or [])],
                "extra_texts": [txt(x) for x in (s.get("extra_texts") or [])],
                "extra_links": s.get("extra_links"),
                "extra_images": s.get("extra_images"),
                "extra_videos": s.get("extra_videos"),
                "cles_snapshot": sorted(s.keys()),
                "cles_item": sorted(it.keys()),
            }
            ordre.append(aid)
    out = [pubs[a] for a in ordre]
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "pubs")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
