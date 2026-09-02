#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le gate de decouplage de verif_images sait dire non.

Constat I1 : la spec 10.3 exige qu'un check echoue si une bande sert
encore product.media sur une fiche migree. Aucun des 24 checks de
verif_fiche.py ne parlait de product.media, et verif_images.py faisait
l'inverse en s'assurant que le repli survivait dans le source.

Le check `_decouplage` de verif_images.py lit la boutique : il ne peut
rien prouver hors ligne, et il ne fait rien tant qu'aucune image n'est
televersee. Ses deux fonctions pures, elles, se testent sans reseau, et
ce sont elles qui portent la decision. Aucun test ici ne touche Shopify.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verif_images import bandes_de_socle, est_migree, images_hors_src  # noqa: E402

DEDIEE = "https://cdn.shopify.com/s/files/1/1/1/files/ch-a1-deux-chats.webp?v=17"
CARRE = "https://cdn.shopify.com/s/files/1/1/1/files/ch-a1-matieres.webp?v=17"
EMPRISE = "https://cdn.shopify.com/s/files/1/1/1/files/ch-a1-emprise.webp?v=17"
# Une slide de carrousel servie par le repli : c'est exactement ce que le
# gate doit voir.
SLIDE = "https://cdn.shopify.com/s/files/1/1/1/files/chatelier-massif-04-avis.png?v=9&width=2400"


def _bande(type_, src=None):
    b = {"type": type_, "kicker": "K", "titre": "T", "image": 0}
    if src:
        b["src"] = src
    return b


def _img(url, classe):
    return (f'<img src="{url}" alt="peu importe" width="1200" height="1200" '
            f'loading="lazy" class="{classe}">')


def test_bandes_de_socle_ignore_faq_et_signature():
    """Seuls colonnes, texte_image et image_texte rendent une fente d'image."""
    bandes = [_bande("colonnes"), _bande("texte_image"), _bande("image_texte"),
              {"type": "faq", "questions": []}, {"type": "signature", "titre": "x"}]
    assert [b["type"] for b in bandes_de_socle(bandes)] == \
        ["colonnes", "texte_image", "image_texte"]
    print("ok   bandes de socle : faq et signature ecartees")


def test_est_migree():
    """Une fiche n'est migree que si TOUTES ses bandes a image portent un src.
    A moitie pourvue, elle vit encore du repli et le gate ne la juge pas."""
    complete = [_bande("colonnes", DEDIEE), _bande("texte_image", CARRE),
                _bande("image_texte", EMPRISE), {"type": "faq", "questions": []}]
    moitie = [_bande("colonnes", DEDIEE), _bande("texte_image"), _bande("image_texte")]
    assert est_migree(complete), "une fiche entierement pourvue doit compter comme migree"
    assert not est_migree(moitie), "une fiche a moitie pourvue n'est pas migree"
    assert not est_migree([{"type": "faq", "questions": []}]), \
        "une fiche sans bande a image ne peut pas etre migree"
    print("ok   est_migree : entiere oui, a moitie non")


def test_une_slide_de_carrousel_est_vue():
    """Le cas que le gate existe pour attraper : les trois bandes portent un
    src, mais la fente carree du milieu rend encore une slide de galerie.
    Sans cette detection, une fiche migree continue de servir du carrousel
    recadre et rien ne le dit."""
    bandes = [_bande("colonnes", DEDIEE), _bande("texte_image", CARRE),
              _bande("image_texte", EMPRISE)]
    html = ("<main>" + _img(DEDIEE, "ch-so-large") + _img(SLIDE, "ch-so-carre")
            + _img(EMPRISE, "ch-so-carre") + "</main>")
    fautes = images_hors_src(bandes, html)
    assert fautes == [SLIDE], f"la slide de carrousel n'a pas ete vue : {fautes}"
    print("ok   decouplage : une slide de carrousel dans une fente est vue")


def test_une_fiche_propre_ne_leve_rien():
    """Le gate ne doit pas crier sur une fiche correctement migree, et le
    parametre ?v= de Shopify ne doit pas suffire a faire une difference :
    la comparaison porte sur le chemin de l'URL."""
    bandes = [_bande("colonnes", DEDIEE), _bande("texte_image", CARRE),
              _bande("image_texte", EMPRISE)]
    html = ("<main>" + _img(DEDIEE.replace("?v=17", "?v=88"), "ch-so-large")
            + _img(CARRE, "ch-so-carre") + _img(EMPRISE, "ch-so-carre") + "</main>")
    assert images_hors_src(bandes, html) == [], "faux positif sur une fiche propre"
    print("ok   decouplage : une fiche propre ne leve rien, le ?v= ne compte pas")


def main():
    test_bandes_de_socle_ignore_faq_et_signature()
    test_est_migree()
    test_une_slide_de_carrousel_est_vue()
    test_une_fiche_propre_ne_leve_rien()


if __name__ == "__main__":
    main()
