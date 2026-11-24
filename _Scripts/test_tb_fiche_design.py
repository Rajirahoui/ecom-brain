"""Fiche produit du store tabouret : photos du carrousel carrées partout (Raji, 2026-11-24)."""
import re
from pathlib import Path

MANUEL = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/theme-src/manuel"
CSS = (MANUEL / "assets/tb-commun.css").read_text(encoding="utf-8")


def test_photos_du_carrousel_carrees_sur_mobile():
    # tb-fiche.css (maquette) impose height:280px sur mobile : les images 1254 × 1254 étaient coupées en 390 × 280.
    assert re.search(r"@media \(max-width:767px\)\{\.tb \.galerie img\{aspect-ratio:1/1;height:auto\}", CSS)

SECTION = (MANUEL / "sections/tb-produit.liquid").read_text(encoding="utf-8")


def _bloc_pc() -> str:
    i = CSS.index("@media (min-width:1024px){/* fiche-carrousel */")
    return CSS[i:]


def test_sur_pc_la_galerie_est_un_carrousel_d_une_photo_carree_entiere_a_l_ecran():
    # Raji, 24/11 : « non elles ne sont pas en format carré » — sur un écran de 768 px, la photo de 850 px était coupée.
    pc = _bloc_pc()
    assert ".tb .galerie{display:flex" in pc and "scroll-snap-type:x mandatory" in pc
    assert re.search(r"\.tb \.gal-zone\{[^}]*position:sticky[^}]*width:min\(100%, ?calc\(100vh - \d+px\)\)", pc)
    assert re.search(r"\.tb \.galerie img\{aspect-ratio:1/1;height:auto", pc)
    assert ".tb .gal-fleche{display:flex" in pc and ".tb .vignettes{display:flex" in pc


def test_la_miniature_de_la_photo_affichee_est_marquee():
    assert "classList.toggle('actif'" in SECTION
    assert re.search(r"\.tb \.vignettes button\.actif\{border:2px solid var\(--noir\)\}", CSS)
