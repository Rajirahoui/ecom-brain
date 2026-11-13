"""Tests de _Scripts/tb_collections_seo.py (textes SEO des collections du store tabouret)."""
import sys
from dataclasses import replace
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import tb_collections_seo as cs  # noqa: E402

SEM = ["bois massif", "chêne", "acacia", "teck", "bois brut", "bois recyclé", "assise ronde",
       "finition naturelle", "chaleur", "rustique", "nœuds du bois", "huile de protection"]

CORPS_OK = (
    "## Bien choisir son tabouret de bar en bois\n\n"
    "Un tabouret de bar en bois massif apporte de la chaleur à une cuisine. Le chêne, l'acacia et le teck "
    "vieillissent bien, et une assise ronde se glisse sous le plan. Les nœuds du bois racontent l'arbre, "
    "une finition naturelle les laisse voir. Comptez " + "mot " * 150 + "pour le reste.\n\n"
    "### Quel bois pour un tabouret de bar en cuisine ?\n\n"
    "Un bois **dur et huilé** résiste mieux aux taches. Passez une **huile de protection** deux fois par an.\n\n"
    "### Stabiliser un tabouret de bar en bois\n\n"
    "Resserrez les vis après **un mois d'usage**, puis à chaque saison. Un style rustique accepte les marques. "
    "Voir aussi nos [tabourets de bar industriels](/collections/tabouret-de-bar-industriel)."
)


def source_ok(**k):
    base = cs.Source(
        handle="tabouret-de-bar-bois",
        seo_titre="Tabouret de bar en bois massif | Le Tabouret de Bar",
        seo_description="Choisissez un tabouret de bar en bois massif : chêne, acacia ou bois brut, avec la hauteur d'assise "
                        "et le plan conseillé écrits sur chaque fiche.",
        intro="Un **tabouret de bar en bois** réchauffe l'îlot comme aucune autre matière. Acacia massif ou décor "
              "bois vieilli, chaque modèle donne sa **hauteur d'assise** au centimètre.",
        bouton="Tout savoir sur le tabouret de bar en bois",
        corps=CORPS_OK,
    )
    return replace(base, **k)


def test_md_vers_html():
    assert cs.md_vers_html("## A\n\nTexte **b** [c](/collections/all)") == \
        '<h2>A</h2><p>Texte <strong>b</strong> <a href="/collections/all">c</a></p>'


def test_md_vers_html_h3_et_paragraphes():
    assert cs.md_vers_html("### Q ?\n\nUn.\n\nDeux.") == "<h3>Q ?</h3><p>Un.</p><p>Deux.</p>"


def test_titre_mot_cle_accorde():
    assert cs.porte_mot_cle("Des tabourets de bar noirs pour une cuisine blanche", "tabouret-de-bar-noir")
    assert not cs.porte_mot_cle("Quel bois choisir ?", "tabouret-de-bar-bois")
    assert cs.porte_mot_cle("Chaises hautes de bar en rotin", "chaise-de-bar-rotin")
    assert cs.porte_mot_cle("Tabouret de bar 65 cm ou 75 cm ?", "tabouret-de-bar-65-cm")
    assert cs.porte_mot_cle("Une chaise de bar réglable en hauteur", "chaise-de-bar-reglable")
    assert cs.porte_mot_cle("La chaise de bar, pour manger midi et soir", "chaise-de-bar")
    assert not cs.porte_mot_cle("Le tabouret de bar avec dossier", "tabouret-de-bar-sans-dossier")
    assert cs.porte_mot_cle("Pourquoi un tabouret de bar sans dossier ?", "tabouret-de-bar-sans-dossier")
    assert not cs.porte_mot_cle("Une chaise de bar en bois", "tabouret-de-bar-bois")


def test_semantique_apostrophe():
    src = source_ok(corps=CORPS_OK.replace("Comptez", "La hauteur d'assise compte. Comptez"))
    assert cs.mots_semantiques_presents(src, ["hauteur d’assise"]) == ["hauteur d’assise"]


