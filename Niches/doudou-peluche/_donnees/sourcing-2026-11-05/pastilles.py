#!/usr/bin/env python3
"""Telecharge les pastilles de coloris d'une fiche et en fait une planche numerotee.

Pourquoi : la fiche 1005013194135629 porte 30 coloris sans libelle, seulement des
vignettes. Savoir combien de renards et de lapins elle contient decide si une seule
fiche remplit trois collections. La planche sert aussi au gate HALAL (lecture a l'oeil).
"""
import glob, io, json, re, sys, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw

ICI = Path(__file__).parent
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/140.0 Safari/537.36"}
COTE, COLS = 200, 6


def urls(pid):
    d = json.load(open(sorted(glob.glob(str(ICI / "fiches-*.json")))[-1]))
    vus, out = set(), []
    for o in d[pid]["options"]:
        u = o.get("image")
        if not u or u in vus:
            continue
        vus.add(u)
        out.append(re.sub(r"_\d+x\d+", "_640x640", u))
    return out


def planche(pid):
    us = urls(pid)
    print(len(us), "pastilles uniques")
    dossier = ICI / "pastilles" / pid
    dossier.mkdir(parents=True, exist_ok=True)
    vignettes = []
    for i, u in enumerate(us):
        f = dossier / f"{i:02d}.png"
        if not f.exists():
            try:
                f.write_bytes(urllib.request.urlopen(
                    urllib.request.Request(u, headers=UA), timeout=30).read())
            except Exception as e:
                print(" echec", i, e)
                continue
        try:
            im = Image.open(f).convert("RGB")
        except Exception as e:
            print(" illisible", i, e)
            continue
        # jamais agrandir : une pastille de 220 px reste a sa taille (sips -Z gonflait)
        im.thumbnail((COTE, COTE))
        vignettes.append((i, im))
    lignes = (len(vignettes) + COLS - 1) // COLS
    out = Image.new("RGB", (COLS * COTE, lignes * (COTE + 18)), "white")
    d = ImageDraw.Draw(out)
    for n, (i, im) in enumerate(vignettes):
        x, y = (n % COLS) * COTE, (n // COLS) * (COTE + 18)
        out.paste(im, (x + (COTE - im.width) // 2, y + 18))
        d.text((x + 4, y + 3), f"{i:02d}", fill="black")
    p = ICI / f"planche-{pid}.png"
    out.save(p)
    print("planche :", p, out.size)


if __name__ == "__main__":
    for pid in sys.argv[1:]:
        planche(pid)
