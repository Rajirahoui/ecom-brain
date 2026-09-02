#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La table des images de sections tient ses comptes et ses regles."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import (BANDES, MUTUALISE, MASSIF, VIGNETTES,  # noqa: E402
                             GABARITS, fichier_de)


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


if __name__ == "__main__":
    main()
