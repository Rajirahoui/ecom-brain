#!/usr/bin/env python3
"""Complete une fiche fournisseur deja aspiree avec le texte grave dans ses images.

Les caracteristiques d'une fiche AliExpress vivent a deux endroits : le tableau de
specs du DOM (recupere par dl_product_images.mjs) et, pour les dimensions, DANS les
images de variante et de description. Le second jeu manque toujours au premier.

Ce script lance l'OCR Vision sur le dossier d'un produit, ecrit `texte-images.json`
a cote de `fiche.json`, et ajoute une section lisible a `fiche.md`.

Usage : python3 _Scripts/fiche_fournisseur_ocr.py Niches/<niche>/refs/<dossier>/
"""
import json, pathlib, subprocess, sys, re

RACINE = pathlib.Path(__file__).resolve().parent.parent

def ocr(dossier: pathlib.Path) -> dict:
    sortie = dossier / "texte-images.json"
    subprocess.run(["swift", str(RACINE / "_Scripts" / "ocr_images.swift"),
                    str(dossier), str(sortie)], check=True, capture_output=True)
    return json.loads(sortie.read_text(encoding="utf-8"))

def cotes(textes: dict) -> list:
    """Retient les lignes qui portent une mesure — c'est ce qui manque aux specs."""
    motif = re.compile(r'(\d+\s*cm|\bD\s?\d+|\bH\s?\.?\s?\d+|\d+\s*m2|\d+\s*W\b|\d+\s*V\b|\d+K\b)', re.I)
    vues, gardees = set(), []
    for lignes in textes.values():
        for l in lignes:
            if motif.search(l) and l.lower() not in vues:
                vues.add(l.lower()); gardees.append(l)
    return gardees

def main(chemin: str):
    d = pathlib.Path(chemin)
    if not (d / "fiche.json").exists():
        sys.exit(f"pas de fiche.json dans {d}")
    textes = ocr(d)
    mesures = cotes(textes)

    md = (d / "fiche.md").read_text(encoding="utf-8")
    marque = "\n## Texte lu dans les images (OCR Vision)\n"
    if marque in md:
        md = md[:md.index(marque)]

    bloc = [marque.rstrip(), ""]
    bloc.append(f"{len(textes)} image(s) portent du texte.\n")
    if mesures:
        bloc.append("**Mesures et valeurs relevees :**\n")
        for m in mesures:
            bloc.append(f"- {m}")
        bloc.append("")
    bloc.append("**Par image :**\n")
    for f in sorted(textes):
        bloc.append(f"- `{f}` — " + " · ".join(textes[f]))
    bloc.append("")
    bloc.append("> OCR automatique : lecture machine, non relue. Les valeurs restent "
                "**declaratives** — ce que le vendeur affirme. Rien ne passe dans une "
                "fiche produit sans recoupement (gate HALAL).")
    (d / "fiche.md").write_text(md.rstrip() + "\n" + "\n".join(bloc) + "\n", encoding="utf-8")
    print(f"{d.name}: {len(textes)} image(s) avec texte, {len(mesures)} mesure(s)")

if __name__ == "__main__":
    for chemin in sys.argv[1:]:
        main(chemin)
