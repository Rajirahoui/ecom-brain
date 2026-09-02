#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comportement de porter_bandes.construire() sur la branche src/alt.

Round de correction 1 sur la tache 4 : le check textuel _porte_src() de
verif_images.py garantit que la branche existe dans le code, pas qu'elle
fait ce qu'il faut. Ce test verifie le comportement : une entree presente
dans images_urls.json pose le bon src et le bon alt sur la bonne bande ;
une entree absente laisse la bande intacte, avec son seul repli sur
l'indice de galerie. C'est ce repli qui protege les 20 fiches en ligne
tant qu'une image n'est pas televersee.

Round de correction 2, constat I7 : --handles restreint l'ecriture aux
fiches d'une vague. Sans lui, chacun des quatre appels du plan reecrit les
20 fiches et emporte au passage toute edition faite entre-temps par une
autre session.

Aucun acces reseau : produits() est monkeypatche, jamais appele pour de
vrai. images_urls.json est ecrit au chemin reel le temps du test puis
restaure a l'identique (contenu d'origine s'il existait, absence sinon) :
un vrai fichier n'est jamais ecrase.
"""
import contextlib
import json
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
import porter_bandes as pb  # noqa: E402
from images_sections import BANDES  # noqa: E402

CLE = "a1"
HANDLE = pb.HANDLES[CLE]


def _produits_synthetiques():
    """Une fiche, avec les alt recopies tels quels de la maquette a1 : c'est
    ce que ferait product.media en production si le site portait ces alt.
    Sert uniquement a faire fonctionner l'appariement par texte alternatif,
    pas la branche testee ici."""
    alts = [b["alt"] for b in pb.SPECS[CLE]["bandes"] if b["type"] != "faq"]
    return {HANDLE: {"id": "gid://shopify/Product/1", "alts": alts, "famille": "arbres"}}


@contextlib.contextmanager
def _urls_de_test(mapping):
    """Pose images_urls.json avec `mapping` le temps du bloc, restaure
    l'etat d'origine ensuite : le contenu d'origine s'il existait, son
    absence sinon. Ne perd jamais un vrai fichier."""
    existait = pb.URLS.exists()
    original = pb.URLS.read_text(encoding="utf-8") if existait else None
    try:
        pb.URLS.write_text(json.dumps(mapping, ensure_ascii=False), encoding="utf-8")
        yield
    finally:
        if existait:
            pb.URLS.write_text(original, encoding="utf-8")
        else:
            pb.URLS.unlink(missing_ok=True)


def test_entree_presente_pose_src_et_alt():
    """Le fichier de la bande 0 (a1, 0) est en ligne : elle doit recevoir
    le src CDN et l'alt de la maquette (BANDES), pas l'alt du site qui a
    servi a l'appariement. Les bandes 1 et 2, absentes de la table de
    test, gardent leur seul repli sur l'indice de galerie. Si `pos` se
    decale d'un cran dans porter_bandes.construire(), c'est la bande 1
    qui recevrait le src a la place de la bande 0 : ce test le detecte."""
    fichier0, _, alt0 = BANDES[(CLE, 0)]
    url_attendue = "https://cdn.shopify.com/files/test-ch-a1-deux-chats.webp"

    with patch.object(pb, "produits", return_value=_produits_synthetiques()):
        prods = pb.produits()

    # construire() boucle sur tout SPECS ; on la restreint a la seule fiche
    # synthetique pour ne pas exiger un produit pour les 20 autres cles.
    with patch.object(pb, "SPECS", {CLE: pb.SPECS[CLE]}), _urls_de_test({fichier0: url_attendue}):
        bandes, rates = pb.construire(prods)[HANDLE]

    assert not rates, f"appariement rate de facon inattendue : {rates}"

    assert bandes[0].get("src") == url_attendue, f"src manquant ou faux sur la bande 0 : {bandes[0]}"
    assert bandes[0].get("alt") == alt0, f"alt de la bande 0 n'est pas celui de la maquette : {bandes[0]}"
    assert "image" in bandes[0], "le repli sur l'indice de galerie doit rester pose meme avec un src"

    for i in (1, 2):
        assert "src" not in bandes[i], f"bande {i} : src pose alors qu'aucune entree ne la couvre, pos decale ?"
        assert "image" in bandes[i], f"bande {i} : le repli sur l'indice de galerie a disparu"

    print("ok   entree presente : src et alt corrects sur la bonne bande, le reste sans src")


def test_aucune_entree_ne_pose_de_src():
    """images_urls.json vide : aucune bande ne recoit de src, le repli sur
    l'indice de galerie continue seul de porter les 20 fiches en ligne
    tant qu'aucune image n'est televersee. C'est le comportement voulu par
    la tache 4 tant qu'aucun fichier n'est dans la table."""
    with patch.object(pb, "produits", return_value=_produits_synthetiques()):
        prods = pb.produits()

    with patch.object(pb, "SPECS", {CLE: pb.SPECS[CLE]}), _urls_de_test({}):
        bandes, rates = pb.construire(prods)[HANDLE]

    assert not rates, f"appariement rate de facon inattendue : {rates}"
    for i, b in enumerate(bandes):
        assert "src" not in b, f"bande {i} : src pose sans aucune entree disponible : {b}"
    for i in (0, 1, 2):
        assert "image" in bandes[i], f"bande {i} : le repli sur l'indice de galerie a disparu"

    print("ok   aucune entree : aucune bande ne recoit de src, le repli tient")


def test_handles_accepte_cle_et_handle():
    """Le filtre nomme une fiche par sa cle de maquette ou par son handle :
    la revue et le plan emploient l'un pour l'autre."""
    assert pb.cles_demandees(["--ecrire"]) is None, "sans le filtre, aucune restriction"
    assert pb.cles_demandees(["--handles=a1,g3"]) == {"a1", "g3"}
    assert pb.cles_demandees([f"--handles={pb.HANDLES['m3']}"]) == {"m3"}
    assert pb.cles_demandees(["--handles=a1, g3 ,a1"]) == {"a1", "g3"}, "espaces et doublons"
    for mauvais in ("--handles=zz", "--handles=", "--handles=a1,inconnu"):
        try:
            pb.cles_demandees([mauvais])
        except SystemExit:
            pass
        else:
            raise AssertionError(f"{mauvais} aurait du etre refuse")
    print("ok   --handles : cle ou handle, refus net sur un nom inconnu")


def test_construire_ne_sort_que_les_fiches_filtrees():
    """Ce qui n'est pas construit n'est pas ecrit : c'est le filtre qui
    empeche une vague de reecrire les 20 fiches. Deux maquettes sont
    disponibles, une seule est demandee, une seule doit sortir."""
    autre = "g3"
    alts = {h: [b["alt"] for b in pb.SPECS[c]["bandes"] if b["type"] != "faq"]
            for c, h in ((CLE, HANDLE), (autre, pb.HANDLES[autre]))}
    prods = {h: {"id": f"gid://shopify/Product/{i}", "alts": a, "famille": "arbres"}
             for i, (h, a) in enumerate(alts.items())}

    deux = {CLE: pb.SPECS[CLE], autre: pb.SPECS[autre]}
    with patch.object(pb, "SPECS", deux):
        entier = pb.construire(prods)
        filtre = pb.construire(prods, {CLE})

    assert set(entier) == {HANDLE, pb.HANDLES[autre]}, f"sans filtre : {sorted(entier)}"
    assert set(filtre) == {HANDLE}, f"avec filtre : {sorted(filtre)}"
    print("ok   --handles : seule la fiche demandee est construite, donc ecrite")


def main():
    test_entree_presente_pose_src_et_alt()
    test_aucune_entree_ne_pose_de_src()
    test_handles_accepte_cle_et_handle()
    test_construire_ne_sort_que_les_fiches_filtrees()


if __name__ == "__main__":
    main()
