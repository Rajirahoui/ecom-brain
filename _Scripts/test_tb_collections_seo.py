"""Tests de _Scripts/tb_collections_seo.py (textes SEO des collections du store tabouret)."""
import sys
from dataclasses import replace
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import tb_collections_seo as cs  # noqa: E402

SEM = ["bois massif", "chêne", "acacia", "teck", "bois brut", "bois recyclé", "assise ronde",
       "finition naturelle", "chaleur", "rustique", "nœuds du bois", "huile de protection"]

REMPLI = "mot " * 90

CORPS_OK = (
    "## Bien choisir son tabouret de bar en bois\n\n"
    "Un tabouret de bar en bois massif apporte de la chaleur à une cuisine. Le chêne, l'acacia et le teck "
    "vieillissent bien, et une assise ronde se glisse sous le plan. Les nœuds du bois racontent l'arbre, "
    "une finition naturelle les laisse voir. Un bois **dur et huilé** dure, surtout en **bois massif**. " + REMPLI + "\n\n"
    "## Quel bois pour un tabouret de bar en cuisine ?\n\n"
    "Passez une **huile de protection** deux fois par an. " + REMPLI + "\n\n"
    "### Le chêne, roi du tabouret de bar en bois\n\n"
    "Le **chêne massif** est dense et se ponce. " + REMPLI + "\n\n"
    "#### Tabouret de bar en bois de chêne massif\n\n"
    "Il pèse plus lourd et se **rénove au ponçage**. " + REMPLI + "\n\n"
    "## Stabiliser un tabouret de bar en bois\n\n"
    "Resserrez les vis après **un mois d'usage**, puis à chaque saison. Un **style rustique** accepte les marques.\n\n"
    "## Entretenir un tabouret de bar en bois\n\n"
    "Une **cire d'abeille** et un **chiffon doux** suffisent. "
    "Voir aussi nos [tabourets de bar industriels](/collections/tabouret-de-bar-industriel)."
)

FAQ_OK = (
    ("Un tabouret de bar en bois supporte-t-il l'humidité ?",
     "Oui, s'il est **huilé** : l'huile ferme les pores du bois et l'eau perle au lieu d'entrer. Essuyez tout de même vite."),
    ("Faut-il huiler un tabouret de bar en bois neuf ?",
     "Pas tout de suite si la finition est vernie. Un bois brut ou huilé, lui, gagne à recevoir une couche dès le premier mois."),
    ("Un tabouret de bar en bois raye-t-il le parquet ?",
     "Ses pieds peuvent marquer un parquet tendre. Collez des patins en feutre dessous et changez-les dès qu'ils s'usent."),
    ("Quel tabouret de bar en bois pour un îlot de 90 cm ?",
     "Un modèle de **60 à 65 cm d'assise**, pour garder 25 à 30 cm entre l'assise et le dessus du plan."),
    ("Combien de temps dure un tabouret de bar en bois ?",
     "Des années, s'il est **massif et entretenu** : on le resserre, on le ponce, on le réhuile, et il repart."),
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
        faq_titre="Vos questions sur le tabouret de bar en bois",
        faq=FAQ_OK,
    )
    return replace(base, **k)


def test_md_vers_html():
    assert cs.md_vers_html("## A\n\nTexte **b** [c](/collections/all)") == \
        '<h2>A</h2><p>Texte <strong>b</strong> <a href="/collections/all">c</a></p>'


def test_md_vers_html_h3_h4_et_paragraphes():
    assert cs.md_vers_html("### Q ?\n\nUn.\n\n#### R\n\nDeux.") == "<h3>Q ?</h3><p>Un.</p><h4>R</h4><p>Deux.</p>"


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
    src = source_ok(corps=CORPS_OK.replace("Passez une", "La hauteur d'assise compte. Passez une"))
    assert cs.mots_semantiques_presents(src, ["hauteur d’assise"]) == ["hauteur d’assise"]


def test_controle_ok():
    assert cs.controler(source_ok(), SEM) == []


H2_EN_MOINS = CORPS_OK.replace("## Stabiliser un tabouret de bar en bois\n\n", "")
SANS_H4 = CORPS_OK.replace("#### Tabouret de bar en bois de chêne massif\n\n", "")
H4_SOUS_H2 = CORPS_OK.replace("### Le chêne, roi du tabouret de bar en bois\n\n", "")


