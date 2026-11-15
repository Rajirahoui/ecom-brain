"""Tests du jeu des devinettes (méthode de Raji du 15/11) : masquage, découpage en blocs, verdict."""
import tb_devinettes as dv
from tb_collections_seo import Source


def test_mots_du_handle():
    assert dv.mots_cles("tabouret-de-bar-velours") == ["tabouret", "bar", "velours"]
    assert dv.mots_cles("tabouret-de-bar-bois-et-metal") == ["tabouret", "bar", "bois", "metal"]
    assert dv.mots_cles("chaise-de-bar-en-osier") == ["chaise", "bar", "osier"]
    assert dv.mots_cles("tabouret-de-bar-65-cm") == ["tabouret", "bar", "65"]
    assert dv.mots_cles("tabouret-de-bar") == ["tabouret", "bar"]


def test_masque_toutes_les_coupures_accents_et_accords_compris():
    mots = ["tabouret", "bar", "bois", "metal"]
    t = "Nos tabourets hauts de bar en bois et métal. Un tabouret en métal brossé, au bar. Le gabarit reste en boiserie ?"
    assert dv.masquer(t, mots) == "Nos ███. Un ███ brossé, au ███. Le gabarit reste en boiserie ?"


def test_masque_l_accord_d_une_couleur_et_le_chiffre_d_une_hauteur():
    assert dv.masquer("Chaises de bar vertes, un vert sapin", ["chaise", "bar", "verte"]) == "███, un ███ sapin"
    assert dv.masquer("Un tabouret de bar de 65 cm, assise à 65,5 cm", ["tabouret", "bar", "65"]) == "Un ███, assise à ███,5 cm"


def test_blocs_d_une_collection_dans_l_ordre_de_la_page():
    src = Source(handle="tabouret-de-bar-velours", seo_titre="t", seo_description="d", intro="Le **velours** brille.", bouton="b",
                 corps="## Premier titre\n\nTexte un.\n\n### Sous-titre\n\nTexte deux.\n\n## Second titre\n\nTexte trois.",
                 faq_titre="Questions", faq=(("Q1 ?", "R1."), ("Q2 ?", "R2.")))
    assert dv.blocs_collection(src, "Tabouret de bar en velours") == [
        ("01-intro", "Tabouret de bar en velours\nLe velours brille."),
        ("02-premier-titre", "Premier titre\nTexte un.\nSous-titre\nTexte deux."),
        ("03-second-titre", "Second titre\nTexte trois."),
        ("04-faq", "Questions\nQ1 ?\nR1.\nQ2 ?\nR2."),
    ]


def test_verdict():
    mots = ["tabouret", "bar", "velours"]
    assert dv.verdict("Des tabourets de bar en velours.\nParce que…", mots) == "devine"
    assert dv.verdict("Des chaises hautes en velours\n…", mots) == "proche"
    assert dv.verdict("Des tabourets de bar\n…", mots) == "proche"
    assert dv.verdict("Un canapé.\nLe tissu…", mots) == "rate"
    assert dv.verdict("Tabourets de bar pour îlot\n…", ["tabouret", "bar"]) == "devine"


def test_masque_les_accords_irreguliers():
    assert dv.masquer("une coque blanche, des pieds blancs", ["tabouret", "bar", "blanc"]) == "une coque ███, des pieds ███"
    assert dv.masquer("une assise grise", ["tabouret", "bar", "gris"]) == "une assise ███"
    assert dv.masquer("la touche italienne", ["tabouret", "bar", "design", "italien"]) == "la touche ███"
    assert dv.masquer("des pieds en métaux", ["tabouret", "bar", "metal"]) == "des pieds en ███"
    assert dv.masquer("un barreau, une barre, un cuisiniste", ["tabouret", "bar", "cuisine"]) == "un barreau, une barre, un cuisiniste"


def test_verdict_accepte_les_vrais_synonymes_mais_pas_les_couleurs_voisines():
    assert dv.verdict("Une chaise de bar de jardin\n…", ["chaise", "bar", "exterieur"]) == "devine"
    assert dv.verdict("Tabouret de bar pliable\n…", ["tabouret", "bar", "pliant"]) == "devine"
    assert dv.verdict("Tabouret de bar nordique\n…", ["tabouret", "bar", "scandinave"]) == "devine"
    assert dv.verdict("Chaise de bar anthracite\n…", ["chaise", "bar", "noire"]) == "proche"
    assert dv.verdict("Tabouret de bar mi-hauteur\n…", ["tabouret", "bar", "65"]) == "proche"


def test_verdict_exige_la_hauteur_de_bar():
    assert dv.verdict("Une chaise de jardin\n…", ["chaise", "bar", "exterieur"]) == "proche"
    assert dv.verdict("Chaises hautes de jardin\n…", ["chaise", "bar", "exterieur"]) == "devine"


def test_sans_n_est_cache_que_devant_dossier():
    mots = dv.mots_cles("tabouret-de-bar-sans-dossier")
    assert dv.masquer("Un tabouret sans dossier, sans effort, sans bruit.", mots) == "Un ███, sans effort, sans bruit."


def test_equivalences_exactes_du_francais():
    assert dv.verdict("Une chaise haute d'îlot couleur terre cuite\n…", ["chaise", "bar", "terracotta"]) == "devine"
    assert dv.verdict("Tabouret de bar brun\n…", ["tabouret", "bar", "marron"]) == "devine"
    assert dv.verdict("Tabouret de bar d'atelier\n…", ["tabouret", "bar", "industriel"]) == "devine"
    assert dv.verdict("Tabouret de bar en polypropylène\n…", ["tabouret", "bar", "plastique"]) == "devine"
    assert dv.verdict("Chaise de bar couleur sable\n…", ["chaise", "bar", "beige"]) == "proche"


def test_une_essence_de_bois_vaut_bois():
    assert dv.verdict("Tabouret de bar scandinave blanc avec pieds en hêtre\n…", ["tabouret", "bar", "blanc", "bois"]) == "devine"


def test_fauteuil_de_bar_vaut_tabouret_avec_accoudoir_et_seulement_lui():
    # Décision de Raji (15/11) : « fauteuil de bar » = tabouret de bar avec accoudoirs, sur cette page seulement.
    mots = dv.mots_cles("tabouret-de-bar-avec-accoudoir")
    assert dv.verdict("Fauteuil de bar haut pour jardin\n…", mots) == "devine"
    assert dv.verdict("Un fauteuil de jardin\n…", mots) != "devine"                       # la hauteur de bar reste exigée
    assert dv.verdict("Fauteuil de bar\n…", dv.mots_cles("tabouret-de-bar-velours")) != "devine"
    assert dv.verdict("Fauteuil de bar\n…", dv.mots_cles("chaise-de-bar-avec-accoudoir")) != "devine"