def test_controle_ok():
    assert cs.controler(source_ok(), SEM) == []


@pytest.mark.parametrize("modif, mot", [
    (dict(intro="Un **tabouret de bar en bois** court."), "intro"),
    (dict(corps=CORPS_OK.replace("### Quel bois pour un tabouret de bar en cuisine ?", "### Quel bois choisir ?")), "mot-clé"),
    (dict(corps=CORPS_OK.replace("**un mois d'usage**", "**dur et huilé**")), "double"),
    (dict(corps=CORPS_OK.replace("/collections/tabouret-de-bar-industriel", "/collections/inconnue")), "lien"),
    (dict(corps=CORPS_OK.replace("(/collections/tabouret-de-bar-industriel)", "(/collections/all)")), "suivante"),
    (dict(corps=CORPS_OK + " Livraison rapide."), "interdit"),
    (dict(seo_titre="Tabouret de bar en bois massif, chêne et acacia | Le Tabouret!"), "titre SEO"),
    (dict(seo_description="Trop court : tabouret de bar en bois."), "meta"),
    (dict(bouton="Voir plus"), "bouton"),
    (dict(corps=CORPS_OK.replace("mot " * 150, "")), "mots"),
])
def test_controle_erreurs(modif, mot):
    erreurs = cs.controler(source_ok(**modif), SEM)
    assert erreurs, modif
    assert any(mot.lower() in e.lower() for e in erreurs), erreurs


def test_controle_semantique_insuffisante():
    erreurs = cs.controler(source_ok(), ["absent un", "absent deux"] + SEM[:4])
    assert any("sémantique" in e for e in erreurs), erreurs


def test_controle_site_doublon():
    a = source_ok()
    b = source_ok(handle="tabouret-de-bar-industriel")
    assert len(cs.controler_site([a, b], hn_accueil=[])) == 3  # H2 et deux H3 identiques
    c = source_ok(corps=CORPS_OK.replace("## Bien choisir son tabouret de bar en bois",
                                         "## Quelle hauteur de tabouret de bar choisir ?"))
    assert len(cs.controler_site([c], hn_accueil=["Quelle hauteur de tabouret de bar choisir ?"])) == 1


def test_suivante_boucle():
    assert cs.suivante("chaise-de-bar-velours") == "chaise-de-bar"
    assert cs.suivante("tabouret-de-bar-bois") == "tabouret-de-bar-industriel"
    assert cs.suivante("tabouret-de-bar-professionnel") == "tabouret-de-bar-cuisine"


def test_lire_source(tmp_path):
    p = tmp_path / "tabouret-de-bar-bois.md"
    p.write_text('---\nseo_titre: "T"\nseo_description: "D : x"\nintro: "I **a**"\nbouton: "B"\n---\n\n## H\n\nCorps.\n',
                 encoding="utf-8")
    s = cs.lire_source(p)
    assert (s.handle, s.seo_titre, s.seo_description, s.intro, s.bouton) == \
        ("tabouret-de-bar-bois", "T", "D : x", "I **a**", "B")
    assert s.corps == "## H\n\nCorps."


def test_hn_accueil_lus_dans_le_build():
    hn = cs.hn_accueil()
    assert "Quelle hauteur de tabouret de bar choisir ?" in hn


def test_titre_seo_compte_la_marque_ajoutee_par_le_theme():
    # tb.liquid ajoute « · Le Tabouret de Bar » quand le titre ne contient pas le nom de la boutique.
    erreurs = cs.controler(source_ok(seo_titre="Tabouret de bar en bois massif et acacia"), SEM)  # 40 + 21 = 61
    assert any("titre SEO" in e for e in erreurs), erreurs
    assert cs.controler(source_ok(seo_titre="Tabouret de bar en bois massif et teck"), SEM) == []  # 38 + 21 = 59
