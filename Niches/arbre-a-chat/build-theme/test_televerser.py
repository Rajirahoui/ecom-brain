#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test d'integration : televerse un fichier jetable, verifie l'URL, le supprime.

Les tests :
- test_televersement_reel() : integration, touche la vraie boutique.
- test_echec_porte_le_file_id() : mocke gql()/_multipart(), verifie que
  TeleversementEchec porte bien le file_id quand l'echec survient APRES
  que fileCreate a deja cree le fichier cote Shopify (statut FAILED,
  timeout, ou toute autre erreur de polling). Corrige le round 1 : le
  fid n'etait recupere qu'a partir du tuple de retour normal de
  televerser(), donc invisible si televerser() levait avant de le rendre.
- test_controle_*() : le garde-fou de format, de poids et de cotes refuse
  hors ligne, avant tout appel reseau (constat I3).
- test_fichier_deja_en_ligne_*() : l'idempotence cote Shopify, un nom deja
  present dans Files n'est jamais renvoye (constat I5).
- test_reponse_nulle_*() : une mutation qui rend null donne le message de
  _sans_erreurs, pas un TypeError illisible.
- test_timeouts_poses() : les deux appels reseau du chantier portent un
  delai, un socket qui pend ne fige plus une vague.

Seul test_televersement_reel() touche le reseau : tout le reste mocke gql().
"""
import contextlib
import io
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent))
import shopify  # noqa: E402
import televerser_images as ti  # noqa: E402
from images_sections import GABARITS  # noqa: E402
from televerser_images import televerser, supprimer, TeleversementEchec  # noqa: E402

TMP = Path("/tmp/ch-test-televersement.webp")
# Fichiers jetables des tests hors ligne : jamais envoyes nulle part.
TMP_PNG = Path("/tmp/ch-test-televersement.png")
TMP_CARRE = Path("/tmp/ch-test-carre-1200.webp")


def _sans_reseau():
    """gql() mocke pour lever si un test hors ligne appelle le reseau."""
    return patch.object(ti, "gql", side_effect=AssertionError("appel reseau interdit ici"))


def test_televersement_reel():
    """Integration reelle : cree un fichier jetable dans Files, le supprime
    dans tous les cas (succes, assertion ratee, ou echec porte-fid).

    Aucun gabarit n'est nomme : ce fichier de 8 x 8 px ne represente aucune
    fente, il ne sert qu'a prouver le chemin reseau. Le controle de format
    et de poids s'applique quand meme, les cotes non."""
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
        # deja_en_ligne : aucun fichier de ce nom dans Files
        {"data": {"files": {"nodes": []}}},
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


def test_controle_refuse_le_png():
    """Spec 9 : PNG interdit sur ces images. Le refus est local et arrive
    avant le moindre appel reseau."""
    with _sans_reseau():
        try:
            ti.televerser(TMP_PNG, "peu importe")
        except ValueError as e:
            assert ".webp exige" in str(e), f"message inattendu : {e}"
            print("ok   controle : le PNG est refuse hors ligne")
        else:
            raise AssertionError("ValueError attendue, le PNG est passe")


def test_controle_refuse_le_poids():
    """Spec 10.5 : plafond de 250 Ko. Sur 70 fichiers etales sur plusieurs
    sessions, c'est la verification a l'oeil qui saute en premier."""
    lourd = TMP.read_bytes() + b"\x00" * (ti.POIDS_MAX + 1)
    with _sans_reseau(), patch.object(Path, "read_bytes", return_value=lourd):
        try:
            ti.televerser(TMP, "peu importe")
        except ValueError as e:
            assert "plafond 250 Ko" in str(e), f"message inattendu : {e}"
            print("ok   controle : au-dessus de 250 Ko, refuse hors ligne")
        else:
            raise AssertionError("ValueError attendue, le fichier lourd est passe")


def test_controle_refuse_les_mauvaises_cotes():
    """Un carre 1200 x 1200 envoye au gabarit bandeau part dans une fente
    qui declare width=2400 height=880 en dur : le navigateur etire."""
    with _sans_reseau():
        try:
            ti.televerser(TMP_CARRE, "peu importe", "bandeau")
        except ValueError as e:
            assert "1200 x 1200" in str(e) and "2400 x 880" in str(e), f"message inattendu : {e}"
            print("ok   controle : cotes hors du gabarit nomme, refusees hors ligne")
        else:
            raise AssertionError("ValueError attendue, les mauvaises cotes sont passees")


