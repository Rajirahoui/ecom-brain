"""Tests du robot blog du store tabouret de bar (tb_blog.py)."""
import re
from datetime import datetime, timezone

import tb_blog as b

FILE = [
    {"n": 1, "h1": "Quelle hauteur de tabouret de bar choisir ?", "statut": "publie"},
    {"n": 2, "h1": "Quelle hauteur de tabouret pour un bar de 90 cm ?", "statut": "a_faire"},
    {"n": 15, "h1": "Comment bien choisir son tabouret de bar ?", "statut": "a_faire"},
]


def test_suivant_prend_le_premier_a_faire():
    assert b.suivant(FILE, [])["n"] == 2


def test_suivant_saute_un_titre_deja_sur_le_blog():
    deja = ["Quelle hauteur de tabouret pour un bar de 90 cm ?"]
    assert b.suivant(FILE, deja)["n"] == 15


def test_suivant_compare_sans_accents_ni_casse():
    deja = ["QUELLE HAUTEUR DE TABOURET POUR UN BAR DE 90 CM ?"]
    assert b.suivant(FILE, deja)["n"] == 15


def test_suivant_none_quand_tout_est_fait():
    assert b.suivant([{"n": 1, "h1": "x", "statut": "publie"}], []) is None


def test_publie_aujourdhui_vrai_si_un_article_du_jour():
    jour = datetime(2026, 11, 24).date()
    arts = [{"publishedAt": "2026-11-24T08:30:00Z"}]
    assert b.publie_aujourdhui(arts, jour, tz=timezone.utc)


def test_publie_aujourdhui_faux_si_hier_ou_brouillon():
    jour = datetime(2026, 11, 24).date()
    arts = [{"publishedAt": "2026-11-23T22:00:00Z"}, {"publishedAt": None}]
    assert not b.publie_aujourdhui(arts, jour, tz=timezone.utc)


BON = """<p>Pour un plan de 90 cm, prenez un <strong>tabouret de bar</strong> de <strong>65 cm d'assise</strong>. <a href="/">tabouret de bar</a></p>
<div class="tb-produits"><div class="tb-produit"><p class="tb-produit-nom">A</p><a class="tb-produit-btn" href="/products/a">Voir</a></div></div>
<h2>La hauteur du tabouret de bar selon le plan</h2><p>Mesurez la <strong>hauteur d'assise</strong> sous le <strong>plan de travail</strong> de l'<strong>îlot de cuisine</strong>, avec un <strong>écart de 25 à 30 cm</strong>.</p>
<h3>Un tabouret de bar pour un îlot de 90 cm</h3><p>Les <strong>tabourets de bar de cuisine</strong> gardent un <strong>repose-pieds</strong> bas.</p>
<ul><li>Îlot de 90 cm : assise de 65 cm.</li><li>Bar de 110 cm : assise de 75 cm.</li></ul>
<h2>Les matières du tabouret de bar</h2><p>Le <strong>velours</strong>, le <strong>simili cuir</strong> et le <strong>bois massif</strong> vivent bien sur un <strong>piètement en métal noir</strong>, avec un <strong>entretien facile</strong>.</p>
<ul><li>Pieds stables.</li><li>Repose-pieds.</li></ul>
<h2>Le tabouret de bar réglable</h2><p>Un <strong>vérin à gaz</strong> sur <strong>pied central</strong>, une <strong>rotation à 360°</strong> et une <strong>hauteur réglable</strong> : le <strong>tabouret haut de bar</strong> suit chaque plan.</p>
<h2>Questions fréquentes sur le tabouret de bar</h2>
<h3>Quelle hauteur de tabouret de bar pour 110 cm ?</h3><p>75 cm.</p>
<h3>Un tabouret de bar réglable convient-il ?</h3><p>Oui.</p>
<h3>Combien de tabourets de bar par îlot ?</h3><p>Trois, avec <strong>60 cm par personne</strong> et une <strong>assise rembourrée</strong>.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"Quelle hauteur de tabouret de bar pour 110 cm ?","acceptedAnswer":{"@type":"Answer","text":"75 cm."}},
{"@type":"Question","name":"Un tabouret de bar réglable convient-il ?","acceptedAnswer":{"@type":"Answer","text":"Oui."}},
{"@type":"Question","name":"Combien de tabourets de bar par îlot ?","acceptedAnswer":{"@type":"Answer","text":"Trois."}}]}</script>"""


