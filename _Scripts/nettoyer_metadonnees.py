#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ré-encode une image en ne gardant que ses pixels.

POURQUOI — demande de Raji, 2026-09-11. Les PNG sortis du générateur portent une
signature de provenance **C2PA** (`jumdc2pa`, `urn:c2pa:…`, `c2pa.assertions`),
plus les blocs EXIF/XMP habituels. Instagram lit ce marqueur à l'envoi et peut
poser l'étiquette « Fabriqué avec l'IA » tout seul, que la case soit cochée ou
non. Ce script réécrit le fichier à partir des seuls pixels : les blocs
annexes ne sont pas recopiés.

USAGE :
  nettoyer_metadonnees.py <image> [<image> …]        # écrase sur place
  nettoyer_metadonnees.py <image> --sortie <fichier> # écrit ailleurs

⚠️ CE QUE ÇA NE FAIT PAS. Ça retire des métadonnées, pas la nature de l'image :
un classifieur qui regarde les pixels voit toujours une image générée. Et rien
ici n'autorise à AFFIRMER qu'une image est une photo réelle — le gate HALAL
l'interdit, et une illustration dessinée n'a de toute façon jamais prétendu
l'être.
"""

import subprocess
import sys
from pathlib import Path

from PIL import Image

MARQUEURS = (b"c2pa", b"jumd", b"XMP", b"openai", b"Software", b"exif")


def traces(chemin: Path) -> list:
    """Les marqueurs encore présents dans le fichier, en clair."""
    octets = chemin.read_bytes()
    return sorted({m.decode() for m in MARQUEURS if m in octets})


def nettoyer(source: Path, sortie: Path) -> None:
    img = Image.open(source)
    # Une image neuve, sans `info` : c'est ce dictionnaire qui porte les blocs
    # annexes (C2PA, XMP, EXIF, commentaires du générateur).
    propre = Image.new(img.mode, img.size)
    propre.putdata(list(img.getdata()))
    propre.save(sortie, format="PNG", optimize=True)


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 1
    sortie_imposee = None
    if "--sortie" in sys.argv:
        sortie_imposee = Path(sys.argv[sys.argv.index("--sortie") + 1])
        args = [a for a in args if str(a) != str(sortie_imposee)]

    for brut in args:
        source = Path(brut)
        cible = sortie_imposee or source
        avant = traces(source)
        nettoyer(source, cible)
        apres = traces(cible)
        etat = "propre" if not apres else f"RESTE : {', '.join(apres)}"
        print(f"{cible.name} — avant : {', '.join(avant) or 'rien'} → {etat}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
