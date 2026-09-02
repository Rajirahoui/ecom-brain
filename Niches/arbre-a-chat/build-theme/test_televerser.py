#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test d'integration : televerse un fichier jetable, verifie l'URL, le supprime."""
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))
from televerser_images import televerser, supprimer  # noqa: E402

TMP = Path("/tmp/ch-test-televersement.webp")


def main():
    subprocess.run(
        ["python3", "-c",
         "from PIL import Image; Image.new('RGB',(8,8),(237,228,211)).save('%s','WEBP')" % TMP],
        check=True)
    url, fid = televerser(TMP, "Carre de test, a supprimer")
    try:
        assert url.startswith("https://cdn.shopify.com/"), f"URL inattendue : {url}"
        # Shopify ajoute un parametre de cache-busting (?v=...) : on verifie
        # l'extension sur le chemin seul, pas sur l'URL entiere.
        assert urlparse(url).path.endswith(".webp"), f"extension perdue : {url}"
        print("ok   televersement :", url)
    finally:
        supprimer(fid)
        print("ok   suppression")


if __name__ == "__main__":
    main()
