"""Collections épurées du store tabouret (Raji, 2026-11-24) : coins arrondis, étoiles sous le nom, 1re rangée visible."""
import re
from pathlib import Path

MANUEL = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/theme-src/manuel"
CARTE = (MANUEL / "snippets/tb-carte-produit.liquid").read_text(encoding="utf-8")
SECTION = (MANUEL / "sections/tb-collection.liquid").read_text(encoding="utf-8")
CSS = (MANUEL / "assets/tb-commun.css").read_text(encoding="utf-8")


def test_carte_etoiles_sous_le_nom_et_avant_le_prix():
    assert CARTE.index('class="pc-nom"') < CARTE.index('class="pc-avis"') < CARTE.index('class="pc-prix"')


def test_carte_etoiles_seulement_avec_une_note_reelle():
    assert "p.metafields.tbar.note.value" in CARTE and "p.metafields.tbar.nb_avis.value" in CARTE
    assert re.search(r"if note and nb_avis > 0", CARTE)


def test_carte_epuree_sans_accroche():
    assert "pc-desc" not in CARTE


def test_coins_arrondis_des_photos():
    assert re.search(r"\.tb \.pc-img\{border-radius:\d+px", CSS)


def test_intro_repliee_a_deux_lignes_sur_mobile():
    assert 'class="tb-coll-intro"' in SECTION and 'class="tb-coll-plus"' in SECTION
    mobile = CSS[CSS.rindex("@media (max-width:767px){"):]
    assert ".tb .tb-coll-intro .rte{" in mobile and "max-height:calc(2 * 1.55em)" in mobile


def test_origine_des_notes_annoncee_sous_la_grille():
    assert SECTION.index('class="tb-coll-notes"') > SECTION.index('class="tb-coll-grille"')


def test_carte_sans_note_garde_la_place_des_etoiles_pour_aligner_les_prix():
    assert re.search(r'\{%- else -%\}\s*<p class="pc-avis pc-avis-vide" aria-hidden="true"></p>', CARTE)
    assert re.search(r"\.tb \.pc-avis\{[^}]*min-height:", CSS)


def test_nom_sur_deux_lignes_reservees():
    assert re.search(r"\.tb \.pc-nom\{[^}]*min-height:calc\(2 \* 1\.35em\)", CSS)
