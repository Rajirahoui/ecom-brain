#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Telecharge les photos d'acheteurs du dernier releve et les prepare pour une
revue A L'OEIL.

Le tri ne s'automatise pas. La regle image du vault interdit tout visage d'homme
visible et toute femme dans le cadre ; une main ou une silhouette de dos suffit a
ecarter une photo, et aucun nom de fichier ni aucune metadonnee ne dit cela. Ce
script descend et reduit, il ne decide pas. La decision s'ecrit dans
retenues.json, apres que quelqu'un a REGARDE chaque image.

Usage : python3 avis_photos.py             telecharge les candidates manquantes
        python3 avis_photos.py --refaire   re-telecharge TOUT, meme le deja present
        python3 avis_photos.py --planche   fabrique une planche contact par produit
        python3 avis_photos.py --etat      dit ce qui est telecharge et retenu
"""
import hashlib
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

RACINE = Path(__file__).parent
AVIS = RACINE / "avis"
PHOTOS = AVIS / "photos"
RETENUES = PHOTOS / "retenues.json"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
# Le CDN du fournisseur sert le fichier d'origine quand on ne met aucun suffixe.
# Sur les photos mesurees le 18/09, cet original va de 226 x 500 a 1500 x 2000
# selon l'acheteur : le format est celui de son telephone, pas une taille de
# catalogue. On ne peut donc pas viser une taille unique.
#
# `sips -Z` AGRANDIT les images plus petites que la cible : verifie le 18/09,
# un 326 x 578 en ressort en 564 x 1000. Sa documentation dit « aren't greater
# than », ce qui se lit comme une reduction seule ; ce n'en est pas une. C'est
# ce qui a fait monter 91 photos a 1000 px de haut sans ajouter un seul detail,
# et donne le flou que Raji a vu. La regle tient en une phrase : on ne redimensionne
# que vers le BAS, et on ne re-encode pas une image qui tient deja dans le cadre.
PLAFOND = 1000
QUALITE = 82
MAX_PAR_PRODUIT = 8    # de quoi choisir sans noyer la revue


def dernier_releve():
    fichiers = sorted(AVIS.glob("releve-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucun releve. Lancer avis_collecte.py d'abord.")
    return json.loads(fichiers[-1].read_text()), fichiers[-1].name


def mesurer(chemin):
    """(largeur, hauteur) d'une image, ou (0, 0) si sips ne sait pas la lire."""
    r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(chemin)],
                       capture_output=True, text=True)
    d = {}
    for ligne in r.stdout.splitlines():
        for cle in ("pixelWidth", "pixelHeight"):
            if cle in ligne:
                d[cle] = int(ligne.split()[-1])
    return d.get("pixelWidth", 0), d.get("pixelHeight", 0)


def telecharger(url, cible):
    """L'original du fournisseur, reduit SEULEMENT s'il depasse PLAFOND.

    Une image qui tient deja dans le cadre repart telle quelle : la re-encoder
    a QUALITE lui enleverait du detail sans rien rendre en echange. Et une
    image plus petite n'est jamais agrandie, parce qu'un agrandissement
    n'invente aucun detail, il etale ceux qui existent."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    cible.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    if max(mesurer(cible)) > PLAFOND:
        subprocess.run(["sips", "-Z", str(PLAFOND), "-s", "format", "jpeg",
                        "-s", "formatOptions", str(QUALITE), str(cible), "--out", str(cible)],
                       capture_output=True)



def planches():
    """Une planche contact par produit, tuiles numerotees, pour que la revue a
    l'oeil tienne en une image par produit au lieu de huit."""
    from PIL import Image, ImageDraw
    TUILE, COL, MARGE = 240, 4, 6
    for dossier in sorted(PHOTOS.iterdir()):
        if not dossier.is_dir():
            continue
        fichiers = sorted(dossier.glob("*.jpg"))
        if not fichiers:
            continue
        lignes = (len(fichiers) + COL - 1) // COL
        planche = Image.new("RGB", (COL * (TUILE + MARGE) + MARGE,
                                    lignes * (TUILE + MARGE) + MARGE), "white")
        d = ImageDraw.Draw(planche)
        for i, f in enumerate(fichiers):
            im = Image.open(f).convert("RGB")
            im.thumbnail((TUILE, TUILE))
            x = MARGE + (i % COL) * (TUILE + MARGE)
            y = MARGE + (i // COL) * (TUILE + MARGE)
            planche.paste(im, (x, y))
            d.rectangle([x, y, x + 70, y + 20], fill="black")
            d.text((x + 8, y + 5), f.stem, fill="white")   # le nom ENTIER : tronque, il ne permet pas d'ecrire la decision
        cible = PHOTOS / f"planche-{dossier.name}.jpg"
        planche.save(cible, quality=72)
        print(f"  {cible.name} : {len(fichiers)} tuile(s)")


def main():
    releve, nom = dernier_releve()
    print(f"releve : {nom}", flush=True)
    if "--planche" in sys.argv:
        planches()
        return 0
    if "--etat" in sys.argv:
        retenues = json.loads(RETENUES.read_text()) if RETENUES.exists() else {}
        for handle in releve["produits"]:
            dossier = PHOTOS / handle
            n = len(list(dossier.glob("*.jpg"))) if dossier.exists() else 0
            print(f"  {handle} : {n} telechargee(s), "
                  f"{len(retenues.get(handle, []))} retenue(s)")
        return 0

    # Sans --refaire, un fichier deja present est garde tel quel : c'est ce qui
    # rend le script relancable sans re-telecharger 200 images. C'est aussi ce
    # qui a laisse en place les 91 fichiers agrandis du premier passage, quand
    # seul le redimensionnement avait ete corrige. Un changement de traitement
    # exige donc --refaire, pas une simple relance.
    refaire = "--refaire" in sys.argv
    PHOTOS.mkdir(parents=True, exist_ok=True)
    for handle, p in releve["produits"].items():
        dossier = PHOTOS / handle
        dossier.mkdir(exist_ok=True)
        n = 0
        for avis in p["avis"]:
            for url in avis["photos"]:
                if n >= MAX_PAR_PRODUIT:
                    break
                # Le nom vient de l'URL, pas d'un compteur : un releve refait
                # peut changer l'ordre des avis, et un fichier numerote ferait
                # alors pointer une decision de tri sur une AUTRE photo. Une
                # photo ecartee parce qu'une femme y apparait reviendrait sous
                # un autre index, sans que rien ne le signale.
                cible = dossier / f"{hashlib.sha1(url.encode()).hexdigest()[:10]}.jpg"
                if refaire or not cible.exists():
                    try:
                        telecharger(url, cible)
                    except Exception as e:  # noqa: BLE001
                        print(f"    {handle}/{n} : {e!r}", flush=True)
                        cible.unlink(missing_ok=True)
                        continue
                n += 1
            if n >= MAX_PAR_PRODUIT:
                break
        print(f"  {handle} : {n} photo(s)", flush=True)
    print("\nA FAIRE MAINTENANT, a la main : regarder chaque image de "
          f"{PHOTOS}, ecarter toute photo ou une personne apparait, "
          f"et ecrire les fichiers gardes dans {RETENUES}.")
    return 0


sys.exit(main())
