#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Photos d'acheteurs des avis Calinuage, par ANNONCE fournisseur.

Reprend la chaine Chateliers (`Niches/arbre-a-chat/build-theme/avis_photos.py`
et `avis_televerser.py`), qui ne s'importent pas (elles finissent par
sys.exit(main())). Trois etapes :

  telecharger  photos du dernier releve, MAX_PAR_ANNONCE par annonce, nom = sha1 de l'URL
               (une decision de tri ne glisse jamais sur une autre photo) ;
  planche      une planche par annonce, le PACKSHOT de la fiche en tuile 0 :
               la revue compare a l'article, pas seulement au cadre ;
  (revue a l'oeil : photos/retenues.json, {ref: [fichier.jpg, ...]}. Aucune
               personne, l'article de l'annonce, rien d'autre. Ne s'automatise pas.)
  televerser   fichiers Shopify prefixes `cl-avis-`, ecrit photos/urls.json
               {ref: {fichier.jpg: url}} que `avis.py poser` lit.

Usage : python3 outils/avis_photos.py telecharger | planche | televerser [--ecrire]
"""
import hashlib
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

AVIS = ICI / "avis"
PHOTOS = AVIS / "photos"
RETENUES = PHOTOS / "retenues.json"
URLS = PHOTOS / "urls.json"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
PLAFOND, QUALITE, MAX_PAR_ANNONCE = 1000, 82, 10
ENV = "~/.shopify-calinuage.env"


def cle(url):
    return hashlib.sha1(url.encode()).hexdigest()[:10] + ".jpg"


def releve():
    return json.loads(sorted(AVIS.glob("releve-*.json"))[-1].read_text())


def mesurer(f):
    r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(f)], capture_output=True, text=True)
    d = {l.split(":")[0].strip(): int(l.split()[-1]) for l in r.stdout.splitlines() if "pixel" in l}
    return d.get("pixelWidth", 0), d.get("pixelHeight", 0)


def charger(url, cible):
    """Original du fournisseur, reduit seulement s'il depasse PLAFOND (sips -Z agrandit les petites)."""
    cible.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read())
    if max(mesurer(cible)) > PLAFOND:
        subprocess.run(["sips", "-Z", str(PLAFOND), "-s", "format", "jpeg", "-s", "formatOptions", str(QUALITE),
                        str(cible), "--out", str(cible)], capture_output=True)


def telecharger():
    sel = json.loads(sorted(AVIS.glob("selection-*.json"))[-1].read_text())
    for ref, a in releve()["annonces"].items():
        if ref not in sel:
            continue
        d = PHOTOS / ref
        d.mkdir(parents=True, exist_ok=True)
        # les auteurs des avis affiches d'abord : leur photo coiffera leur propre carte
        ordre = [a["avis"][c["index"]] for c in sel[ref]] + a["avis"]
        urls = list(dict.fromkeys(u for x in ordre for u in x.get("photos", [])))[:MAX_PAR_ANNONCE]
        for u in urls:
            if not (d / cle(u)).exists():
                try:
                    charger(u, d / cle(u))
                except Exception as e:  # noqa: BLE001
                    print(f"  {ref} {u} : {e!r}")
                    (d / cle(u)).unlink(missing_ok=True)
        print(f"  {ref} : {len(list(d.glob('*.jpg')))} photo(s)")


