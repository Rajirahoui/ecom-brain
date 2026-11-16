"""Telecharge l'apercu de chaque pub et monte des planches numerotees par rang.

Usage : python -I planches.py <pubs.json> <dossier_vignettes> <dossier_planches>
"""
import json
import os
import sys
import time
import urllib.request

from PIL import Image, ImageDraw, ImageFont


def apercu(p):
    if p["videos"] and p["videos"][0].get("apercu"):
        return p["videos"][0]["apercu"]
    if p["images"]:
        return p["images"][0]
    for c in p["cartes"]:
        if c.get("video_preview"):
            return c["video_preview"]
        if c.get("image"):
            return c["image"]
    return None


def main(src, vdir, pdir):
    pubs = json.load(open(src, encoding="utf-8"))
    os.makedirs(vdir, exist_ok=True)
    os.makedirs(pdir, exist_ok=True)
    fichiers = []
    for p in pubs:
        url = apercu(p)
        f = os.path.join(vdir, f"{p['rang']:02d}-{p['ad_archive_id']}.jpg")
        if url and not os.path.exists(f):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                data = urllib.request.urlopen(req, timeout=30).read()
                open(f, "wb").write(data)
            except Exception as e:
                print("echec", p["rang"], e)
            time.sleep(0.4)
        fichiers.append((p, f if os.path.exists(f) else None))

    w, h, cols, par = 300, 380, 6, 24
    try:
        font = ImageFont.truetype("arialbd.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    for k in range(0, len(fichiers), par):
        lot = fichiers[k:k + par]
        rows = (len(lot) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * w, rows * h), "white")
        d = ImageDraw.Draw(sheet)
        for i, (p, f) in enumerate(lot):
            x, y = (i % cols) * w, (i // cols) * h
            if f:
                try:
                    im = Image.open(f).convert("RGB")
                    im.thumbnail((w - 10, h - 40))
                    sheet.paste(im, (x + 5, y + 36))
                except Exception:
                    pass
            fmt = {"VIDEO": "V", "IMAGE": "I", "DCO": "D"}.get(p["format"], "?")
            d.rectangle([x, y, x + w, y + 34], fill="black")
            d.text((x + 6, y + 5), f"#{p['rang']} {fmt} {p['debut'][5:]}", fill="yellow", font=font)
        out = os.path.join(pdir, f"planche-{k // par + 1}.jpg")
        sheet.save(out, quality=82)
        print(out)


if __name__ == "__main__":
    main(*sys.argv[1:4])
