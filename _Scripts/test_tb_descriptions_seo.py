"""Tests du contrôle des descriptions produits (tb_descriptions_seo.controler)."""
import pytest

import tb_descriptions_seo as d

SEM = ["acacia", "bois massif", "assise ronde", "chaleur", "rustique", "finition naturelle", "teck"]
CTX = dict(mere="tabouret-de-bar-bois", suivant="tabouret-de-bar-selle", produits={"tabouret-de-bar-selle", "tabouret-de-bar-x"},
           collections={"tabouret-de-bar-bois", "tabouret-de-bar-exterieur"}, semantique=SEM)
MOTS = " ".join(["mot"] * 230)
OK = (
    "<p><strong>Un tabouret de bar en acacia</strong>, à l'<strong>assise ronde</strong>, pour la chaleur du bois. " + MOTS + "</p>"
    "<h2>Le tabouret de bar rond en acacia</h2><p>Une <strong>finition naturelle</strong>, un esprit rustique.</p>"
    "<h2>Quelle hauteur pour ce tabouret de bar ?</h2><p>Un <strong>plan de 100 à 105 cm</strong>.</p>"
    "<h3>Un tabouret de bar qui sort dehors</h3><p>Voyez nos <a href=\"/collections/tabouret-de-bar-bois\">tabourets de bar en bois</a>"
    " et le <a href=\"/products/tabouret-de-bar-selle\">tabouret de bar à selle</a>.</p>"
)


def test_description_conforme():
    assert d.controler(OK, **CTX) == []


@pytest.mark.parametrize("html, attendu", [
    (OK.replace("<h2>Le tabouret de bar rond en acacia</h2>", "<h2>Le bois d'acacia</h2>"), "Hn sans mot-clé"),
    (OK.replace(MOTS, "mot"), "mots"),
    (OK.replace("<strong>finition naturelle</strong>", "finition naturelle").replace("<strong>plan de 100 à 105 cm</strong>", "plan"), "<strong>"),
    (OK.replace('href="/collections/tabouret-de-bar-bois"', 'href="/collections/tabouret-de-bar-exterieur"'), "collection mère non liée"),
    (OK.replace('href="/products/tabouret-de-bar-selle"', 'href="/products/tabouret-de-bar-x"'), "produit suivant non lié"),
    (OK.replace('href="/products/tabouret-de-bar-selle"', 'href="/products/inconnu"'), "lien inconnu"),
    (OK.replace("esprit rustique", "livraison offerte"), "mot interdit"),
    (OK.replace("acacia", "pin").replace("chaleur", "x").replace("rustique", "x").replace("finition naturelle", "x"), "sémantique"),
    (OK.replace("<strong>plan de 100 à 105 cm</strong>", "<strong>Un tabouret de bar en acacia</strong>"), "<strong> en double"),
])
def test_erreurs(html, attendu):
    assert any(attendu in e for e in d.controler(html, **CTX)), d.controler(html, **CTX)


def test_exactement_deux_liens_mere_et_produit_suivant():
    html = OK.replace("</a> et le", '</a>, nos <a href="/collections/tabouret-de-bar-exterieur">tabourets de bar d\'extérieur</a> et le')
    assert any("liens : 3" in e for e in d.controler(html, **CTX)), d.controler(html, **CTX)


def test_copie_chaise_exige_chaise_de_bar_dans_les_hn():
    ctx = dict(CTX, mere="tabouret-de-bar-bois")
    chaise = OK.replace("tabouret de bar", "chaise de bar").replace("Un tabouret", "Une chaise")
    assert any("Hn sans mot-clé" in e for e in d.controler(chaise, **ctx))
    assert not any("Hn sans mot-clé" in e for e in d.controler(chaise, **dict(ctx, mot_cle="chaise")))


def test_mot_cle_de_la_collection():
    assert d.mot_cle_de("chaise-de-bar-noire") == "chaise" and d.mot_cle_de("tabouret-de-bar-velours") == "tabouret"


def test_h1_interdit():
    assert any("H1" in e for e in d.controler("<h1>Tabouret de bar</h1>" + OK, **CTX))


def test_rendre_remplace_le_repere_par_un_lien_au_titre_du_produit():
    html = "<p>Voyez aussi le " + d.REPERE + ".</p>"
    assert d.rendre(html, "tabouret-de-bar-x", "Tabouret de bar velours vert") == (
        '<p>Voyez aussi le <a href="/products/tabouret-de-bar-x">tabouret de bar velours vert</a>.</p>')


