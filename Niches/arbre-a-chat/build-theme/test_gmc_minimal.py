#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fonctions pures de gmc_minimal.py sur des fixtures qui reproduisent la forme
exacte des cinq fichiers du theme (relevee sur le live le 14/09 a 19 h).
Se lance seul (python3 test_gmc_minimal.py) ou sous pytest."""
import sys
from contextlib import contextmanager

from gmc_minimal import (fin_element, retirer_elements, retirer_if_autour_label,
                         remplacer, transformer, FICHIERS, PLAFOND_LIGNES)


@contextmanager
def raises(exc, match=None):
    try:
        yield
    except exc as e:
        assert match is None or match in str(e), f"message {str(e)!r} sans {match!r}"
        return
    raise AssertionError(f"{exc.__name__} attendue, rien leve")


FICHE = """avant
      <div data-ch-bloc="formules">
        {%- render 'ch-formules', product: product, section: section, instance: 'desk' -%}
      </div>
      <form method="post" action="/cart/add" class="ch-add-form">
        <input type="hidden" name="id" class="ch-var-input" value="1">
        {%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}
        <label data-ch-bloc="bump" style="x">
          <input type="checkbox" class="ch-bump" data-variant="2">
          <span><span>Ajouter l'herbe</span></span>
        </label>
        {%- endif -%}
        <button data-ch-bloc="achat" type="submit">Ajouter</button>
      </form>
    <div data-ch-bloc="formules">
      {%- render 'ch-formules', product: product, section: section, instance: 'mob' -%}
    </div>
    <form method="post" action="/cart/add" class="ch-add-form">
      <input type="hidden" name="id" class="ch-var-input" value="1">
      {%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}
      <label data-ch-bloc="bump" style="y">
        <input type="checkbox" class="ch-bump" data-variant="2">
      </label>
      {%- endif -%}
      <button data-ch-bloc="achat" type="submit">Ajouter</button>
    </form>
apres
"""


def test_fin_element_equilibre_les_div_imbriques():
    t = '<div a><div b>x</div><div c></div></div>fin'
    assert t[fin_element(t, 0, "div"):] == "fin"


def test_fin_element_refuse_un_element_jamais_ferme():
    with raises(ValueError):
        fin_element("<div><div></div>", 0, "div")


def test_retirer_elements_affirme_le_compte():
    with raises(ValueError, match="1 occurrence"):
        retirer_elements('<div data-x="1">a</div>', '<div data-x="1">', "div", 2)


def test_retirer_elements_contenant_ne_touche_que_la_cible():
    t = '<div class="l">un</div><div class="l">guide offert</div><div class="l">trois</div>'
    r = retirer_elements(t, '<div class="l">', "div", 1, contenant="guide")
    assert r == '<div class="l">un</div><div class="l">trois</div>'


def test_transformer_fiche_produit_retire_formules_et_bump():
    r = transformer("sections/ch-fiche-produit.liquid", FICHE)
    assert 'data-ch-bloc="formules"' not in r
    assert "render 'ch-formules'" not in r
    assert 'data-ch-bloc="bump"' not in r
    assert 'class="ch-bump"' not in r
    assert "herbe_v.available" not in r
    assert r.count('data-ch-bloc="achat"') == 2
    assert r.count('name="id"') == 2
    assert r.startswith("avant") and r.rstrip().endswith("apres")


def test_transformer_fiche_produit_refuse_un_compte_inattendu():
    # le bloc mobile perd son attribut : une seule ouverture au lieu de deux
    casse = FICHE.replace('    <div data-ch-bloc="formules">\n      {%- render', '    <div>\n      {%- render', 1)
    assert casse != FICHE
    with raises(ValueError, match="1 occurrence"):
        transformer("sections/ch-fiche-produit.liquid", casse)


def test_retirer_if_autour_label_refuse_du_contenu_entre_label_et_endif():
    t = "{% if x %}\n<label>a</label>\n<b>intrus</b>\n{% endif %}"
    with raises(ValueError, match="endif"):
        retirer_if_autour_label(t, "{% if x %}", "{% endif %}", 1)


MASSIF = """a
      <div data-ch-bloc="formules">
        {%- render 'ch-formules', product: product, section: section, instance: 'desk' -%}
      </div>

      <!-- Bump -->
      {% if herbe_v and herbe_v.available %}
      <label style="b">
        <input type="checkbox" class="ch-bump" data-variant="2">
        <span>x</span>
      </label>
      {% endif %}

      <div style="c">
        <form method="post" action="/cart/add" class="ch-add-form"><input type="hidden" name="id" value="1"></form>
      <div data-ch-bloc="formules">
        {%- render 'ch-formules', product: product, section: section, instance: 'mob' -%}
      </div>

      <!-- Bump -->
      {% if herbe_v and herbe_v.available %}
      <label style="d">
        <input type="checkbox" class="ch-bump" data-variant="2">
      </label>
      {% endif %}

      <!-- Achat -->
