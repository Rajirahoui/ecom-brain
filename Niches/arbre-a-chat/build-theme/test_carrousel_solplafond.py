# -*- coding: utf-8 -*-
"""Garde du pilote des slides sol-plafond apres le constat du 2026-09-29.

Le vert et le brun (chassis AMT0249) font 230 a 252 cm, pas 237 a 256 comme le
beige. La corde du vert est teintee verte et ses plateaux sont en peluche : la
consigne de la slide 03 imposait une corde ecrue et une planche nue, et le rendu
a obei, ce qui montrait un article que l'acheteur ne recevra pas.

Aucun reseau, aucun moteur. Lancable sans pytest.
"""
import carrousel_solplafond as c
import medias_solplafond as m


def test_la_hauteur_gravee_suit_le_chassis():
    defaut = next(s for s in c.SLIDES if s[0] == "05")[3]
    assert c.texte_de("beige", "05", defaut) == "237 à 256 cm, du sol au plafond."
    for col in ("vert", "brun"):
        t = c.texte_de(col, "05", defaut)
        assert t == "230 à 252 cm, du sol au plafond.", col


def test_la_synthese_suit_le_chassis_et_la_corde():
    assert c.COINS["beige"] == ["Sisal naturel", "237 à 256 cm", "20,5 kg annoncés", "Sans percer"]
    assert c.COINS["vert"] == ["Sisal teinté vert", "230 à 252 cm", "20,5 kg annoncés", "Sans percer"]
    assert c.COINS["brun"] == ["Sisal naturel", "230 à 252 cm", "20,5 kg annoncés", "Sans percer"]


def test_le_vert_est_decrit_avec_sa_vraie_matiere():
    d = c.COLORIS["vert"]["decrit"].lower()
    assert "green-dyed sisal" in d and "plush shelves" in d
    assert "natural wood shelves" not in d and "natural sisal" not in d.replace("natural sisal mat", "")


def test_la_consigne_03_du_vert_demande_une_corde_verte():
    slide = next(s for s in c.SLIDES if s[0] == "03")
    t = c.consigne("vert", slide, "x")
    assert "GREEN-dyed" in t and "NATURAL undyed" not in t
    assert "NATURAL undyed" in c.consigne("beige", slide, "x")


def test_la_retouche_ne_change_que_le_texte():
    t = c.consigne_retouche("beige", None)
    assert "EXACTLY" in t and "No text at all" in t
    t = c.consigne_retouche("vert", "230 à 252 cm, du sol au plafond.")
    assert "230 à 252 cm, du sol au plafond." in t and "EXACTLY" in t


def test_les_retouches_ne_partent_que_de_sources_du_bon_coloris():
    for col, src, sortie, _t in c.RETOUCHES:
        assert sortie != src
        assert col in c.COLORIS


def test_aucune_retouche_n_ecrase_une_slide_en_ligne():
    en_ligne = {n for n, _a in m.ALTS}
    for _col, _src, sortie, _t in c.RETOUCHES:
        assert sortie not in en_ligne, sortie


def test_les_alts_de_vert_et_brun_disent_230_252():
    for col in ("vert", "brun"):
        for nom, alt in m.alts(col):
            assert "237" not in alt and "256" not in alt, (col, nom)
    assert any("237 à 256 cm" in a for _n, a in m.alts("beige"))


def test_les_handles_suivis_sont_les_nouveaux():
    assert m.HANDLES["vert"].endswith("252-cm-vert")
    assert m.HANDLES["brun"].endswith("252-cm-brun")


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