@pytest.mark.parametrize("modif, mot", [
    (dict(intro="Un **tabouret de bar en bois** court."), "intro"),
    (dict(corps=CORPS_OK.replace("### Le chêne, roi du tabouret de bar en bois", "### Le chêne, roi des bois")), "mot-clé"),
    (dict(corps=CORPS_OK.replace("**un mois d'usage**", "**dur et huilé**")), "double"),
    (dict(corps=CORPS_OK.replace("/collections/tabouret-de-bar-industriel", "/collections/inconnue")), "lien"),
    (dict(corps=CORPS_OK.replace("(/collections/tabouret-de-bar-industriel)", "(/collections/all)")), "suivante"),
    # Raji, 15/11 : une collection ne lie QUE la collection fille suivante, jamais deux collections
    (dict(corps=CORPS_OK + " Et nos [tabourets de bar en métal](/collections/tabouret-de-bar-metal)."), "un seul lien"),
    (dict(corps=CORPS_OK + " Livraison rapide."), "interdit"),
    (dict(seo_titre="Tabouret de bar en bois massif, chêne et acacia | Le Tabouret!"), "titre SEO"),
    (dict(seo_description="Trop court : tabouret de bar en bois."), "meta"),
    (dict(bouton="Voir plus"), "bouton"),
    (dict(corps=CORPS_OK.replace(REMPLI, "")), "mots"),
    (dict(corps=H2_EN_MOINS), "H2"),
    (dict(corps=SANS_H4), "H4"),
    (dict(corps=H4_SOUS_H2), "hiérarchie"),
    (dict(faq_titre="Vos questions"), "FAQ"),
    (dict(faq=FAQ_OK[:3]), "FAQ"),
    (dict(faq=FAQ_OK[:4] + (("Combien de temps dure-t-il ?", FAQ_OK[4][1]),)), "FAQ"),
    (dict(faq=FAQ_OK[:4] + (("Combien de temps dure un tabouret de bar en bois ?", "Des années."),)), "FAQ"),
    (dict(faq=FAQ_OK[:4] + (("Combien de temps dure un tabouret de bar en bois ?", "Livraison offerte, " + FAQ_OK[4][1]),)), "interdit"),
])
def test_controle_erreurs(modif, mot):
    erreurs = cs.controler(source_ok(**modif), SEM)
    assert erreurs, modif
    assert any(mot.lower() in e.lower() for e in erreurs), erreurs


def test_controle_semantique_insuffisante():
    erreurs = cs.controler(source_ok(), ["absent un", "absent deux"] + SEM[:4])
    assert any("sémantique" in e for e in erreurs), erreurs


def test_titre_seo_compte_la_marque_ajoutee_par_le_theme():
    # tb.liquid ajoute « · Le Tabouret de Bar » quand le titre ne contient pas le nom de la boutique.
    erreurs = cs.controler(source_ok(seo_titre="Tabouret de bar en bois massif et acacia"), SEM)  # 40 + 21 = 61
    assert any("titre SEO" in e for e in erreurs), erreurs
    assert cs.controler(source_ok(seo_titre="Tabouret de bar en bois massif et teck"), SEM) == []  # 38 + 21 = 59


def test_controle_site_doublon():
    a = source_ok()
    b = source_ok(handle="tabouret-de-bar-industriel", faq_titre="Autre titre", faq=())
    assert len(cs.controler_site([a, b], hn_accueil=[])) == 6  # 4 H2, 1 H3, 1 H4 identiques
    c = source_ok(corps=CORPS_OK.replace("## Bien choisir son tabouret de bar en bois",
                                         "## Quelle hauteur de tabouret de bar choisir ?"))
    assert len(cs.controler_site([c], hn_accueil=["Quelle hauteur de tabouret de bar choisir ?"])) == 1


def test_controle_site_questions_faq():
    a = source_ok()
    b = source_ok(handle="tabouret-de-bar-industriel", corps="", faq=FAQ_OK[:1])
    assert any("FAQ" in e for e in cs.controler_site([a, b], hn_accueil=[]))
    autre = ["Un tabouret de bar en bois supporte-t-il l'humidité ?"]
    assert any("ailleurs" in e for e in cs.controler_site([a], hn_accueil=[], questions_ailleurs=autre))


def test_faq_en_lignes():
    assert cs.faq_en_lignes(source_ok(faq=(("Q1", "R1."), ("Q2", "R2.")))) == "Q1|R1.\nQ2|R2."


