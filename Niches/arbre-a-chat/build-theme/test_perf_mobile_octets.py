#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests des patches de la passe perf mobile.

Aucun reseau : chaque test passe une chaine a appliquer() et lit ce qui sort.
Chaque patch est verifie idempotent, parce que le script sera relance.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from perf_mobile_octets import appliquer, BASCULE, reintroduites  # noqa: E402


def test_appliquer_rend_le_contenu_inchange_si_aucun_patch_ne_vise_le_fichier():
    avant = '<div>rien a voir</div>'
    apres, n = appliquer('sections/ch-panier.liquid', avant)
    assert apres == avant
    assert n == 0


def test_le_mega_menu_passe_en_lazy_et_la_relance_ne_change_plus_rien():
    avant = (
        '<img src="{{ product.featured_image | image_url: width: 400 }}" alt="x" '
        'loading="eager" decoding="async" fetchpriority="low" width="400" height="180">\n'
        '<img src="{{ img_ambiance }}" alt="y" loading="eager" decoding="async" fetchpriority="low">\n'
        '<img src="{{ ch_reco.featured_image | image_url: width: 300 }}" alt="z" loading="lazy">'
    )
    apres, n = appliquer('snippets/ch-mega-panneau.liquid', avant)
    assert n == 2
    assert 'loading="eager"' not in apres
    assert apres.count('loading="lazy"') == 3
    encore, n2 = appliquer('snippets/ch-mega-panneau.liquid', apres)
    assert n2 == 0 and encore == apres


def test_les_deux_images_du_tiroir_recoivent_lazy_sans_toucher_aux_autres():
    avant = (
        '<img decoding="async" width="1122" height="1402" src="https://cdn.shopify.com/a.png?v=1&width=1122" '
        'srcset="https://cdn.shopify.com/a.png?v=1&width=358 358w" sizes="(max-width: 989px) 358px, 604px" alt="A">\n'
        '<img decoding="async" width="716" height="716" src="https://cdn.shopify.com/b.png?v=1&width=716" '
        'srcset="https://cdn.shopify.com/b.png?v=1&width=267 267w" sizes="(max-width: 989px) 358px, 267px" alt="B">\n'
        '<img src="https://cdn.shopify.com/c.jpg?v=1&width=600" alt="C" loading="lazy" decoding="async" width="600" height="400">'
    )
    apres, n = appliquer('sections/ch-header.liquid', avant)
    assert n == 2
    assert apres.count('loading="lazy"') == 3
    assert apres.startswith('<img loading="lazy" decoding="async" width="1122"')
    encore, n2 = appliquer('sections/ch-header.liquid', apres)
    assert n2 == 0 and encore == apres


def test_le_tiroir_ne_touche_pas_une_balise_deja_lazy_ni_une_balise_sans_decoding():
    avant = (
        '<img src="logo.svg" alt="logo" width="120" height="30">\n'
        '<img decoding="async" loading="lazy" src="deja.png" alt="deja">'
    )
    apres, n = appliquer('sections/ch-header.liquid', avant)
    assert n == 0 and apres == avant


def test_la_bascule_est_posee_en_premiere_ligne_et_une_seule_fois():
    avant = (
        '<div class="ch-root">\n'
        '<div class="ch-mob">mobile</div>\n'
        '<div class="ch-desk">desktop</div>\n'
        '</div>\n'
        '<style>\n.ch-root .ch-mob { display: none; }\n'
        '@media (max-width: 767px) { .ch-root .ch-desk { display: none; } .ch-root .ch-mob { display: block; } }\n</style>\n'
    )
    apres, n = appliquer('sections/ch-accueil.liquid', avant)
    assert n == 1
    assert apres.startswith(BASCULE)
    assert apres.endswith(avant)
    encore, n2 = appliquer('sections/ch-accueil.liquid', apres)
    assert n2 == 0 and encore == apres


def test_une_section_sans_bascule_nest_pas_touchee():
    avant = '<div class="ch-root">\n<p>pas de branche</p>\n</div>\n'
    apres, n = appliquer('sections/ch-panier.liquid', avant)
    assert n == 0 and apres == avant


