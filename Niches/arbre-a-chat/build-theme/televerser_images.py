#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Televerse une image vers Shopify Files et rend son URL CDN definitive.

Files, pas product.media : un fichier verse dans un produit apparaitrait
dans le carrousel, et le carrousel est hors perimetre.

Usage bibliotheque :
    from televerser_images import televerser
    url, fid = televerser(Path("ch-a1-deux-chats.webp"), "Deux chats sur l'arbre",
                          gabarit="bandeau")

Usage ligne de commande :
    python3 televerser_images.py <fichier> "<texte alternatif>" [gabarit]
    python3 televerser_images.py --supprimer gid://shopify/MediaImage/123
"""
import json
import mimetypes
import sys
import time
import urllib.request
import uuid
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from images_sections import GABARITS  # noqa: E402

# Spec 10.5 : aucun fichier de section au-dessus de 250 Ko.
POIDS_MAX = 250 * 1024
# Un socket qui pend fige une vague sans signal : chaque envoi porte un delai.
DELAI_ENVOI = 120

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

Q_PAR_NOM = """
query($q: String!) {
  files(first: 20, query: $q) {
    nodes { id fileStatus ... on MediaImage { image { url } } }
  }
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
    if data is None:
        # La derniere descente n'etait pas gardee : un noeud rendu a None par
        # Shopify sortait tel quel, et l'appelant plantait sur un TypeError
        # illisible au lieu du message que cette fonction doit produire.
        raise RuntimeError(f"champ manquant dans data : {chemin_data}")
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
    with urllib.request.urlopen(req, timeout=DELAI_ENVOI) as r:
        if r.status not in (200, 201, 204):
            raise RuntimeError(f"televersement refuse : {r.status}")


def _dimensions_webp(octets):
    """(largeur, hauteur) d'un WebP, lues dans l'en-tete RIFF, sans dependance.

    Les trois formes de chunk qu'un encodeur WebP peut produire portent les
    cotes a trois endroits differents. Leve RuntimeError si l'en-tete n'est
    pas lisible, jamais un silence : un fichier qu'on ne sait pas mesurer ne
    doit pas passer pour conforme.
    """
    if len(octets) < 30 or octets[:4] != b"RIFF" or octets[8:12] != b"WEBP":
        raise RuntimeError("en-tete RIFF/WEBP absent")
    chunk = octets[12:16]
    if chunk == b"VP8 ":
        if octets[23:26] != b"\x9d\x01\x2a":
            raise RuntimeError("code de synchro VP8 absent")
        return (int.from_bytes(octets[26:28], "little") & 0x3FFF,
                int.from_bytes(octets[28:30], "little") & 0x3FFF)
    if chunk == b"VP8L":
        if octets[20] != 0x2F:
            raise RuntimeError("signature VP8L absente")
        bits = int.from_bytes(octets[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if chunk == b"VP8X":
        return (int.from_bytes(octets[24:27], "little") + 1,
                int.from_bytes(octets[27:30], "little") + 1)
    raise RuntimeError(f"chunk WebP inconnu : {chunk!r}")


def controler(chemin: Path, octets: bytes, gabarit=None):
    """Refuse un fichier qui ne tient pas la spec, avant tout appel reseau.

    Trois refus, dans cet ordre :
    - extension autre que .webp : la spec 9 interdit le PNG sur ces images
    - au-dessus de 250 Ko : plafond de poids du gate, spec 10.5
    - cotes differentes du gabarit nomme : la fente declare ses cotes en dur

    `gabarit` est nomme par l'appelant, jamais deduit du fichier. Une
    deduction ferait passer pour valide un bandeau 2400 x 880 pose dans une
    fente carree : les cotes seraient celles d'un gabarit connu, mais pas
    celui de la fente. Les gestes de vague le nomment toujours.

    Leve ValueError : le refus est local, il ne vient pas de Shopify.
    """
    if chemin.suffix.lower() != ".webp":
        raise ValueError(
            f"{chemin.name} : extension {chemin.suffix or 'absente'}, .webp exige (spec 9)")
    if len(octets) > POIDS_MAX:
        raise ValueError(
            f"{chemin.name} : {len(octets) // 1024} Ko, plafond {POIDS_MAX // 1024} Ko (spec 10.5)")
    if gabarit is None:
        return
    if gabarit not in GABARITS:
        raise ValueError(
            f"{chemin.name} : gabarit inconnu {gabarit!r}, connus {sorted(GABARITS)}")
    attendu = GABARITS[gabarit]
    trouve = _dimensions_webp(octets)
    if trouve != attendu:
        raise ValueError(
            f"{chemin.name} : {trouve[0]} x {trouve[1]}, "
            f"le gabarit {gabarit} exige {attendu[0]} x {attendu[1]}")


def deja_en_ligne(nom):
    """(url, id) du fichier de Files qui porte exactement ce nom, sinon None.

    images_urls.json est le journal local des vagues, pas une reservation
    cote Shopify. Un processus tue entre le retour READY et l'ecriture du
    journal, ou un journal perdu, relanceraient un envoi que Shopify
    accepterait sous un nom suffixe : l'orphelin resterait dans Files et
    rien ne le verrait. On demande donc a Files avant d'envoyer.

    Le journal voisin cdn_urls.json a la meme forme mais porte les images du
    build historique du theme, pas les fichiers de section de ce chantier.
    Les deux ne se melangent jamais.

    Le filtre `filename:` de Shopify est approximatif : le nom exact est
    reverifie sur le chemin de l'URL rendue.
    """
    r = gql(Q_PAR_NOM, {"q": f"filename:{nom}"})
    for n in _sans_erreurs(r, ["files", "nodes"]):
        url = (n.get("image") or {}).get("url")
        if not url or urlparse(url).path.rsplit("/", 1)[-1] != nom:
            continue
        if n.get("fileStatus") != "READY":
            raise RuntimeError(
                f"{nom} existe deja dans Files, statut {n.get('fileStatus')} : "
                "le traiter a la main plutot que d'en creer un doublon suffixe")
        return url, n["id"]
    return None


def televerser(chemin: Path, alt: str, gabarit=None):
    """Rend (url_cdn, file_id). Leve RuntimeError si Shopify refuse.

    Le fichier passe d'abord controler() : format, poids et, quand le
    gabarit est nomme, cotes. Un refus leve ValueError avant tout reseau.

    Puis deja_en_ligne() : si Files porte deja ce nom de fichier, son URL
    est rendue telle quelle et rien n'est envoye. Deux relances de la meme
    vague ne creent donc pas deux fichiers.

    Si l'echec survient apres que fileCreate a deja reussi, l'exception
    levee est une TeleversementEchec (sous-classe de RuntimeError) qui
    porte le file_id du fichier orphelin, pour permettre a l'appelant de
    le nettoyer meme quand il n'a jamais recu le tuple de retour normal.
    """
    chemin = Path(chemin)
    octets = chemin.read_bytes()
    controler(chemin, octets, gabarit)
    mime = mimetypes.guess_type(chemin.name)[0] or "image/webp"

    deja = deja_en_ligne(chemin.name)
    if deja:
        return deja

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


def cli(argv):
    """Televerse un fichier, ou supprime un fichier deja en ligne.

    Usage :
        python3 televerser_images.py <fichier> "<texte alternatif>" [gabarit]
        python3 televerser_images.py --supprimer gid://shopify/MediaImage/123

    La suppression sert la procedure de remplacement d'une image : sans
    elle, un fichier regenere sous le meme nom repart dans Files sous un
    nom suffixe et la fiche continue de servir l'ancien.
    """
    if argv[:1] == ["--supprimer"]:
        if len(argv) != 2:
            print(cli.__doc__)
            return 2
        supprimer(argv[1])
        print(json.dumps({"supprime": argv[1]}, ensure_ascii=False))
        return 0
    if len(argv) not in (2, 3):
        print(cli.__doc__)
        return 2
    url, fid = televerser(Path(argv[0]), argv[1], argv[2] if len(argv) > 2 else None)
    print(json.dumps({"url": url, "id": fid}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(cli(sys.argv[1:]))
