#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Elargit le vivier de photos d'avis, pour les fiches dont les retenues sont floues.

Pourquoi ce script existe. Le 18/09, une fois l'agrandissement de `sips -Z`
supprime, les photos ont repris leur taille reelle : celle du telephone de
l'acheteur. Elle va de 226 a 1500 px de large selon la personne. Sur la fiche
184 cm, les cinq photos retenues plafonnent a 284 px, affichees dans une
vignette qui en demande 560 sur un ecran dense. Aucun traitement ne rattrape
cela : on ne peut que CHOISIR d'autres photos.

`avis_collecte.py` ne lit que la premiere page d'avis du fournisseur, soit vingt
avis. Les pages suivantes existent et portent d'autres photos. Ce script va les
chercher pour les fiches nommees, ne garde que les candidates reellement plus
larges que ce qui est deja retenu, et fabrique une planche contact.

Il ne retient rien. La regle image du vault (aucune femme, aucun visage d'homme)
ne se verifie qu'a l'oeil : ce script pose des candidates devant quelqu'un, la
decision s'ecrit a la main dans retenues.json.

Usage : python3 avis_photos_plus.py                 les fiches sous le seuil
        python3 avis_photos_plus.py <handle> ...    celles-ci seulement
"""
import hashlib
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

RACINE = Path(__file__).parent
AVIS = RACINE / "avis"
PHOTOS = AVIS / "photos"
RETENUES = PHOTOS / "retenues.json"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
API = ("https://feedback.aliexpress.com/pc/searchEvaluation.do"
       "?productId={ref}&lang=fr_FR&country=FR&page={page}&pageSize=20"
       "&filter=all&sort=complex_default")

SEUIL = 500        # px de large : en dessous, la vignette de 280 px reste molle
PAGES = 6          # 120 avis explores par fiche
PLAFOND = 1000     # meme borne haute que avis_photos.py
QUALITE = 82
MAX_CANDIDATES = 14


def mesurer(chemin):
    r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(chemin)],
                       capture_output=True, text=True)
    d = {}
    for ligne in r.stdout.splitlines():
        for cle in ("pixelWidth", "pixelHeight"):
            if cle in ligne:
                d[cle] = int(ligne.split()[-1])
    return d.get("pixelWidth", 0), d.get("pixelHeight", 0)


def telecharger(url, cible):
    """Identique a avis_photos.py : l'original, reduit seulement s'il deborde."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    cible.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    if max(mesurer(cible)) > PLAFOND:
        subprocess.run(["sips", "-Z", str(PLAFOND), "-s", "format", "jpeg",
                        "-s", "formatOptions", str(QUALITE), str(cible), "--out", str(cible)],
                       capture_output=True)


def refs():
    """Le mapping handle -> reference vit dans avis_collecte.py, qui s'execute a
    l'import (`sys.exit(main())`). On le lit donc comme du texte."""
    src = (RACINE / "avis_collecte.py").read_text()
    debut = src.index("REFS = {")
    fin = src.index("\n}", debut) + 2
    espace = {}
    exec(src[debut:fin], espace)   # noqa: S102  litteral de ce depot, pas une entree
    return espace["REFS"]


def faibles(retenues):
    """Les fiches dont les trois meilleures photos n'atteignent pas SEUIL."""
    out = []
    for handle, fichiers in retenues.items():
        if handle.startswith("_"):
            continue
        larg = sorted((mesurer(PHOTOS / handle / f)[0] for f in fichiers), reverse=True)
        if len(larg) < 3 or larg[2] < SEUIL:
            out.append((handle, larg[:3]))
    return out


def planche(handle, fichiers, cible):
    from PIL import Image, ImageDraw
    TUILE, COL, MARGE = 260, 4, 6
    lignes = (len(fichiers) + COL - 1) // COL
    im = Image.new("RGB", (COL * (TUILE + MARGE) + MARGE,
                           lignes * (TUILE + MARGE) + MARGE), "white")
    d = ImageDraw.Draw(im)
    for i, f in enumerate(fichiers):
        v = Image.open(f).convert("RGB")
        v.thumbnail((TUILE, TUILE))
        x = MARGE + (i % COL) * (TUILE + MARGE)
        y = MARGE + (i // COL) * (TUILE + MARGE)
        im.paste(v, (x, y))
        w, h = mesurer(f)
        d.rectangle([x, y, x + 150, y + 20], fill="black")
        d.text((x + 6, y + 5), f"{f.stem} {w}x{h}", fill="white")
    im.save(cible, quality=75)


def main():
    retenues = json.loads(RETENUES.read_text())
    mapping = refs()
    demandes = [a for a in sys.argv[1:] if not a.startswith("-")]
    if demandes:
        cibles = [(h, []) for h in demandes]
    else:
        cibles = faibles(retenues)
        print("fiches sous le seuil de {} px :".format(SEUIL))
        for h, l in cibles:
            print(f"  {h[:46]:46} trois meilleures : {l}")
        print()
    if not cibles:
        print("Aucune fiche sous le seuil.")
        return 0

    total = 0
    for handle, _ in cibles:
        ref = mapping.get(handle)
        if not ref:
            print(f"  {handle} : aucune reference fournisseur, ignoree")
            continue
        dossier = PHOTOS / handle
        dossier.mkdir(parents=True, exist_ok=True)
        connues = {f.stem for f in dossier.glob("*.jpg")}
        urls = []
        for page in range(1, PAGES + 1):
            time.sleep(0.8)
            req = urllib.request.Request(API.format(ref=ref, page=page), headers={
                "User-Agent": UA, "Accept-Language": "fr-FR,fr;q=0.9"})
            try:
                d = json.loads(urllib.request.urlopen(req, timeout=30).read())["data"]
            except Exception as e:  # noqa: BLE001
                print(f"  {handle} page {page} : {e!r}")
                break
            for a in d.get("evaViewList") or []:
                if int(a.get("buyerEval", 0)) // 20 < 4:
                    continue
                for u in a.get("images") or []:
                    if hashlib.sha1(u.encode()).hexdigest()[:10] not in connues:
                        urls.append(u)
        vus, neuves = set(), []
        for u in urls:
            s = hashlib.sha1(u.encode()).hexdigest()[:10]
            if s in vus:
                continue
            vus.add(s)
            cible = dossier / f"{s}.jpg"
            try:
                telecharger(u, cible)
            except Exception as e:  # noqa: BLE001
                print(f"    {handle}/{s} : {e!r}")
                cible.unlink(missing_ok=True)
                continue
            if mesurer(cible)[0] < SEUIL:
                cible.unlink()      # trop etroite : elle n'apporte rien de plus
                continue
            neuves.append(cible)
            if len(neuves) >= MAX_CANDIDATES:
                break
        neuves.sort(key=lambda f: -mesurer(f)[0])
        print(f"  {handle} : {len(urls)} photo(s) explorees, "
              f"{len(neuves)} candidate(s) a {SEUIL} px ou plus")
        total += len(neuves)
        if neuves:
            cible = PHOTOS / f"planche-plus-{handle}.jpg"
            planche(handle, neuves, cible)
            print(f"      planche : {cible.name}")

    print(f"\n{total} nouvelle(s) candidate(s).")
    print("A FAIRE A L'OEIL : ouvrir chaque planche-plus-*.jpg, ecarter toute "
          "photo ou une personne apparait, ajouter les noms gardes dans "
          f"{RETENUES.name}, puis relancer avis_televerser.py et avis_metachamps.py.")
    return 0


sys.exit(main())