def test_lint_accepte_un_article_conforme():
    assert b.lint(BON, "Quelle hauteur de tabouret de bar choisir ?") == []


def test_lint_refuse_un_titre_sans_tabouret_de_bar():
    html = BON.replace("<h2>La hauteur du tabouret de bar selon le plan</h2>", "<h2>La hauteur selon le plan</h2>")
    assert any("Hn sans" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_refuse_un_h1_sans_tabouret_de_bar():
    assert any("H1" in e for e in b.lint(BON, "Quelle hauteur choisir ?"))


def test_lint_accepte_tabourets_haut_de_bar():
    html = BON.replace("Un tabouret de bar pour un îlot", "Des tabourets hauts de bar pour un îlot")
    assert b.lint(html, "Quelle hauteur de tabouret de bar choisir ?") == []


def test_lint_refuse_plus_de_trois_liens():
    html = BON.replace("<p>75 cm.</p>", '<p><a href="/a">a</a> <a href="/b">b</a></p>')
    assert any("liens" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_refuse_tiret_long_et_markdown():
    errs = b.lint(BON.replace("75 cm.</p>", "75 cm — **oui**.</p>", 1), "Quelle hauteur de tabouret de bar choisir ?")
    assert any("tiret" in e for e in errs) and any("**" in e for e in errs)


def test_lint_refuse_bloc_sources():
    html = BON + "<h2>Sources sur le tabouret de bar</h2>"
    assert any("Sources" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_exige_produits_avant_le_premier_h2():
    bloc = '<div class="tb-produits"><div class="tb-produit"><p class="tb-produit-nom">A</p><a class="tb-produit-btn" href="/products/a">Voir</a></div></div>'
    html = BON.replace(bloc + "\n", "").replace("<h2>Questions", bloc + "<h2>Questions")
    assert any("produit" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_exige_une_faq_jsonld_d_au_moins_trois_questions_visibles():
    html = BON.replace("<h3>Combien de tabourets de bar par îlot ?</h3>", "<h3>Autre tabouret de bar ?</h3>")
    assert any("FAQ" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_intro_trop_longue():
    longue = "<p>" + " ".join(["mot"] * 120) + ' <strong>tabouret de bar</strong> <a href="/">tabouret de bar</a></p>'
    html = longue + BON.split("</p>", 1)[1]
    assert any("intro" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_trop_peu_de_strong():
    html = BON.replace("<strong>", "<b>").replace("</strong>", "</b>")
    assert any("strong" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


T = "Quelle hauteur de tabouret de bar choisir ?"


def _sans_strong(html: str, textes: list[str]) -> str:
    for t in textes:
        html = html.replace(f"<strong>{t}</strong>", t, 1)
    return html


# Raji, 30/11 : « une vingtaine de mots en strong par blog, bien répartis » :
# le mot-clé principal et les mots-clés sémantiques.
def test_lint_exige_une_vingtaine_de_strong():
    html = _sans_strong(BON, ["velours", "simili cuir", "bois massif", "vérin à gaz", "pied central",
                              "repose-pieds", "entretien facile", "rotation à 360°", "hauteur réglable"])
    assert any("strong" in e for e in b.lint(html, T))


def test_lint_refuse_plus_de_25_strong():
    html = BON.replace("<p>Oui.</p>", "<p>" + " ".join(f"<strong>mot {i}</strong>" for i in range(6)) + "</p>")
    assert any("strong" in e for e in b.lint(html, T))


def test_lint_ne_compte_pas_le_strong_conseil():
    html = _sans_strong(BON, ["entretien facile", "hauteur réglable", "assise rembourrée"])
    html = html.replace("<p>Oui.</p>", "<blockquote><p><strong>Conseil :</strong> oui.</p></blockquote>")
    assert any("strong" in e for e in b.lint(html, T))


def test_lint_refuse_un_strong_en_double():
    html = BON.replace("<strong>entretien facile</strong>", "<strong>Velours</strong>")
    assert any("double" in e for e in b.lint(html, T))


def test_lint_exige_le_mot_cle_principal_en_strong():
    html = _sans_strong(BON, ["tabourets de bar de cuisine", "tabouret haut de bar"])
    html = html.replace("<strong>tabouret de bar</strong>", "tabouret de bar")
    assert any("mot-clé principal" in e for e in b.lint(html, T))


def test_lint_exige_un_strong_dans_chaque_section_h2():
    html = _sans_strong(BON, ["60 cm par personne", "assise rembourrée"])
    assert any("Questions fréquentes" in e for e in b.lint(html, T))


def test_lint_exige_un_strong_dans_l_intro():
    html = _sans_strong(BON, ["tabouret de bar", "65 cm d'assise"])
    assert any("intro" in e and "strong" in e for e in b.lint(html, T))


def test_lint_refuse_une_section_qui_concentre_les_strong():
    html = BON.replace("bas.</p>", "bas, <strong>assise haute</strong>.</p>")
    assert any("La hauteur du tabouret de bar selon le plan" in e for e in b.lint(html, T))


def test_lint_refuse_un_strong_trop_long():
    html = BON.replace("<strong>entretien facile</strong>",
                       "<strong>un entretien vraiment facile pour toute la famille</strong>")
    assert any("mots" in e and "strong" in e for e in b.lint(html, T))


def test_lint_exige_deux_listes_a_puces():
    # Raji, 26/11 : « il faut des blogs avec aussi des listes à puces »
    html = re.sub(r"<ul>.*?</ul>\n", "", BON, count=1, flags=re.S)
    assert any("listes à puces" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_ne_compte_pas_une_liste_d_un_seul_point():
    html = BON.replace("<ul><li>Pieds stables.</li><li>Repose-pieds.</li></ul>", "<ul><li>Pieds stables.</li></ul>")
    assert any("listes à puces" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_blocs_devinette_intro_puis_une_section_par_h2_sans_produits_ni_jsonld():
    blocs = b.blocs_devinette(BON)
    assert [n for n, _ in blocs] == ["00-intro", "01-section", "02-section", "03-section", "04-section"]
    assert "Voir" not in blocs[0][1] and "FAQPage" not in blocs[-1][1]
    assert blocs[1][1].startswith("La hauteur du tabouret de bar selon le plan")


def test_prep_devinettes_masque_tabouret_et_bar(tmp_path):
    b.prep_devinettes(BON, tmp_path)
    t = (tmp_path / "blog" / "00-intro.txt").read_text(encoding="utf-8")
    assert "███" in t and "tabouret" not in t.split('"""')[1].lower()
    assert (tmp_path / "blog" / "mots.json").exists()


def test_lint_refuse_les_styles_en_ligne():
    html = BON.replace("<p>Oui.</p>", '<p style="color:red">Oui.</p>')
    assert any("style" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_lint_refuse_une_description_sous_le_produit():
    html = BON.replace('<p class="tb-produit-nom">A</p>', '<p class="tb-produit-nom">A</p><p>Assise à 65 cm.</p>')
    assert any("description" in e for e in b.lint(html, "Quelle hauteur de tabouret de bar choisir ?"))


def test_typo_fr_espace_insecable_avant_la_ponctuation_double_hors_balises_et_script():
    h = '<h2>Tabouret de bar : deux familles ?</h2><p>Oui ! Non ; peut-être.</p><script>{"a": "b ?"}</script>'
    t = b.typo_fr(h)
    assert "bar : deux familles ?" in t and "Oui !" in t and "Non ;" in t
    assert '{"a": "b ?"}' in t