def test_suivante_boucle():
    assert cs.suivante("chaise-de-bar-velours") == "chaise-de-bar"
    assert cs.suivante("tabouret-de-bar-bois") == "tabouret-de-bar-industriel"
    assert cs.suivante("tabouret-de-bar-professionnel") == "tabouret-de-bar-cuisine"


def test_lire_source(tmp_path):
    p = tmp_path / "tabouret-de-bar-bois.md"
    p.write_text('---\nseo_titre: "T"\nseo_description: "D : x"\nintro: "I **a**"\nbouton: "B"\n---\n\n## H\n\nCorps.\n\n'
                 '<!-- faq -->\n\n## Vos questions\n\n### Q1 ?\n\nR1 un.\n\n### Q2 ?\n\nR2.\n',
                 encoding="utf-8")
    s = cs.lire_source(p)
    assert (s.handle, s.seo_titre, s.seo_description, s.intro, s.bouton) == \
        ("tabouret-de-bar-bois", "T", "D : x", "I **a**", "B")
    assert s.corps == "## H\n\nCorps."
    assert s.faq_titre == "Vos questions"
    assert s.faq == (("Q1 ?", "R1 un."), ("Q2 ?", "R2."))


def test_hn_accueil_lus_dans_le_build():
    hn = cs.hn_accueil()
    assert "Quelle hauteur de tabouret de bar choisir ?" in hn


def test_questions_ailleurs_lit_accueil_et_fiches():
    q = cs.questions_ailleurs()
    assert "Quelle hauteur de tabouret pour un îlot central ?" in q  # FAQ de l'accueil
    assert "Quelle hauteur de plan pour un tabouret de 75 cm ?" in q  # FAQ d'une fiche produit


def test_espace_insecable_avant_ponctuation_haute():
    # Sur mobile, un « ? » ne doit jamais passer seul à la ligne.
    assert cs.md_vers_html("### Va-t-il avec un sol noir ?") == "<h3>Va-t-il avec un sol noir ?</h3>"
    assert cs.md_vers_html("Oui : il va ; partout !") == "<p>Oui : il va ; partout !</p>"
    assert cs.faq_en_lignes(source_ok(faq=(("Q ?", "R : oui."),))) == "Q ?|R : oui."


def test_gras_dans_la_faq_converti():
    src = source_ok(faq=(("Q ?", "R **gras** ici."),))
    assert cs.faq_en_lignes(src) == "Q ?|R <strong>gras</strong> ici."


def test_gras_par_section_h2():
    sans = CORPS_OK.replace("**un mois d'usage**", "un mois d'usage").replace("**style rustique**", "style rustique")
    erreurs = cs.controler(source_ok(corps=sans), SEM)
    assert any("section" in e and "Stabiliser" in e for e in erreurs), erreurs


def test_gras_total_compte_la_faq():
    sans_faq = tuple((q, r.replace("**", "")) for q, r in FAQ_OK)
    erreurs = cs.controler(source_ok(faq=sans_faq), SEM)
    assert any("FAQ" in e and "<strong>" in e for e in erreurs), erreurs


def test_titres_gabarit_repetes_sur_le_site():
    pages = []
    for h, mot in [("tabouret-de-bar-bois", "en bois"), ("tabouret-de-bar-metal", "en métal"),
                   ("tabouret-de-bar-tissu", "en tissu"), ("tabouret-de-bar-cuir", "en cuir"),
                   ("tabouret-de-bar-velours", "en velours")]:
        pages.append(source_ok(handle=h, corps=f"## Les modèles de tabouret de bar {mot}\n\nTexte.", faq=()))
    erreurs = cs.controler_site(pages, hn_accueil=[])
    assert any("gabarit" in e for e in erreurs), erreurs
    assert not any("gabarit" in e for e in cs.controler_site(pages[:4], hn_accueil=[]))


def test_erreurs_site_filtrees_sur_les_pages_envoyees():
    erreurs = ["chaise-de-bar-bois : Hn déjà sur x : T",
               "gabarit répété sur 5 pages (max 4) : « a » — chaise-de-bar, tabouret-de-bar-noir",
               "gabarit répété sur 5 pages (max 4) : « b » — tabouret-de-bar-gris, tabouret-de-bar-noir"]
    assert cs.erreurs_site_pour(["chaise-de-bar"], erreurs) == [erreurs[1]]
    assert cs.erreurs_site_pour([], erreurs) == erreurs
