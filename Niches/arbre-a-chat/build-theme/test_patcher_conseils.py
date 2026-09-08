#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comportement de patcher_conseils.transformer() sur la vraie section d'accueil.

Le fichier de section est lu comme fixture, jamais ecrit : on teste la
transformation pure. Ce qu'elle doit garantir : le bloc statique Maine Coon
disparait sur les deux branches, « Lire le guide » ne survit nulle part dans
la section (les cartes viennent du snippet), le bloc dynamique est rendu une
seule fois entre « différence » et newsletter, et chaque wrapper reste
equilibre en div. Rejouer le patch sur sa propre sortie doit echouer net.
"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import patcher_conseils as pc  # noqa: E402

SRC = Path(__file__).parent / "sections" / "ch-accueil.liquid"
RENDER = "{% render 'ch-conseils-cartes' %}"


@pytest.fixture(scope="module")
def sortie():
    return pc.transformer(SRC.read_text(encoding="utf-8"))


def _corps(t):
    """Le markup avant <style>, la seule zone ou l'on compte des div."""
    return t.split("<style>")[0]


def test_bloc_statique_retire(sortie):
    assert "Le marché vend du « XXL »" not in sortie
    assert "chatelier-mainecoon-plateau" not in sortie


def test_plus_aucun_lire_le_guide_mort(sortie):
    assert "Lire le guide" not in sortie


def test_render_unique_entre_difference_et_newsletter(sortie):
    c = _corps(sortie)
    assert c.count(RENDER) == 1
    i_diff = [m.start() for m in re.finditer("Ce qui fait la différence", c)]
    i_nl = [m.start() for m in re.finditer("Les prochains meubles", c)]
    i_render = c.index(RENDER)
    assert len(i_diff) == 2 and len(i_nl) == 2
    assert max(i_diff) < i_render < min(i_nl)


def test_wrappers_scindes_et_equilibres(sortie):
    c = _corps(sortie)
    assert c.count('<div class="ch-desk">') == 2 and c.count('<div class="ch-mob">') == 2
    assert c.count("<div") == c.count("</div>")
    # chaque wrapper, pris isolement, est equilibre
    for m in re.finditer(r'<div class="ch-(desk|mob)">', c):
        depth, fin = 0, None
        for t in re.finditer(r"<div\b|</div>", c[m.start():]):
            depth += 1 if t.group(0) == "<div" else -1
            if depth == 0:
                fin = t.end()
                break
        assert fin is not None, "wrapper jamais referme"


def test_reste_intact(sortie):
    src = SRC.read_text(encoding="utf-8")
    for marqueur in ["Le salon est à lui aussi.", "Ce qui fait la différence", "Les prochains meubles",
                     "{% form \"customer\", class: \"ch-nl\" %}", "{% schema %}"]:
        assert sortie.count(marqueur) == src.count(marqueur)


def test_rejouer_echoue():
    with pytest.raises(ValueError, match="deja patche"):
        pc.transformer(pc.transformer(SRC.read_text(encoding="utf-8")))
