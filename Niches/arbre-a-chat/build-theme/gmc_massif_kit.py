#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Go de Raji du 14/09 vers minuit : les trois visuels du Massif qui affirment quelque
chose sur le kit sans qu'on l'ait constate sortent de la fiche et de la galerie produit.
  06-hauteur  « 144 cm : il tient seul. 180 cm : sangle fournie. »
  07-pieces   « Tout est numéroté, rien ne manque. »
  08-montage  « Pièces numérotées, une seule clé. »
La fiche du Massif est ecrite en dur (sections/ch-fiche.liquid) : chaque visuel y vit
deux fois (tuile desktop, balise du rail mobile). On retire les deux, on ramene le
compteur du rail de « / 11 » a « / 8 », puis on detache les trois medias du produit
(fileUpdate referencesToRemove : les fichiers restent dans Contenu > Fichiers).
Le JSON-LD ne cite que les quatre premieres images du produit : intact.
Usage :
    python3 gmc_massif_kit.py            # dry-run
    python3 gmc_massif_kit.py --ecrire   # pousse, detache, sauvegarde, relit
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from gmc_minimal import remplacer, retirer_elements, lire, SAUVEGARDE, POUSSER  # noqa: E402
from gmc_massif_carton import theme_en_ligne, OUVERTURE_TUILE  # noqa: E402

FICHIER = "sections/ch-fiche.liquid"
HANDLE = "le-massif"
VISUELS = ["chatelier-massif-06-hauteur", "chatelier-massif-07-pieces", "chatelier-massif-08-montage"]
DETACHER = """mutation($files: [FileUpdateInput!]!) { fileUpdate(files: $files) {
  files { id } userErrors { field message code } } }"""
LIRE_MEDIAS = """query($h: String!) { productByHandle(handle: $h) { id
  media(first: 20) { nodes { id alt ... on MediaImage { image { url } } } } } }"""


def transformer(t):
    avant = t.count("\n")
    for v in VISUELS:
        t = retirer_elements(t, OUVERTURE_TUILE, "div", 1, contenant=v)          # tuile desktop
        motif = re.compile(r"[ \t]*<img[^>]*" + re.escape(v) + r"[^>]*>\n?")
        if len(motif.findall(t)) != 1:
            raise ValueError(f"{v} : {len(motif.findall(t))} balise(s) mobile, 1 attendue")
        t = motif.sub("", t, count=1)                                            # rail mobile
        if v in t:
            raise ValueError(f"{v} subsiste")
    t = remplacer(t, '<span id="ChMobCount">1</span> / 11</div>', '<span id="ChMobCount">1</span> / 8</div>', 1)
    t = remplacer(t, "Galerie : mêmes 11 visuels que le desktop", "Galerie : mêmes 8 visuels que le desktop", 1)
    perdues = avant - t.count("\n")
    if not 9 <= perdues <= 24:
        raise ValueError(f"{perdues} lignes perdues, entre 9 et 24 attendues")
    return t


def medias_cibles():
    p = gql(LIRE_MEDIAS, {"h": HANDLE})["data"]["productByHandle"]
    cibles = []
    for k, m in enumerate(p["media"]["nodes"], 1):
        nom = m["image"]["url"].split("/files/")[-1].split("?")[0]
        if any(v in nom for v in VISUELS):
            cibles.append({"position": k, "mediaId": m["id"], "fichier": nom, "alt": m["alt"]})
    if len(cibles) != 3:
        raise SystemExit(f"ARRET : {len(cibles)} media(s) cible(s) sur le produit, 3 attendus")
    return p["id"], len(p["media"]["nodes"]), cibles


def main(argv):
    ecrire = "--ecrire" in argv
    tgid = theme_en_ligne()
    original = lire(tgid, [FICHIER])[FICHIER]
    nouveau = transformer(original)
    pid, total, cibles = medias_cibles()
    print(f"  {FICHIER:28} {len(original):>7} -> {len(nouveau):>7} octets, {original.count(chr(10)) - nouveau.count(chr(10))} lignes perdues")
    for c in cibles:
        print(f"  media #{c['position']:<2} {c['fichier']:36} a detacher ({total} medias)")
    if not ecrire:
        print("\ndry-run : rien pousse, rien detache. Relancer avec --ecrire.")
        return 0
    (SAUVEGARDE / ("kit__" + FICHIER.replace("/", "__"))).write_text(original, encoding="utf-8")
    (SAUVEGARDE / "massif-kit-medias.json").write_text(json.dumps({"productId": pid, "total_avant": total, "cibles": cibles}, ensure_ascii=False, indent=1), encoding="utf-8")
    d = gql(POUSSER, {"id": tgid, "files": [{"filename": FICHIER, "body": {"type": "TEXT", "value": nouveau}}]})["data"]["themeFilesUpsert"]
    if d["userErrors"]:
        print("ERREURS themeFilesUpsert :", d["userErrors"])
        return 1
    if lire(tgid, [FICHIER])[FICHIER] != nouveau:
        print("ARRET : relecture distante differente du contenu pousse")
        return 1
    r = gql(DETACHER, {"files": [{"id": c["mediaId"], "referencesToRemove": [pid]} for c in cibles]})
    dd = (r.get("data") or {}).get("fileUpdate") or {}
    if r.get("errors") or dd.get("userErrors"):
        print("ERREUR fileUpdate :", r.get("errors") or dd["userErrors"])
        return 1
    apres = gql(LIRE_MEDIAS, {"h": HANDLE})["data"]["productByHandle"]["media"]["nodes"]
    restes = [c["fichier"] for c in cibles if c["mediaId"] in {m["id"] for m in apres}]
    if restes or len(apres) != total - 3:
        print("ARRET : relecture des medias inattendue :", restes, len(apres))
        return 1
    print(f"relecture : section identique, produit passe de {total} a {len(apres)} medias ; sauvegardes kit__* et massif-kit-medias.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
