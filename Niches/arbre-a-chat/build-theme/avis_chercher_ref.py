#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cherche, pour un produit du catalogue, une AUTRE annonce du MEME article qui
porte des avis.

Six de nos references fournisseur sont des annonces recentes a zero avis. Leur
fiche n'affiche donc aucune etoile, et c'est correct. Plutot que d'emprunter les
avis d'un article voisin, ce qui serait faux, on cherche la meme piece chez un
autre vendeur : si on y rebascule l'achat, ses avis portent alors sur ce qu'on
vend.

Ce script NE DECIDE PAS. Il liste des candidats avec leur note, leur nombre
d'avis, leur prix et leur image, et c'est un humain qui compare les photos et
les cotes avant de trancher. Deux annonces au meme titre ne sont pas deux fois
le meme objet.

La recherche AliExpress repond sans captcha, contrairement aux fiches produit.
Les donnees sont dans un JSON embarque dans la page de resultats.

Usage : python3 avis_chercher_ref.py "griffoir mural chat sisal feuille"
        python3 avis_chercher_ref.py "..." --avis 20            seuil d'avis
        python3 avis_chercher_ref.py "..." --planche <handle>   planche a comparer
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
RECHERCHE = "https://fr.aliexpress.com/w/wholesale-{q}.html"
FEEDBACK = ("https://feedback.aliexpress.com/pc/searchEvaluation.do"
            "?productId={ref}&lang=fr_FR&country=FR&page=1&pageSize=1"
            "&filter=all&sort=complex_default")


def page(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA, "Accept-Language": "fr-FR,fr;q=0.9"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")


def candidats(requete):
    """Les produits de la premiere page de resultats, lus dans le JSON embarque."""
    q = urllib.parse.quote(requete.replace(" ", "-"))
    h = page(RECHERCHE.format(q=q))
    if "punish" in h or "captcha" in h.lower():
        raise SystemExit("ARRET : la recherche demande un captcha")
    out, vus = [], set()
    # Chaque carte porte son id, puis son image, son titre et ses prix, dans cet
    # ordre. `productType` arrive AVANT `productId` : le prendre pour borne de
    # fin ne rend jamais rien. On lit donc une fenetre fixe vers l'avant.
    for m in re.finditer(r'"productId":"(\d{13,16})"(.{0,1600})', h, re.S):
        ref, bloc = m.group(1), m.group(2)
        if ref in vus:
            continue
        vus.add(ref)
        titre = re.search(r'"title":\{"displayTitle":"([^"]{0,140})', bloc)
        prix = re.search(r'"prices":.{0,200}?"formattedPrice":"([^"]{0,20})', bloc)
        image = re.search(r'"image":\{"imgUrl":"([^"]{0,200})', bloc)
        ventes = re.search(r'"trade":\{"realTradeCount":"([^"]{0,30})', bloc)
        out.append({"ref": ref,
                    "titre": (titre.group(1) if titre else "")[:90],
                    "prix": prix.group(1) if prix else "",
                    "image": ("https:" + image.group(1)) if image and image.group(1).startswith("//") else (image.group(1) if image else ""),
                    "ventes": ventes.group(1) if ventes else ""})
    return out


def notes(ref):
    try:
        d = json.loads(page(FEEDBACK.format(ref=ref)))["data"]
        st = d["productEvaluationStatistic"]
        return round(float(st["evarageStar"]), 1), st["positiveNum"] + st["neutralNum"] + st["negativeNum"]
    except Exception:  # noqa: BLE001
        return None, 0


def planche(handle, gardes, sortie):
    """Notre packshot en tete, les candidats numerotes ensuite, dans une seule
    image. La comparaison se fait a l'oeil : c'est la seule preuve que deux
    annonces vendent le meme objet."""
    import subprocess
    from PIL import Image, ImageDraw
    sys.path.insert(0, str(Path(__file__).parent))
    from shopify import gql
    d = gql("""query($h:String!){ productByHandle(handle:$h){ title
        featuredMedia{ preview{ image{ url } } } } }""", {"h": handle})["data"]["productByHandle"]
    dossier = Path(sortie)
    dossier.mkdir(parents=True, exist_ok=True)
    nous = dossier / "nous.jpg"
    subprocess.run(["curl", "-s", d["featuredMedia"]["preview"]["image"]["url"] + "&width=400",
                    "-o", str(nous)], capture_output=True)
    fichiers = [("NOUS", nous)]
    for i, c in enumerate(gardes[:7]):
        f = dossier / f"c{i}.jpg"
        subprocess.run(["curl", "-s", "-A", UA, c["image"], "-o", str(f)], capture_output=True)
        if f.exists() and f.stat().st_size > 2000:
            fichiers.append((f"{i} · {c['note']}/{c['avis']}", f))
    TUILE, COL, MARGE = 260, 4, 8
    lignes = (len(fichiers) + COL - 1) // COL
    pl = Image.new("RGB", (COL * (TUILE + MARGE) + MARGE, lignes * (TUILE + MARGE + 18) + MARGE), "white")
    dr = ImageDraw.Draw(pl)
    for i, (lib, f) in enumerate(fichiers):
        try:
            im = Image.open(f).convert("RGB")
        except Exception:  # noqa: BLE001
            continue
        im.thumbnail((TUILE, TUILE))
        x = MARGE + (i % COL) * (TUILE + MARGE)
        y = MARGE + (i // COL) * (TUILE + MARGE + 18)
        pl.paste(im, (x, y))
        dr.rectangle([x, y + im.height, x + TUILE, y + im.height + 16], fill="black")
        dr.text((x + 5, y + im.height + 3), lib, fill="white")
    cible = dossier / f"planche-{handle}.jpg"
    pl.save(cible, quality=74)
    print(f"\nplanche : {cible}")
    print(f"notre produit : {d['title']}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    mini = 10
    if "--avis" in sys.argv:
        mini = int(sys.argv[sys.argv.index("--avis") + 1])
    requete = args[0]
    print(f"recherche : {requete}\n")
    lot = candidats(requete)
    print(f"{len(lot)} candidat(s) sur la premiere page, on garde ceux a {mini} avis et plus\n")
    gardes = []
    for c in lot[:30]:
        time.sleep(0.7)
        note, n = notes(c["ref"])
        if n < mini:
            continue
        c["note"], c["avis"] = note, n
        gardes.append(c)
    gardes.sort(key=lambda c: -c["avis"])
    for c in gardes:
        print(f"  {c['note']} sur {c['avis']:>5} avis  {c['prix']:>10}  {c['ref']}")
        print(f"       {c['titre']}")
        print(f"       {c['image']}")
    print(f"\n{len(gardes)} candidat(s) retenu(s). "
          "COMPARER LES PHOTOS avant de decider : deux titres identiques ne font pas le meme objet.")
    if "--planche" in sys.argv and gardes:
        h = sys.argv[sys.argv.index("--planche") + 1]
        planche(h, gardes, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/ed9f5879-b1e0-43c7-815d-99b2d808840f/scratchpad/refs")
    return 0


sys.exit(main())
