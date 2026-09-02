#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Televerse une image vers Shopify Files et rend son URL CDN definitive.

Files, pas product.media : un fichier verse dans un produit apparaitrait
dans le carrousel, et le carrousel est hors perimetre.

Usage bibliotheque :
    from televerser_images import televerser
    url, fid = televerser(Path("ch-a1-deux-chats.webp"), "Deux chats sur l'arbre")

Usage ligne de commande :
    python3 televerser_images.py <fichier> "<texte alternatif>"
"""
import json
import mimetypes
import sys
import time
import urllib.request
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

M_STAGED = """
mutation($input: [StagedUploadInput!]!) {
  stagedUploadsCreate(input: $input) {
    stagedTargets { url resourceUrl parameters { name value } }
    userErrors { field message }
  }
}"""

M_CREATE = """
mutation($files: [FileCreateInput!]!) {
  fileCreate(files: $files) {
    files { id fileStatus alt }
    userErrors { field message }
  }
}"""

M_DELETE = """
mutation($ids: [ID!]!) {
  fileDelete(fileIds: $ids) { deletedFileIds userErrors { field message } }
}"""

Q_STATUS = """
query($id: ID!) {
  node(id: $id) {
    ... on MediaImage { fileStatus image { url width height } }
  }
}"""


class TeleversementEchec(RuntimeError):
    """RuntimeError qui porte l'id Shopify d'un fichier deja cree.

    Levee uniquement quand fileCreate a reussi mais que la suite echoue
    (statut FAILED, timeout de 120 s, ou toute autre erreur pendant
    l'attente du statut READY) : a ce stade le fichier existe deja cote
    Shopify. L'appelant recupere l'id via l'attribut file_id et nettoie
    avec supprimer(exc.file_id), meme s'il n'a jamais recu le tuple
    (url, fid) que rend televerser() en cas de succes.
    """

    def __init__(self, message, file_id):
        super().__init__(message)
        self.file_id = file_id


def _sans_erreurs(reponse, chemin_data):
    """Verifie qu'une reponse gql() est exploitable, leve RuntimeError sinon.

    gql() ne leve jamais sur une erreur GraphQL : elle rend le corps tel
    quel. Une reponse avec des `errors` de premier niveau ou un `data` a
    None plante sinon sur un KeyError illisible plus loin dans le code.
    chemin_data est la suite de cles a descendre dans reponse["data"].
    """
    if reponse.get("errors"):
        raise RuntimeError(f"erreur GraphQL : {reponse['errors']}")
    data = reponse.get("data")
    if data is None:
        raise RuntimeError(f"reponse sans data : {reponse}")
    for cle in chemin_data:
        if data is None:
            raise RuntimeError(f"champ manquant dans data : {chemin_data}")
        data = data.get(cle) if isinstance(data, dict) else None
    return data


def _multipart(url, champs, nom_fichier, octets, mime):
    """POST multipart/form-data vers la cible S3 de Shopify, sans dependance."""
    limite = uuid.uuid4().hex
    corps = b""
    for cle, val in champs:
        corps += (f"--{limite}\r\n"
                  f'Content-Disposition: form-data; name="{cle}"\r\n\r\n'
                  f"{val}\r\n").encode()
    corps += (f"--{limite}\r\n"
              f'Content-Disposition: form-data; name="file"; filename="{nom_fichier}"\r\n'
              f"Content-Type: {mime}\r\n\r\n").encode()
    corps += octets + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(
        url, data=corps,
        headers={"Content-Type": f"multipart/form-data; boundary={limite}"})
    with urllib.request.urlopen(req) as r:
        if r.status not in (200, 201, 204):
            raise RuntimeError(f"televersement refuse : {r.status}")


def televerser(chemin: Path, alt: str):
    """Rend (url_cdn, file_id). Leve RuntimeError si Shopify refuse.

    Si l'echec survient apres que fileCreate a deja reussi, l'exception
    levee est une TeleversementEchec (sous-classe de RuntimeError) qui
    porte le file_id du fichier orphelin, pour permettre a l'appelant de
    le nettoyer meme quand il n'a jamais recu le tuple de retour normal.
    """
    chemin = Path(chemin)
    octets = chemin.read_bytes()
    mime = mimetypes.guess_type(chemin.name)[0] or "image/webp"

    r = gql(M_STAGED, {"input": [{
        "filename": chemin.name, "mimeType": mime,
        "resource": "FILE", "httpMethod": "POST"}]})
    d = _sans_erreurs(r, ["stagedUploadsCreate"])
    err = d["userErrors"]
    if err:
        raise RuntimeError(f"stagedUploadsCreate : {err}")
    cible = d["stagedTargets"][0]

    _multipart(cible["url"],
               [(p["name"], p["value"]) for p in cible["parameters"]],
               chemin.name, octets, mime)

    r = gql(M_CREATE, {"files": [{
        "originalSource": cible["resourceUrl"],
        "contentType": "IMAGE", "alt": alt}]})
    d = _sans_erreurs(r, ["fileCreate"])
    err = d["userErrors"]
    if err:
        raise RuntimeError(f"fileCreate : {err}")
    fid = d["files"][0]["id"]

    # A partir d'ici le fichier existe deja cote Shopify : toute erreur
    # pendant l'attente doit porter fid pour que l'appelant puisse le
    # nettoyer, meme s'il n'a jamais recu le tuple (url, fid) de retour.
    try:
        for _ in range(60):
            r = gql(Q_STATUS, {"id": fid})
            n = _sans_erreurs(r, ["node"])
            if n and n.get("fileStatus") == "READY":
                return n["image"]["url"], fid
            if n and n.get("fileStatus") == "FAILED":
                raise RuntimeError(f"traitement echoue pour {chemin.name}")
            time.sleep(2)
        raise RuntimeError(f"toujours pas READY apres 120 s : {chemin.name}")
    except Exception as exc:
        raise TeleversementEchec(str(exc), fid) from exc


def supprimer(file_id: str):
    r = gql(M_DELETE, {"ids": [file_id]})
    d = _sans_erreurs(r, ["fileDelete"])
    err = d["userErrors"]
    if err:
        raise RuntimeError(f"fileDelete : {err}")


if __name__ == "__main__":
    url, fid = televerser(Path(sys.argv[1]), sys.argv[2])
    print(json.dumps({"url": url, "id": fid}, ensure_ascii=False))
