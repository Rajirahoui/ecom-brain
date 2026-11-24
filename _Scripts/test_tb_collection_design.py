"""Collections épurées du store tabouret (Raji, 2026-11-24) : coins arrondis, étoiles sous le nom, 1re rangée visible."""
import re
from pathlib import Path

MANUEL = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/theme-src/manuel"
CARTE = (MANUEL / "snippets/tb-carte-produit.liquid").read_text(encoding="utf-8")
SECTION = (MANUEL / "sections/tb-collection.liquid").read_text(encoding="utf-8")
CSS = (MANUEL / "assets/tb-commun.css").read_text(encoding="utf-8")
PAVANE = (MANUEL / "assets/tb-pavane.css").read_text(encoding="utf-8")
ENTETE = (MANUEL / "sections/tb-header.liquid").read_text(encoding="utf-8")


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
    assert re.search(r"@media \(max-width:767px\)\{[^@]*\.tb \.tb-coll-intro \.rte\{[^}]*max-height:calc\(2 \* 1\.55em\)", CSS)


def test_aucune_mention_sur_l_origine_des_notes():
    """Raji, 24/11 : « supprime-le dans tout le site, je t'ai jamais demandé de le mettre »."""
    for f in MANUEL.rglob("*.liquid"):
        t = f.read_text(encoding="utf-8")
        assert "tb-coll-notes" not in t and "autre plateforme" not in t, f.name


def test_carte_sans_note_garde_la_place_des_etoiles_pour_aligner_les_prix():
    assert re.search(r'\{%- else -%\}\s*<p class="pc-avis pc-avis-vide" aria-hidden="true"></p>', CARTE)
    assert re.search(r"\.tb \.pc-avis\{[^}]*min-height:", CSS)


def test_nom_sur_deux_lignes_reservees():
    assert re.search(r"\.tb \.pc-nom\{[^}]*min-height:calc\(2 \* 1\.35em\)", CSS)


def test_bandeau_sur_une_ligne_qui_defile():
    """Raji, 24/11 : le bandeau du haut sur une seule ligne qui défile."""
    assert 'class="tb-defile-piste"' in ENTETE and "tb-msg" not in ENTETE
    assert "@keyframes tb-defile" in CSS and re.search(r"\.tb \.annonce\.annonce-defile\{[^}]*white-space:nowrap", CSS)
    # Raji, 24/11 : « elle défile pas, fais-la défiler ». Son Windows coupe les animations (prefers-reduced-motion:
    # reduce) : le bandeau doit défiler quand même, plus lentement.
    assert not re.search(r"\.tb-defile-piste\{animation:none", CSS)
    assert re.search(r"prefers-reduced-motion:reduce\)\{[^}]*\.tb-defile-piste\{animation-duration:\d+s", CSS)


def test_bouton_du_texte_seo_fin_et_discret():
    """Raji, 24/11 : le bouton du bas plus beau, plus discret, plus fin, pas un gros rectangle noir."""
    regles = re.findall(r"\.tb \.tb-coll-seo>summary\{([^}]*)\}", CSS)
    assert any("background:transparent" in r and "border:1px solid var(--trait)" in r and "border-radius:999px" in r for r in regles)
    assert not any("background:var(--noir)" in r for r in regles[regles.index(next(r for r in regles if "background:transparent" in r)):])
    assert "tb-coll-seo" not in PAVANE