def test_controle_accepte_le_bon_gabarit():
    """Le meme fichier au gabarit carre passe le controle : la garde refuse
    ce qui ne tient pas, elle ne bloque pas ce qui tient."""
    ti.controler(TMP_CARRE, TMP_CARRE.read_bytes(), "carre")
    assert ti._dimensions_webp(TMP_CARRE.read_bytes()) == GABARITS["carre"]
    print("ok   controle : le carre 1200 x 1200 passe au gabarit carre")


def test_fichier_deja_en_ligne_nest_pas_renvoye():
    """Constat I5 : un nom deja present dans Files rend son URL, sans
    creer le doublon suffixe que Shopify accepterait sans rien dire."""
    url_en_ligne = "https://cdn.shopify.com/s/files/1/1/1/files/ch-test-carre-1200.webp?v=17"
    fid = "gid://shopify/MediaImage/424242"
    reponse = {"data": {"files": {"nodes": [
        {"id": "gid://shopify/MediaImage/1", "fileStatus": "READY",
         "image": {"url": "https://cdn.shopify.com/s/files/1/1/1/files/ch-autre.webp"}},
        {"id": fid, "fileStatus": "READY", "image": {"url": url_en_ligne}},
    ]}}}
    appels = []

    def _gql(query, variables=None):
        appels.append(query)
        return reponse

    with patch.object(ti, "gql", side_effect=_gql), \
         patch.object(ti, "_multipart", side_effect=AssertionError("rien ne doit etre envoye")):
        rendu = ti.televerser(TMP_CARRE, "peu importe", "carre")

    assert rendu == (url_en_ligne, fid), f"rendu inattendu : {rendu}"
    assert len(appels) == 1, f"{len(appels)} appels gql, un seul attendu (la recherche par nom)"
    assert "stagedUploadsCreate" not in appels[0], "un televersement a ete lance malgre le doublon"
    print("ok   idempotence : le nom deja dans Files rend son URL, rien n'est renvoye")


def test_fichier_absent_est_bien_televerse():
    """La recherche par nom ne doit pas confondre un homonyme partiel avec
    le fichier cherche : `filename:` est un filtre approximatif."""
    proche = {"data": {"files": {"nodes": [
        {"id": "gid://shopify/MediaImage/9", "fileStatus": "READY",
         "image": {"url": "https://cdn.shopify.com/s/files/1/1/1/files/ch-test-carre-1200_1.webp"}},
    ]}}}
    suite = [
        proche,
        {"data": {"stagedUploadsCreate": {
            "stagedTargets": [{"url": "https://faux-s3.example/upload",
                               "resourceUrl": "https://faux-s3.example/resource",
                               "parameters": []}],
            "userErrors": []}}},
        {"data": {"fileCreate": {
            "files": [{"id": "gid://shopify/MediaImage/7", "fileStatus": "UPLOADED", "alt": "x"}],
            "userErrors": []}}},
        {"data": {"node": {"fileStatus": "READY", "image": {
            "url": "https://cdn.shopify.com/s/files/1/1/1/files/ch-test-carre-1200.webp"}}}},
    ]
    with patch.object(ti, "gql", side_effect=suite), \
         patch.object(ti, "_multipart", return_value=None):
        url, fid = ti.televerser(TMP_CARRE, "peu importe", "carre")
    assert fid == "gid://shopify/MediaImage/7", f"fid inattendu : {fid}"
    assert url.endswith("ch-test-carre-1200.webp"), f"url inattendue : {url}"
    print("ok   idempotence : un homonyme suffixe n'est pas pris pour le fichier cherche")