def test_une_section_listee_mais_sans_la_regle_nest_pas_touchee():
    avant = '<div class="ch-root">\n<p>pas de branche</p>\n</div>\n'
    apres, n = appliquer('sections/ch-blog.liquid', avant)
    assert n == 0 and apres == avant


def test_une_bande_a_image_dediee_recoit_une_largeur_et_son_jeu_de_sources():
    avant = (
        "  {%- if b.src != blank -%}\n"
        "    {%- assign im_large = b.src -%}\n"
        "    {%- assign im_carre = b.src -%}\n"
        "    {%- assign im_alt = b.alt -%}\n"
    )
    apres, n = appliquer('sections/ch-fiche-socle.liquid', avant)
    assert n == 2
    assert "assign im_large = b.src | append: '&width=1600'" in apres
    assert "assign im_carre = b.src | append: '&width=1200'" in apres
    assert "capture im_large_set" in apres
    assert "capture im_carre_set" in apres
    encore, n2 = appliquer('sections/ch-fiche-socle.liquid', apres)
    assert n2 == 0 and encore == apres


def test_les_balises_du_socle_consomment_les_jeux_de_sources():
    avant = (
        '{% if im_large != blank %}<img src="{{ im_large }}" alt="{{ im_alt | escape }}" loading="lazy" class="ch-so-large">{% endif %}\n'
        '{% if im_carre != blank %}<img src="{{ im_carre }}" alt="{{ im_alt | escape }}" loading="lazy" class="ch-so-carre">{% endif %}\n'
        '{% if im_carre != blank %}<img src="{{ im_carre }}" alt="{{ im_alt | escape }}" loading="lazy" class="ch-so-carre">{% endif %}'
    )
    apres, n = appliquer('sections/ch-fiche-socle.liquid', avant)
    assert n == 3
    assert apres.count('srcset="{{ im_large_set }}"') == 1
    assert apres.count('srcset="{{ im_carre_set }}"') == 2
    assert apres.count('sizes="(max-width: 767px) 100vw, 1280px"') == 1
    assert apres.count('sizes="(max-width: 767px) 100vw, 640px"') == 2
    encore, n2 = appliquer('sections/ch-fiche-socle.liquid', apres)
    assert n2 == 0 and encore == apres


PACK = 'https://cdn.shopify.com/s/files/1/1028/6730/4831/files/chatelier-massif-01-packshot.png?v=1788034677'


def test_le_packshot_du_guide_est_dimensionne_et_lazy():
    avant = (
        '<img src="%s" alt="Le Massif" style="width: 190px; height: 190px; object-fit: cover;">\n'
        '<img src="%s" alt="Le Massif" style="width: 100%%; height: 200px; object-fit: cover;">'
    ) % (PACK, PACK)
    apres, n = appliquer('sections/ch-guide7.liquid', avant)
    assert n == 2
    assert apres.count('loading="lazy"') == 2
    assert '&width=380' in apres and '&width=800' in apres
    encore, n2 = appliquer('sections/ch-guide7.liquid', apres)
    assert n2 == 0 and encore == apres


def test_le_garde_refuse_une_phrase_que_le_patch_introduit():
    avant = '<p>texte propre</p>'
    apres = '<p>texte propre, en sourcing</p>'
    assert reintroduites(avant, apres, ['en sourcing']) == ['en sourcing']


def test_le_garde_laisse_passer_une_phrase_deja_presente_avant_le_patch():
    avant = '<p>{% if x %}a{% else %}en sourcing{% endif %}</p>'
    apres = '<style>bascule</style>\n' + avant
    assert reintroduites(avant, apres, ['en sourcing']) == []


def test_le_garde_compte_les_occurrences_pas_seulement_la_presence():
    avant = '<p>en sourcing</p>'
    apres = '<p>en sourcing</p><p>en sourcing</p>'
    assert reintroduites(avant, apres, ['en sourcing']) == ['en sourcing']


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
