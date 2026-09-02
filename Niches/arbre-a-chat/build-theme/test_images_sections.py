#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La table des images de sections tient ses comptes et ses regles."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import (BANDES, MUTUALISE, MASSIF, VIGNETTES,  # noqa: E402
                             GABARITS, fichier_de)
from specs_maquettes import SPECS  # noqa: E402

# Le gabarit d'une bande n'est pas libre : il est dicte par la fente que son
# type rend dans sections/ch-fiche-socle.liquid.
#   colonnes     -> <img class="ch-so-large">, fente 2400 x 880
#   texte_image  -> <img class="ch-so-carre">, fente 1200 x 1200
#   image_texte  -> <img class="ch-so-carre">, fente 1200 x 1200
# faq et signature ne portent aucune image de section.
GABARIT_DU_TYPE = {
    "colonnes": "bandeau",
    "texte_image": "carre",
    "image_texte": "carre",
}


def test_couplage_position_gabarit():
    """La position dans BANDES vise bien la bande que la maquette porte la.

    BANDES indexe par (cle, position dans la liste des bandes). Rien ne
    relie cet indice a specs_maquettes, qui est la seule source de l'ordre
    reel. Si une maquette reordonne ses bandes, un fichier bandeau
    2400 x 880 part dans une fente carree qui declare width="1200"
    height="1200" en dur, avec l'alt d'une autre bande, et le rendu ne
    proteste pas. Cette assertion croise les deux tables sur les 20 cles.
    """
    assert set(BANDES) <= {(c, i) for c in SPECS for i in range(len(SPECS[c]["bandes"]))}, \
        "une entree de BANDES vise une position qui n'existe pas dans specs_maquettes"
    assert {c for c, _ in BANDES} == set(SPECS), \
        f"cles couvertes : {sorted({c for c, _ in BANDES})}, maquettes : {sorted(SPECS)}"

    for cle, spec in SPECS.items():
        for pos, b in enumerate(spec["bandes"]):
            attendu = GABARIT_DU_TYPE.get(b["type"])
            if attendu is None:
                assert (cle, pos) not in BANDES, \
                    f"({cle}, {pos}) : bande {b['type']}, elle ne rend aucune image de section"
                continue
            assert (cle, pos) in BANDES, \
                f"({cle}, {pos}) : bande {b['type']} sans entree dans BANDES"
            gabarit = BANDES[(cle, pos)][1]
            assert gabarit == attendu, (
                f"({cle}, {pos}) : bande {b['type']} rendue en fente {attendu}, "
                f"la table declare {gabarit}")
    print("ok   position, type de bande et gabarit accordes sur les 20 maquettes")


def main():
    assert len(BANDES) == 60, f"{len(BANDES)} bandes de socle, attendu 60"
    assert len(MASSIF) == 6, f"{len(MASSIF)} emplacements Massif, attendu 6"
    assert len(VIGNETTES) == 8, f"{len(VIGNETTES)} vignettes, attendu 8"
    assert len(MUTUALISE) == 4, f"{len(MUTUALISE)} mutualisations, attendu 4"
    print("ok   comptes des emplacements")

    fichiers = {fichier_de(c, i) for c, i in BANDES}
    fichiers |= {f for f, _, _ in MASSIF.values()}
    fichiers |= {f for f, _, _ in VIGNETTES.values()}
    assert len(fichiers) == 70, f"{len(fichiers)} fichiers uniques, attendu 70"
    print("ok   70 fichiers uniques")

    for cle, cible in MUTUALISE.items():
        assert cible in BANDES, f"{cle} pointe {cible}, absent de BANDES"
        assert fichier_de(*cle) == BANDES[cible][0], f"{cle} ne resout pas vers {cible}"
    print("ok   la mutualisation resout")

    for src, (f, gab, alt) in list(BANDES.items()) + list(MASSIF.items()) + list(VIGNETTES.items()):
        assert gab in GABARITS, f"{src} : gabarit inconnu {gab}"
        assert f.startswith("ch-") and f.endswith(".webp"), f"{src} : nom hors convention {f}"
        assert alt and len(alt) > 15, f"{src} : alt vide ou trop court"
        assert "—" not in alt, f"{src} : tiret cadratin dans l'alt"

    par_fiche = {}
    for (cle, _), (_, _, alt) in BANDES.items():
        par_fiche.setdefault(cle, []).append(alt)
    for cle, alts in par_fiche.items():
        assert len(alts) == len(set(alts)), f"{cle} : deux alt identiques sur la meme fiche"
    print("ok   gabarits, noms et alt")

    test_couplage_position_gabarit()


if __name__ == "__main__":
    main()
