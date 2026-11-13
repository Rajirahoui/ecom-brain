import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import tb_theme_build as tb  # noqa: E402


def test_image_devient_reglage_avec_defaut(monkeypatch):
    monkeypatch.setattr(tb, "PHOTOS", {"https://x.test/a.jpg?w=1&v=2": {"nom": "provisoire-01-a.jpg"}})
    frag, reglages, defauts = tb.images_en_reglages('<div><img loading="lazy" src="https://x.test/a.jpg?w=1&amp;v=2" alt="Un tabouret \'gris\'"></div>')
    assert reglages == [{"type": "image_picker", "id": "img_1", "label": "Photo 1 — Un tabouret 'gris'"}]
    assert defauts == {"img_1": "shopify://shop_images/provisoire-01-a.jpg"}
    assert "section.settings.img_1 | image_url: width: 1800 | image_tag: alt: \"Un tabouret 'gris'\"" in frag
    assert '<div class="tb-vide"></div>' in frag
    assert "<img" not in frag


def test_liens_remplaces_dans_l_ordre_et_ancres_gardees():
    out = tb.remplacer_liens('<a href="#">A</a><a href="#hauteurs">B</a><a href="#">C</a><a href="#">D</a>', ["/1", "/2"])
    assert out == '<a href="/1">A</a><a href="#hauteurs">B</a><a href="/2">C</a><a href="#">D</a>'


def test_sprite_sans_tiktok():
    s = tb.sprite(['<symbol id="i-a" viewBox="0 0 1 1"><path/></symbol><symbol id="i-tiktok" viewBox="0 0 1 1"></symbol>',
                   '<symbol id="i-a" viewBox="0 0 1 1"><path/></symbol>'])
    assert s.count("<symbol") == 1 and "tiktok" not in s


def test_faq_jsonld_ignore_les_reponses_a_completer():
    frag = ('<details open><summary>Quelle hauteur ?</summary><p>Retirez <strong>25 à 30 cm</strong>.</p></details>'
            '<details><summary>Montés ?</summary><p>[À confirmer avec le fournisseur.]</p></details>'
            '<details><summary>Retour ?</summary><p>Vous avez 14 jours. [Adresse à écrire.]</p></details>')
    s = tb.faq_jsonld(frag)
    assert s.startswith('<script type="application/ld+json">') and s.endswith("</script>")
    data = json.loads(s[len('<script type="application/ld+json">'):-len("</script>")])
    assert data["@type"] == "FAQPage"
    assert data["mainEntity"] == [{"@type": "Question", "name": "Quelle hauteur ?",
                                   "acceptedAnswer": {"@type": "Answer", "text": "Retirez 25 à 30 cm."}}]


def _hn_accueil():
    import re
    f = tb.construire()
    index = json.loads(f["templates/index.json"])
    hn = []
    for cle in index["order"]:
        sec = index["sections"][cle]
        if sec.get("disabled"):
            continue
        corps = f[f"sections/{sec['type']}.liquid"].split("{% schema %}")[0]
        hn += [(m.group(1), re.sub(r"<[^>]+>", " ", m.group(2)).split(), sec["type"])
               for m in re.finditer(r"<(h[1-6])\b[^>]*>(.*?)</\1>", corps, re.S)]
    return f, [(n, " ".join(t), s) for n, t, s in hn]


def test_accueil_hierarchie_seo():
    f, hn = _hn_accueil()
    assert [t for n, t, _ in hn if n == "h1"] == ["Tabourets de bar à la bonne hauteur"]
    assert [t for n, t, _ in hn if n == "h2"] == [
        "Des tabourets de bar pour votre îlot central",
        "Nos tabourets de bar coups de cœur",
        "Quelle hauteur de tabouret de bar choisir ?",
        "Un tabouret haut pour chaque style de cuisine",
        "Le guide des hauteurs de tabouret de bar",
        "Des tabourets hauts chiffrés au centimètre",
        "Vos questions sur les tabourets de bar",
        "Chaise ou tabouret de bar : comment bien choisir",
    ]
    assert len([1 for n, _, _ in hn if n == "h3"]) == 13
    assert [t for n, t, _ in hn if n == "h4"] == [
        "Plan de travail ou îlot de 90 cm", "Bar ou îlot haut de 105 à 110 cm", "Plusieurs hauteurs à la maison"]
    assert not [1 for n, _, _ in hn if n in ("h5", "h6")]
    sans_hn = {"tb-zen", "tb-reassurance", "tb-lettre", "tb-phrase", "tb-manifeste", "tb-mosaique"}
    assert not [s for _, _, s in hn if s in sans_hn]
    for fichier in ("sections/tb-header.liquid", "sections/tb-footer.liquid"):
        assert "<h1" not in f[fichier] and "<h2" not in f[fichier] and "<h3" not in f[fichier]


def test_accueil_mots_semantiques_et_faq():
    f, _ = _hn_accueil()
    index = json.loads(f["templates/index.json"])
    texte = " ".join(f[f"sections/{index['sections'][c]['type']}.liquid"] for c in index["order"]
                     if not index["sections"][c].get("disabled")).lower()
    for mot in ["îlot central", "plan de travail", "plan snack", "comptoir", "hauteur d'assise", "repose-pieds",
                "piètement", "assise rembourrée", "dossier", "vérin à gaz", "coin repas", "cuisine ouverte",
                "petit-déjeuner", "apéritif"]:
        assert mot in texte, mot
    faq = f["sections/tb-faq.liquid"]
    assert faq.count("<summary>") == 9
    assert '"@type": "FAQPage"' in faq and "Pourquoi les tabourets de bar sont-ils hauts ?" in faq
    assert "mesuré à la main" not in texte and "qui tient des années" not in texte and "nouveau :" not in texte


def test_layout_donnees_structurees_accueil():
    layout = tb.construire()["layout/tb.liquid"]
    assert "template.name == 'index'" in layout
    assert '"@type": "Organization"' in layout and '"@type": "WebSite"' in layout


def test_faq_produit_emet_faqpage():
    s = tb.construire()["sections/tb-p-faq.liquid"]
    assert '"@type": "FAQPage"' in s and '"@type": "Question"' in s
    assert "q[0] | strip | json" in s and "q[1] | strip | json" in s
    assert "unless q[1] contains '['" in s


def test_layout_title_et_meta_de_l_accueil_depuis_les_metafields():
    layout = tb.construire()["layout/tb.liquid"]
    assert "shop.metafields.global.title_tag.value" in layout
    assert "shop.metafields.global.description_tag.value" in layout
    assert "<title>{{ titre_page }}" in layout and 'content="{{ description_page | escape }}"' in layout


def test_construire_accueil_complet():
    f = tb.construire()
    index = json.loads(f["templates/index.json"])
    assert index["layout"] == "tb"
    assert len(index["order"]) == 17
    assert index["sections"]["tb_avis"]["disabled"] is True
    assert index["sections"]["tb_chez_vous"]["disabled"] is True
    assert "<img" not in f["sections/tb-heros.liquid"]
    assert "{%- form 'customer'" in f["sections/tb-lettre.liquid"]
    assert ".tb .entete" in f["assets/tb-accueil.css"]