z
"""


def test_transformer_massif_retire_les_deux_bumps_avec_leur_ancre():
    r = transformer("sections/ch-fiche.liquid", MASSIF)
    assert "<!-- Bump -->" not in r
    assert "herbe_v.available" not in r
    assert 'class="ch-bump"' not in r
    assert 'data-ch-bloc="formules"' not in r
    assert "<!-- Achat -->" in r and 'class="ch-add-form"' in r


HEADER = """x
    <div style="position: relative; height: 96px; overflow: hidden; flex-shrink: 0;">
      <img src="s.jpg" alt="Arbre">
      <div style="position: absolute; inset: 0;"></div>
      <div style="position: relative; height: 100%;">
        <div style="font-size: 15px;">Chaque arbre = <a href="/pages/guide-7-premiers-jours">le guide des 7 premiers jours offert</a></div>
        <div style="display: flex;">
          <span style="font-size: 12px;">Lisible en ligne, envoyé avec chaque arbre</span>
        </div>
      </div>
    </div>
    <div style="padding: 14px 24px 12px 24px;">
      <span>Livraison offerte, elle est déjà comptée dans votre total</span>
    </div>
y
"""


def test_transformer_header_retire_le_bandeau_entier_et_garde_la_livraison():
    r = transformer("sections/ch-header.liquid", HEADER)
    assert "7 premiers jours offert" not in r
    assert "Lisible en ligne" not in r
    assert "Livraison offerte, elle est déjà comptée" in r
    assert r.startswith("x") and r.rstrip().endswith("y")


PANIER = """<div class="ch-pan-reass-l"><svg></svg><span><a href="/pages/retours">14 jours</a>, retour possible</span></div>
          <div class="ch-pan-reass-l">
            <svg></svg>
            <span><a href="/pages/guide-7-premiers-jours">Le guide des 7 premiers jours</a>, offert avec chaque arbre</span>
          </div>
          <div class="ch-pan-reass-l"><span>Paiement</span></div>
"""


def test_transformer_panier_retire_la_seule_ligne_du_guide():
    r = transformer("sections/ch-panier.liquid", PANIER)
    assert "offert avec chaque arbre" not in r
    assert r.count('class="ch-pan-reass-l"') == 2
    assert "retour possible" in r and "Paiement" in r


GUIDE = "<div>GUIDE OFFERT, À LIRE EN LIGNE</div> ... <div>GUIDE OFFERT AVEC CHAQUE ARBRE</div>"


def test_transformer_guide7_reecrit_les_deux_kickers():
    r = transformer("sections/ch-guide7.liquid", GUIDE)
    assert r.count("GUIDE À LIRE EN LIGNE") == 2 and "OFFERT" not in r


def test_remplacer_affirme_le_compte():
    with raises(ValueError):
        remplacer("a b a", "a", "c", 1)
    assert remplacer("a b a", "a", "c", 2) == "c b c"


def test_les_cinq_fichiers_ont_un_plafond():
    assert set(FICHIERS) == set(PLAFOND_LIGNES)
    assert len(FICHIERS) == 5


def test_transformer_refuse_un_fichier_inconnu():
    with raises(KeyError):
        transformer("sections/ch-accueil.liquid", "x")


def test_transformer_refuse_de_perdre_trop_de_lignes():
    # 20 lignes dans le bandeau du header, plafond 15 : on n'ecrit pas
    gonfle = HEADER.replace('<img src="s.jpg" alt="Arbre">', "\n".join(["<i></i>"] * 20))
    with raises(ValueError, match="plafond"):
        transformer("sections/ch-header.liquid", gonfle)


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
