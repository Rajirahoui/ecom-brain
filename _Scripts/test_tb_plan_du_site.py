"""Plan du site HTML du store tabouret, lié depuis le pied de page (Raji, 2026-11-25 : « le sitemap doit être mis dans
le footer », après un premier essai dans l'en-tête le 24/11 ; l'en-tête est revenu à la maquette).

La page /pages/plan-du-site (modèle page.plan-du-site) liste les collections du méga-menu, tous les modèles
en ligne, les articles du blog et les pages d'aide. Règle de Raji : « tabouret de bar » dans chaque Hn ; la page
n'a donc qu'un H1, les rubriques sont des intitulés en <p>, comme dans le pied de page.
"""
import json
import re
from pathlib import Path

MANUEL = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/theme-src/manuel"
SECTION_F = MANUEL / "sections/tb-plan-du-site.liquid"
GABARIT_F = MANUEL / "templates/page.plan-du-site.json"
ENTETE = (MANUEL / "sections/tb-header.liquid").read_text(encoding="utf-8")
PIED = (MANUEL / "sections/tb-footer.liquid").read_text(encoding="utf-8")
CSS = (MANUEL / "assets/tb-commun.css").read_text(encoding="utf-8")
URL = "/pages/plan-du-site"


def _section():
    return SECTION_F.read_text(encoding="utf-8")


def test_gabarit_page_plan_du_site():
    g = json.loads(GABARIT_F.read_text(encoding="utf-8"))
    assert g["layout"] == "tb"
    assert [s["type"] for s in g["sections"].values()] == ["tb-plan-du-site"]


def test_schema_json_valide_et_unique():
    s = _section()
    assert s.count("{% schema %}") == 1
    json.loads(s.split("{% schema %}")[1].split("{% endschema %}")[0])


def test_un_seul_titre_et_il_porte_le_mot_cle():
    s = _section()
    titres = re.findall(r"<h([1-6])[^>]*>(.*?)</h\1>", s, re.S)
    assert [n for n, _ in titres] == ["1"]
    assert "tabourets de bar" in titres[0][1].lower()


def test_contenu_collections_modeles_articles_pages():
    s = _section()
    assert "linklists[section.settings.menu]" in s
    assert re.search(r"paginate collections\.all\.products by 250", s)
    assert re.search(r"paginate blogs\.actualites\.articles by 250", s)
    for page in ("/pages/contact", "/pages/politique-d-expedition", "/pages/politique-de-retour-et-remboursement",
                 "/pages/mentions-legales", "/pages/conditions-generales-de-vente", "/pages/politique-de-confidentialite"):
        assert page in s, page


def test_lien_dans_le_pied_de_page_pas_dans_l_entete():
    colonne_aide = PIED.split('<p class="t">Aide</p>')[1].split("</ul>")[0]
    assert URL in colonne_aide
    assert URL not in ENTETE


def test_style_du_plan():
    assert re.search(r"\.tb \.tb-plan\{", CSS)


def test_entete_revenu_a_la_maquette():
    """Le resserrement du menu (24/11) ne servait qu'au 6e lien : retiré avec lui."""
    for trace in ("entete-6-liens", "entete-etroit", "tb-plan-lien"):
        assert trace not in CSS, trace