def test_insecables_avant_ponctuation_haute():
    assert d.insecables("hauteur ? oui : non ; bien !") == "hauteur ? oui : non ; bien !"


def test_insecables_ne_touche_pas_les_attributs():
    html = '<a href="/x">lien ?</a>'
    assert d.insecables(html) == '<a href="/x">lien ?</a>'


def test_suivant_dans_l_ordre_de_la_collection_le_dernier_ne_lie_que_la_collection():
    ordres = {"col-a": ["p3", "p1", "p2"], "col-b": ["p9"]}
    mere = {"p1": "col-a", "p2": "col-a", "p3": "col-a", "p9": "col-b"}
    assert d.suivants_par_collection(ordres, mere) == {"p3": "p1", "p1": "p2", "p2": None, "p9": None}


def test_seul_dans_sa_collection_un_seul_lien_et_phrase_retiree():
    html = "<p>Voyez nos <a href=\"/collections/c\">x</a>. Pour comparer, jetez un œil au " + d.REPERE + ".</p>"
    assert d.rendre(html, None, None) == '<p>Voyez nos <a href="/collections/c">x</a>.</p>'
    ok1 = OK.replace(' et le <a href="/products/tabouret-de-bar-selle">tabouret de bar à selle</a>', "")
    assert d.controler(ok1, **dict(CTX, suivant=None)) == []


def test_fiche_hors_ligne_ne_lie_que_sa_collection():
    """Brouillon ou pas encore créée : elle arrivera en dernier, donc aucun produit suivant ; aucun produit en ligne ne la lie."""
    ordres = {"col-a": ["p3", "p1"], "col-b": []}
    mere = {"p1": "col-a", "p3": "col-a", "brouillon": "col-a", "seule": "col-b"}
    assert d.suivants_par_collection(ordres, mere) == {"p3": "p1", "p1": None, "brouillon": None, "seule": None}


def test_produit_affiche_dans_une_collection_qui_n_est_pas_la_sienne_ignore():
    ordres = {"col-a": ["p1", "intrus", "p2"]}
    mere = {"p1": "col-a", "p2": "col-a", "intrus": "col-b"}
    assert d.suivants_par_collection(ordres, mere) == {"p1": "p2", "p2": None, "intrus": None}


@pytest.mark.parametrize("avant, apres", [
    ("découvrez aussi le ", "découvrez aussi la "),
    ("jetez un œil au ", "jetez un œil à la "),
])
def test_article_accorde_quand_le_produit_suivant_est_une_chaise(avant, apres):
    html = "<p>Puis " + avant + d.REPERE + ".</p>"
    assert d.rendre(html, "chaise-de-bar-x", "Chaise de bar verte") == (
        '<p>Puis ' + apres + '<a href="/products/chaise-de-bar-x">chaise de bar verte</a>.</p>')
    assert d.rendre(html, "tabouret-x", "Tabouret de bar vert") == (
        '<p>Puis ' + avant + '<a href="/products/tabouret-x">tabouret de bar vert</a>.</p>')


def test_ordre_d_affichage_lu_dans_la_vitrine():
    """La vitrine (products.json) départage les ex æquo « meilleures ventes » autrement que l'API : c'est elle qui fait foi."""
    reponse = {"products": [{"handle": "vert"}, {"handle": "rouge"}, {"handle": "gris"}]}
    assert d.ordre_vitrine(reponse) == ["vert", "rouge", "gris"]


def test_ordre_vitrine_refuse_une_page_pleine():
    import pytest
    with pytest.raises(ValueError, match="250"):
        d.ordre_vitrine({"products": [{"handle": f"p{i}"} for i in range(250)]})


def test_une_fiche_garde_220_mots_si_elle_devient_derniere_de_sa_collection():
    """Le tri « meilleures ventes » change l'ordre : n'importe quelle fiche peut devenir la dernière et perdre sa phrase."""
    phrase = " Dans la même sélection, découvrez aussi le " + d.REPERE + "."
    court = "<p>" + " ".join(["mot"] * 215) + "." + phrase + "</p>"
    long = "<p>" + " ".join(["mot"] * 225) + "." + phrase + "</p>"
    assert any("dernière" in e for e in d.erreurs_si_derniere(court))
    assert d.erreurs_si_derniere(long) == []
