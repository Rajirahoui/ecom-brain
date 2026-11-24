"""Fiche produit du store tabouret : photos du carrousel carrées partout (Raji, 2026-11-24)."""
import re
from pathlib import Path

MANUEL = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/theme-src/manuel"
CSS = (MANUEL / "assets/tb-commun.css").read_text(encoding="utf-8")


def test_photos_du_carrousel_carrees_sur_mobile():
    # tb-fiche.css (maquette) impose height:280px sur mobile : les images 1254 × 1254 étaient coupées en 390 × 280.
    assert re.search(r"@media \(max-width:767px\)\{\.tb \.galerie img\{aspect-ratio:1/1;height:auto\}", CSS)
