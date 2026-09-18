#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Allege la fiche du Massif (sections/ch-fiche.liquid, codee en dur) sur mobile :
  - chaque <img> servie depuis cdn.shopify.com sans parametre de taille recoit
    &width=1000 (le CDN Shopify redimensionne a la volee, le PNG de 224 Ko
    devient ~70 Ko) ;
  - chaque <img> sans loading= et sans fetchpriority="high" passe en
    loading="lazy" decoding="async" : le bloc bureau cache sur mobile (et
    inversement) ne telecharge plus ses images.
Les chaines JavaScript ('<img src="' + …) ne sont pas touchees. Lecture sur le
theme EN LIGNE, substitution, sauvegarde, dry-run sans --ecrire. Idempotent.
Le meme traitement est applique a la copie locale sections/ch-fiche.liquid.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BOUTIQUE = "vzfbgt-k0.myshopify.com"
THEME_LIVE = "gid://shopify/OnlineStoreTheme/200017871231"
FICHIER = "sections/ch-fiche.liquid"
ICI = Path(__file__).parent
SAUVEGARDE = ICI / "backup-perf-massif-2026-09-15"
LARGEUR = 1000

LIRE = """query($id: ID!, $f: [String!]) { theme(id: $id) { name role files(filenames: $f, first: 2) {
  nodes { filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
POUSSER = """mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) { upsertedThemeFiles { filename } userErrors { filename code message } } }"""

IMG = re.compile(r"<img\b[^>]*>")
SRC = re.compile(r'\bsrc="(https://cdn\.shopify\.com/s/files/[^"]+)"')


def transformer_balise(tag, compte):
    m = SRC.search(tag)
    if not m:
        return tag                      # Liquid, JS ou autre domaine : intact
    url = m.group(1)
    if "width=" not in url:
        sep = "&" if "?" in url else "?"
        tag = tag.replace(url, f"{url}{sep}width={LARGEUR}")
        compte["width"] += 1
    if "loading=" not in tag and 'fetchpriority="high"' not in tag:
        tag = tag[:-1].rstrip() + ' loading="lazy" decoding="async">'
        compte["lazy"] += 1
    return tag


def transformer(texte):
    compte = {"width": 0, "lazy": 0, "balises": 0}
    def rep(m):
        compte["balises"] += 1
        return transformer_balise(m.group(0), compte)
    return IMG.sub(rep, texte), compte


def main():
    ecrire = "--ecrire" in sys.argv
    shop = gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"]
    assert shop == BOUTIQUE, shop
    r = gql(LIRE, {"id": THEME_LIVE, "f": [FICHIER]})["data"]["theme"]
    assert r["role"] == "MAIN" and r["name"].startswith("GMC minimal"), (r["name"], r["role"])
    original = r["files"]["nodes"][0]["body"]["content"]
    nouveau, c = transformer(original)
    assert "'<img" not in nouveau or nouveau.count("'<img") == original.count("'<img")
    print(f"theme {r['name']} · {FICHIER} : {c['balises']} <img>, {c['width']} reçoivent width={LARGEUR}, {c['lazy']} passent en lazy · {len(original)} -> {len(nouveau)} octets")
    local = ICI / FICHIER
    loc_new, lc = transformer(local.read_text(encoding="utf-8")) if local.exists() else ("", {})
    if local.exists():
        print(f"local {FICHIER} : {lc['width']} width, {lc['lazy']} lazy")
    if not ecrire:
        print("dry-run : rien écrit. Relancer avec --ecrire.")
        return 0
    if nouveau == original and (not local.exists() or loc_new == local.read_text(encoding="utf-8")):
        print("déjà fait, rien à écrire")
        return 0
    SAUVEGARDE.mkdir(exist_ok=True)
    (SAUVEGARDE / FICHIER.replace("/", "__")).write_text(original, encoding="utf-8")
    if nouveau != original:
        d = gql(POUSSER, {"id": THEME_LIVE, "files": [{"filename": FICHIER, "body": {"type": "TEXT", "value": nouveau}}]})["data"]["themeFilesUpsert"]
        if d["userErrors"]:
            print("ERREUR", d["userErrors"])
            return 1
        print("écrit sur le thème en ligne")
    if local.exists() and loc_new != local.read_text(encoding="utf-8"):
        local.write_text(loc_new, encoding="utf-8")
        print("copie locale alignée")
    return 0


if __name__ == "__main__":
    sys.exit(main())
