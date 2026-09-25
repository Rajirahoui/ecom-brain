#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Garde fou garde_gmc.py : un fichier qui porte une phrase retiree est refuse,
vers n'importe quel theme. Se lance seul (python3 test_garde_gmc.py) ou sous pytest."""
import sys

from garde_gmc import MARQUEURS, chaines_fautives, fichiers_interdits
from interdits import EXEMPTES_FORMULES, INTERDITS_SITE, MARQUEURS_RENDU


def test_une_phrase_retiree_bloque_vers_tout_theme():
    fichiers = [("sections/a.liquid", "x constaté sur une commande réelle y"),
                ("sections/b.liquid", "propre")]
    for theme in ("GMC minimal 2026-09-14", "Formules 2026-09-17", "n'importe quoi", None):
        assert fichiers_interdits(theme, fichiers) == ["sections/a.liquid"], theme


def test_le_bloc_formules_ne_bloque_plus():
    fichiers = [("sections/a.liquid", 'data-ch-bloc="formules" class="ch-bump"')]
    assert fichiers_interdits("Formules 2026-09-17", fichiers) == []


def test_les_remises_automatiques_sont_exemptes():
    """Rallumees le 17/09 : la phrase est de nouveau exacte sur Notre histoire."""
    fichiers = [("sections/ch-histoire.liquid", "Les remises sont automatiques")]
    assert fichiers_interdits("Formules 2026-09-17", fichiers) == []


def test_un_gabarit_liquid_ordinaire_passe():
    """« {% if » est interdit dans une page RENDUE, jamais dans une source."""
    fichiers = [("sections/a.liquid", "{% if product.available %}oui{% endif %}")]
    assert fichiers_interdits("Formules 2026-09-17", fichiers) == []


def test_la_vignette_v3_du_guide_passe_les_deux_bannieres_non():
    """Le marqueur nu « ch-off-guide » refusait snippets/ch-formules.liquid pour
    ch-off-guide-v3.webp, la couverture que `images_sections.py` declare. Les deux
    bannieres retirees le 14/09 restent bloquees, la vignette passe."""
    v3 = [("snippets/ch-formules.liquid",
           'src="https://cdn.shopify.com/.../ch-off-guide-v3.webp?v=1788398076&width=128"')]
    assert fichiers_interdits("Perf mobile 2026-09-22", v3) == []

    for retire in ("ch-off-guide.webp", "ch-off-guide-v2.webp"):
        fichiers = [("sections/ch-header.liquid", f'src=".../{retire}?v=1"')]
        assert fichiers_interdits("Perf mobile 2026-09-22", fichiers) == \
            ["sections/ch-header.liquid"], retire


def test_la_liste_de_push_derive_de_celle_du_harnais():
    attendu = len(INTERDITS_SITE) - len(EXEMPTES_FORMULES) - len(MARQUEURS_RENDU)
    assert len(MARQUEURS) == attendu
    assert all(m in INTERDITS_SITE for m in MARQUEURS)


def test_chaines_fautives_dit_quoi_retirer():
    assert chaines_fautives("bois véritable et En stock, livraison") == [
        "En stock, livraison", "bois véritable"]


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
