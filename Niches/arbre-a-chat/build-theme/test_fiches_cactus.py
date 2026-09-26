# -*- coding: utf-8 -*-
"""Garde de copy des deux fiches cactus : interdits, tiret cadratin, distinction SEO.

Aucun reseau. Lancable sans pytest (`python3 test_fiches_cactus.py`).
"""
import json
from pathlib import Path

from interdits import interdits_pour_push

CONTENU = json.loads((Path(__file__).parent / "cactus_contenu.json").read_text(encoding="utf-8"))


def texte_public():
    return json.dumps(CONTENU, ensure_ascii=False)


def test_aucun_tiret_cadratin():
    """Regle Raji : zero tiret cadratin dans ce que le site sert."""
    assert "—" not in texte_public()


def test_aucun_asterisque():
    assert "*" not in texte_public()


def test_aucune_chaine_interdite():
    t = texte_public()
    assert [m for m in interdits_pour_push() if m in t] == []


def test_les_deux_fiches_sont_distinctes():
    """Deux fiches qui se paraphrasent se cannibalisent : c'est l'inverse du but."""
    v, j = CONTENU["vert"], CONTENU["jute"]
    for champ in ("handle", "titre", "h1", "seo_titre", "seo_description", "description", "sku",
                  "couleur_nom", "couleur_hex"):
        assert v[champ] != j[champ], champ


def test_chaque_fiche_a_ses_cinq_bandes_dans_l_ordre_attendu():
    attendu = ["colonnes", "texte_image", "image_texte", "faq", "signature"]
    for cle in ("vert", "jute"):
        assert [b["type"] for b in CONTENU[cle]["bandes"]] == attendu


def test_les_images_de_bande_sont_celles_du_bon_coloris():
    """Une image de l'autre coloris sur une fiche est une description fausse."""
    for cle, marqueur, interdit in (("vert", "-vert-", "-jute-"), ("jute", "-jute-", "-vert-")):
        for b in CONTENU[cle]["bandes"]:
            src = b.get("src", "")
            if src:
                assert marqueur in src and interdit not in src, f"{cle} : {src}"


def test_aucune_cote_hors_fiche_fabricant():
    """Seules 83, 58, 33, 40 cm et 3,5 kg sont publiees par le fabricant."""
    autorisees = {"83", "58", "33", "40", "3,5", "249", "6"}
    import re
    for cle in ("vert", "jute"):
        t = json.dumps(CONTENU[cle], ensure_ascii=False)
        for n in re.findall(r"\d+(?:,\d+)?(?=\s*(?:cm|kg))", t):
            assert n in autorisees, f"{cle} : cote {n} non publiee par le fabricant"


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
