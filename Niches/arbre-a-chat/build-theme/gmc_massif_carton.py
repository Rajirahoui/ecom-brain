#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La fiche du Massif (sections/ch-fiche.liquid) est ecrite en dur : ses douze visuels
sont references par URL dans le Liquid, pas lus depuis la galerie produit. Detacher le
media « Expedie de France, recu en 2 a 7 jours » (chatelier-massif-12-carton.png) du
produit n'a donc rien change sur la page, Raji l'a vu le 14/09 a 23 h 40.
Ce script retire le visuel des deux galeries de la section (desktop : le bloc <div>
qui l'enveloppe ; mobile : la balise <img> du rail), ramene le compteur du rail de
« / 12 » a « / 11 » et le commentaire qui annonce douze visuels. La visionneuse
compte les images dynamiquement, rien d'autre a toucher.
Le theme GMC minimal est EN LIGNE depuis 23 h 23 : ce script accepte donc le theme
MAIN, a condition que son nom commence par « GMC minimal ».
Usage :
    python3 gmc_massif_carton.py            # dry-run
    python3 gmc_massif_carton.py --ecrire   # pousse, sauvegarde, relit
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from gmc_minimal import remplacer, retirer_elements, lire, SAUVEGARDE, POUSSER, PREFIXE_NOM  # noqa: E402

FICHIER = "sections/ch-fiche.liquid"
MARQUEUR = "chatelier-massif-12-carton"
OUVERTURE_TUILE = '<div style="display: flex; flex-direction: column; gap: 5px;">'
IMG_MOBILE = re.compile(r"[ \t]*<img[^>]*" + re.escape(MARQUEUR) + r"[^>]*>\n?")


def theme_en_ligne():
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name role } } }")
    t = r["data"]["themes"]["nodes"][0]
    if not t["name"].startswith(PREFIXE_NOM):
        raise SystemExit(f"ARRET : le theme en ligne est {t['name']!r}, pas un theme GMC minimal")
    print(f"theme cible : {t['name']}  {t['id']}  ({t['role']})")
    return t["id"]


def transformer(t):
    avant_lignes = t.count("\n")
    t = retirer_elements(t, OUVERTURE_TUILE, "div", 1, contenant=MARQUEUR)   # desktop
    n = len(IMG_MOBILE.findall(t))
    if n != 1:
        raise ValueError(f"balise <img> mobile du carton : {n} occurrence(s), 1 attendue")
    t = IMG_MOBILE.sub("", t, count=1)                                        # mobile
    t = remplacer(t, '<span id="ChMobCount">1</span> / 12</div>', '<span id="ChMobCount">1</span> / 11</div>', 1)
    t = remplacer(t, "Galerie : mêmes 12 visuels que le desktop", "Galerie : mêmes 11 visuels que le desktop", 1)
    if MARQUEUR in t:
        raise ValueError("le marqueur du carton subsiste")
    perdues = avant_lignes - t.count("\n")
    if not 3 <= perdues <= 8:
        raise ValueError(f"{perdues} lignes perdues, entre 3 et 8 attendues")
    return t


def main(argv):
    ecrire = "--ecrire" in argv
    tgid = theme_en_ligne()
    original = lire(tgid, [FICHIER])[FICHIER]
    nouveau = transformer(original)
    print(f"  {FICHIER:28} {len(original):>7} -> {len(nouveau):>7} octets, "
          f"{original.count(chr(10)) - nouveau.count(chr(10))} lignes perdues")
    if not ecrire:
        print("\ndry-run : rien pousse. Relancer avec --ecrire.")
        return 0
    SAUVEGARDE.mkdir(exist_ok=True)
    (SAUVEGARDE / ("carton__" + FICHIER.replace("/", "__"))).write_text(original, encoding="utf-8")
    d = gql(POUSSER, {"id": tgid, "files": [{"filename": FICHIER, "body": {"type": "TEXT", "value": nouveau}}]})["data"]["themeFilesUpsert"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    relu = lire(tgid, [FICHIER])[FICHIER]
    if relu != nouveau:
        print("ARRET : relecture distante differente du contenu pousse")
        return 1
    print("relecture distante identique, sauvegarde carton__sections__ch-fiche.liquid")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
