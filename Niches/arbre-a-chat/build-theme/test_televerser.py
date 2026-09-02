#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test d'integration : televerse un fichier jetable, verifie l'URL, le supprime.

Deux tests :
- test_televersement_reel() : integration, touche la vraie boutique.
- test_echec_porte_le_file_id() : mocke gql()/_multipart(), verifie que
  TeleversementEchec porte bien le file_id quand l'echec survient APRES
  que fileCreate a deja cree le fichier cote Shopify (statut FAILED,
  timeout, ou toute autre erreur de polling). Corrige le round 1 : le
  fid n'etait recupere qu'a partir du tuple de retour normal de
  televerser(), donc invisible si televerser() levait avant de le rendre.
"""
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))
import televerser_images as ti  # noqa: E402
from televerser_images import televerser, supprimer, TeleversementEchec  # noqa: E402

TMP = Path("/tmp/ch-test-televersement.webp")


def test_televersement_reel():
    """Integration reelle : cree un fichier jetable dans Files, le supprime
    dans tous les cas (succes, assertion ratee, ou echec porte-fid)."""
    fid = None
    try:
        url, fid = televerser(TMP, "Carre de test, a supprimer")
        assert url.startswith("https://cdn.shopify.com/"), f"URL inattendue : {url}"
        # Shopify ajoute un parametre de cache-busting (?v=...) : on verifie
        # l'extension sur le chemin seul, pas sur l'URL entiere.
        assert urlparse(url).path.endswith(".webp"), f"extension perdue : {url}"
        print("ok   televersement :", url)
    except TeleversementEchec as exc:
        # televerser() a leve APRES avoir deja cree le fichier cote Shopify :
        # le fid est sur l'exception, pas sur un retour qu'on n'a jamais eu.
        fid = exc.file_id
        raise
    finally:
        if fid:
            supprimer(fid)
            print("ok   suppression")


def test_echec_porte_le_file_id():
    """Sans reseau reel : simule un statut FAILED juste apres fileCreate et
    verifie que l'exception levee porte le file_id du fichier deja cree,
    pour que l'appelant puisse le nettoyer meme sans jamais recevoir le
    tuple (url, fid) de retour normal."""
    fid_attendu = "gid://shopify/MediaImage/999999"
    reponses = [
        # stagedUploadsCreate
        {"data": {"stagedUploadsCreate": {
            "stagedTargets": [{
                "url": "https://faux-s3.example/upload",
                "resourceUrl": "https://faux-s3.example/resource",
                "parameters": [{"name": "key", "value": "x"}]}],
            "userErrors": []}}},
        # fileCreate : le fichier existe desormais cote Shopify
        {"data": {"fileCreate": {
            "files": [{"id": fid_attendu, "fileStatus": "UPLOADED", "alt": "x"}],
            "userErrors": []}}},
        # Q_STATUS : echoue directement en FAILED, aucune resilience possible
        {"data": {"node": {"fileStatus": "FAILED", "image": None}}},
    ]

    with patch.object(ti, "gql", side_effect=reponses), \
         patch.object(ti, "_multipart", return_value=None):
        try:
            ti.televerser(TMP, "peu importe")
        except TeleversementEchec as exc:
            assert exc.file_id == fid_attendu, f"file_id perdu : {exc.file_id!r}"
            assert isinstance(exc, RuntimeError), "doit rester attrapable comme RuntimeError"
            print("ok   TeleversementEchec porte le file_id :", exc.file_id)
        else:
            raise AssertionError("TeleversementEchec attendue, rien n'a ete leve")


def main():
    subprocess.run(
        ["python3", "-c",
         "from PIL import Image; Image.new('RGB',(8,8),(237,228,211)).save('%s','WEBP')" % TMP],
        check=True)
    test_televersement_reel()
    test_echec_porte_le_file_id()


if __name__ == "__main__":
    main()