def planche():
    from PIL import Image, ImageDraw
    env = charger_env(ENV)
    T, COL, M = 260, 4, 6
    for ref, a in releve()["annonces"].items():
        d = PHOTOS / ref
        fichiers = sorted(d.glob("*.jpg")) if d.exists() else []
        if not fichiers:
            continue
        h = a["fiches"][0]
        p = graphql(env, '{ productByHandle(handle:"%s"){ featuredMedia{ preview{ image{ url } } } } }' % h)
        pack = d.parent / f"_pack-{ref}.jpg"
        try:
            src = p["data"]["productByHandle"]["featuredMedia"]["preview"]["image"]["url"]
            pack.write_bytes(urllib.request.urlopen(src + "&width=520", timeout=60).read())
        except Exception:  # noqa: BLE001
            pack = None
        tuiles = ([pack] if pack else []) + fichiers
        lignes = (len(tuiles) + COL - 1) // COL
        im = Image.new("RGB", (COL * (T + M) + M, lignes * (T + M) + M), "white")
        dr = ImageDraw.Draw(im)
        for i, f in enumerate(tuiles):
            t = Image.open(f).convert("RGB")
            t.thumbnail((T, T))
            x, y = M + (i % COL) * (T + M), M + (i // COL) * (T + M)
            im.paste(t, (x, y))
            dr.rectangle([x, y, x + 100, y + 20], fill="black")
            dr.text((x + 6, y + 5), "PACKSHOT" if f == pack else f.stem, fill="white")
        im.save(PHOTOS / f"planche-{ref}.jpg", quality=72)
        print(f"  planche-{ref}.jpg : {len(fichiers)} photo(s), fiche {h}")


CIBLE = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""
CREER = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){ files{ id fileStatus } userErrors{ message } } }"""
LIRE = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage { id fileStatus image { url } } } }"""


def deposer(cible, chemin):
    b = "----calinuage"
    corps = b"".join(f'--{b}\r\nContent-Disposition: form-data; name="{p["name"]}"\r\n\r\n{p["value"]}\r\n'.encode()
                     for p in cible["parameters"])
    corps += (f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{chemin.name}"\r\n'
              f'Content-Type: image/jpeg\r\n\r\n').encode() + chemin.read_bytes() + f"\r\n--{b}--\r\n".encode()
    urllib.request.urlopen(urllib.request.Request(cible["url"], data=corps, headers={
        "Content-Type": f"multipart/form-data; boundary={b}"}), timeout=120).read()


def televerser(ecrire):
    env = charger_env(ENV)
    verifier_boutique(env, "016bth-kb.myshopify.com")
    retenues = {k: v for k, v in json.loads(RETENUES.read_text()).items() if not k.startswith("_")}
    urls = json.loads(URLS.read_text()) if URLS.exists() else {}
    for ref, fichiers in retenues.items():
        for f in fichiers:
            if f in urls.get(ref, {}):
                continue
            chemin = PHOTOS / ref / f
            w = mesurer(chemin)[0]
            nom = f"cl-avis-{ref[-6:]}-{chemin.stem}-{w}.jpg"
            if not ecrire:
                print(f"  a televerser : {nom}")
                continue
            t = graphql(env, CIBLE, {"input": [{"filename": nom, "mimeType": "image/jpeg", "httpMethod": "POST",
                                                "resource": "FILE", "fileSize": str(chemin.stat().st_size)}]})
            cib = t["data"]["stagedUploadsCreate"]["stagedTargets"][0]
            deposer(cib, chemin)
            c = graphql(env, CREER, {"files": [{"originalSource": cib["resourceUrl"], "contentType": "IMAGE",
                                                "alt": "Photo d'un acheteur de la même annonce chez notre fournisseur"}]})
            if c["data"]["fileCreate"]["userErrors"]:
                raise SystemExit(f"ARRET {nom} : {c['data']['fileCreate']['userErrors']}")
            fid = c["data"]["fileCreate"]["files"][0]["id"]
            for _ in range(30):  # UPLOADED puis READY : sans READY l'url est vide
                n = graphql(env, LIRE, {"ids": [fid]})["data"]["nodes"][0]
                if n.get("fileStatus") == "READY" and n.get("image"):
                    urls.setdefault(ref, {})[f] = n["image"]["url"]
                    break
                time.sleep(2)
            else:
                raise SystemExit(f"ARRET {nom} : jamais READY")
            URLS.write_text(json.dumps(urls, indent=1))
            print(f"  {nom}")
    print(f"{sum(len(v) for v in urls.values())} url(s) dans {URLS.name}")


if __name__ == "__main__":
    etape = sys.argv[1:2]
    if etape == ["telecharger"]:
        telecharger()
    elif etape == ["planche"]:
        planche()
    elif etape == ["televerser"]:
        televerser("--ecrire" in sys.argv)
    else:
        print(__doc__)