def test_reponse_nulle_donne_un_message_lisible():
    """Une mutation qui rend null sortait de _sans_erreurs telle quelle : la
    descente n'etait gardee qu'a l'entree de chaque tour de boucle, jamais a
    sa sortie. L'appelant lisait alors `d["userErrors"]` sur None et plantait
    sur `TypeError: 'NoneType' object is not subscriptable`, au lieu du
    message que _sans_erreurs doit produire. C'est le crash le plus probable
    sur 70 appels."""
    suite = [
        {"data": {"files": {"nodes": []}}},     # deja_en_ligne : rien en ligne
        {"data": {"stagedUploadsCreate": None}},  # la mutation rend null
    ]
    with patch.object(ti, "gql", side_effect=suite), \
         patch.object(ti, "_multipart", return_value=None):
        try:
            ti.televerser(TMP_CARRE, "peu importe", "carre")
        except TypeError as e:
            raise AssertionError(f"TypeError illisible au lieu du message attendu : {e}")
        except RuntimeError as e:
            assert "champ manquant" in str(e), f"message inattendu : {e}"
            print("ok   reponse nulle : message lisible, pas de TypeError")
        else:
            raise AssertionError("RuntimeError attendue, la reponse nulle est passee")


def test_timeouts_poses():
    """Aucun appel reseau du chantier ne doit pouvoir pendre sans fin : ni
    l'Admin API de shopify.gql, ni l'envoi multipart vers la cible S3."""
    vus = {}

    class _Reponse:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return b"{}"

    with patch.object(ti.urllib.request, "urlopen",
                      side_effect=lambda req, **kw: (vus.__setitem__("envoi", kw.get("timeout")),
                                                     _Reponse())[1]):
        ti._multipart("https://faux-s3.example/upload", [], "x.webp", b"x", "image/webp")
    assert vus.get("envoi"), "l'envoi multipart part encore sans delai"

    with patch.object(shopify.urllib.request, "urlopen",
                      side_effect=lambda req, **kw: (vus.__setitem__("gql", kw.get("timeout")),
                                                     _Reponse())[1]):
        shopify.gql("{ shop { name } }")
    assert vus.get("gql"), "shopify.gql part encore sans delai"
    print(f"ok   timeouts poses : envoi {vus['envoi']} s, gql {vus['gql']} s")


def test_cli_supprimer():
    """Constat I6 : remplacer une image demande de supprimer l'ancienne, et
    supprimer() n'etait joignable que depuis du Python. Sans ce geste en
    ligne de commande, un fichier regenere sous le meme nom repart dans
    Files sous un nom suffixe et la fiche continue de servir l'ancien."""
    with patch.object(ti, "supprimer") as sup:
        code = ti.cli(["--supprimer", "gid://shopify/MediaImage/1"])
    assert code == 0, f"code de retour {code}"
    sup.assert_called_once_with("gid://shopify/MediaImage/1")
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        code = ti.cli(["--supprimer"])
    assert code == 2, "un id manquant doit rendre l'usage, pas planter"
    assert "--supprimer" in sortie.getvalue(), "l'usage ne dit pas comment supprimer"
    print("ok   ligne de commande : --supprimer appelle supprimer(), usage incomplet refuse")


def _fichiers_jetables():
    """Ecrit les trois fichiers locaux des tests. Aucun n'est televerse
    ailleurs que dans test_televersement_reel(), qui prend le 8 x 8 px."""
    subprocess.run(
        ["python3", "-c",
         "from PIL import Image;"
         "Image.new('RGB',(8,8),(237,228,211)).save('%s','WEBP');"
         "Image.new('RGB',(8,8),(237,228,211)).save('%s','PNG');"
         "Image.new('RGB',(1200,1200),(237,228,211)).save('%s','WEBP',quality=82,method=6)"
         % (TMP, TMP_PNG, TMP_CARRE)],
        check=True)


def main():
    _fichiers_jetables()
    test_televersement_reel()
    test_echec_porte_le_file_id()
    test_controle_refuse_le_png()
    test_controle_refuse_le_poids()
    test_controle_refuse_les_mauvaises_cotes()
    test_controle_accepte_le_bon_gabarit()
    test_fichier_deja_en_ligne_nest_pas_renvoye()
    test_fichier_absent_est_bien_televerse()
    test_reponse_nulle_donne_un_message_lisible()
    test_timeouts_poses()
    test_cli_supprimer()


if __name__ == "__main__":
    main()
