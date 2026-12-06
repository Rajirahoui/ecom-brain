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
    # Raji (28/11) : des H2 courts, qui disent ce que la section montre.
    assert [t for n, t, _ in hn if n == "h2"] == [
        "Nos collections de tabourets de bar",
        "Des tabourets de bar pour votre îlot central",
        "Nos tabourets de bar coups de cœur",
        "Quelle hauteur de tabouret de bar choisir ?",
        "Nos styles de tabourets de bar",
        "Le guide des hauteurs de tabouret de bar",
        "Des tabourets de bar chiffrés au centimètre",
        "Vos questions sur les tabourets de bar",
        "Chaise ou tabouret de bar : comment bien choisir",
        "Nos conseils pour choisir votre tabouret de bar",
    ]
    # 13 + le titre (H3) des cartes de la section blog (Raji, 30/11)
    assert len([1 for n, _, _ in hn if n == "h3"]) == 14
    assert [t for n, t, _ in hn if n == "h4"] == [
        "Tabouret de bar pour un plan de travail de 90 cm", "Tabouret de bar pour un bar de 105 à 110 cm",
        "Un tabouret de bar réglable pour toute la famille"]
    assert not [1 for n, _, _ in hn if n in ("h5", "h6")]
    sans_hn = {"tb-zen", "tb-reassurance", "tb-lettre", "tb-phrase", "tb-manifeste"}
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


def _corps(f, nom):
    import re
    c = f[f"sections/{nom}.liquid"].split("{% schema %}")[0]
    texte = re.sub(r"<(h[1-6])\b.*?</\1>", " ", c, flags=re.S)
    texte = re.sub(r"\{[%{].*?[%}]\}|<[^>]+>", " ", texte, flags=re.S)
    return c, len(texte.split())


def test_hauteurs_et_guide_image_et_vrai_texte():
    f = tb.construire()
    for nom, mots_min in (("tb-hauteurs", 60), ("tb-annonce-marque", 110)):
        c, n = _corps(f, nom)
        assert "section.settings.img_1" in c, nom
        assert c.count("<strong>") >= 4, nom
        assert n >= mots_min, (nom, n)
        assert 'class="puces"' not in c
    assert "<ol" in f["sections/tb-annonce-marque.liquid"]
    assert f["sections/tb-hauteurs.liquid"].count("<h3>") == 4


def test_accueil_assez_de_strong_et_chapeaux():
    f = tb.construire()
    index = json.loads(f["templates/index.json"])
    total = sum(f[f"sections/{index['sections'][c]['type']}.liquid"].count("<strong>") for c in index["order"]
                if not index["sections"][c].get("disabled"))
    assert total >= 30, total
    ilot, n = _corps(f, "tb-ilot")
    assert "etoiles" not in ilot and "pc-avis" not in ilot and 'class="pc"' not in ilot
    assert ilot.count("<strong>") >= 4 and n >= 70 and "btn btn-noir" in ilot, n
    # règle de Raji (13/11) : pas de texte d'explication sous un H2 suivi de produits ou de tuiles
    for nom in ("tb-coups-de-coeur", "tb-styles"):
        assert 'class="chapeau' not in f[f"sections/{nom}.liquid"], nom
    assert "[Ton histoire" not in f["sections/tb-promesse.liquid"]


def test_accueil_aucun_gras_en_double():
    import re
    f = tb.construire()
    index = json.loads(f["templates/index.json"])
    gras = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", g)).strip().lower()
            for c in index["order"] if not index["sections"][c].get("disabled")
            for g in re.findall(r"<strong>(.*?)</strong>", f[f"sections/{index['sections'][c]['type']}.liquid"], re.S)]
    assert len(gras) == len(set(gras)), sorted(g for g in set(gras) if gras.count(g) > 1)


def test_tous_les_cta_sont_noirs():
    import re
    f = tb.construire()
    assert ".tb .btn-ligne{" in f["assets/tb-fiche.css"]
    for css in (f["assets/tb-accueil.css"], f["assets/tb-fiche.css"]):
        for sel in (r"\.tb \.btn-clair\{", r"\.tb \.btn-ligne\{", r"\.tb \.heros \.btn\{"):
            regles = re.findall(sel + r"[^}]*\}", css)
            assert not regles or any("background:var(--noir)" in r and "color:var(--blanc)" in r for r in regles), sel
            assert not [r for r in regles if "background:" in r and "background:var(--noir)" not in r], regles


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
    assert len(index["order"]) == 18
    assert index["sections"]["tb_avis"]["disabled"] is True
    assert index["sections"]["tb_chez_vous"]["disabled"] is True
    assert "<img" not in f["sections/tb-heros.liquid"]
    assert "{%- form 'customer'" in f["sections/tb-lettre.liquid"]
    assert ".tb .entete" in f["assets/tb-accueil.css"]


def test_chaque_hn_de_l_accueil_contient_tabouret_de_bar():
    """Règle de Raji (13/11) : « tabouret de bar » dans TOUS les Hn, H1 à H4 ; il peut être coupé (« tabourets hauts de bar »)."""
    import re
    _, hn = _hn_accueil()
    # Le titre d'un article (section blog, Raji 30/11) porte toujours le mot-clé : tb_blog.lint refuse
    # de publier un article dont le H1 ne contient pas « tabouret de bar ».
    sans = [(n, t) for n, t, s in hn if not re.search(r"tabourets?\b(?:\s+[\wéèêà'-]+){0,2}\s+de\s+bar", t, re.I)
            and not (s == "tb-blog-accueil" and t == "{{ a.title | escape }}")]
    assert not sans, sans


def test_titres_des_sections_produit_contiennent_tabouret_de_bar():
    import re
    f = tb.construire()
    for nom in ("tb-p-hauteur", "tb-p-etapes", "tb-p-solidite", "tb-p-compare", "tb-p-faq", "tb-p-aimerez"):
        for h in re.findall(r"<h[1-6][^>]*>(.*?)</h[1-6]>", f[f"sections/{nom}.liquid"], re.S):
            texte = re.sub(r"\{[%{].*?[%}]\}|<[^>]+>", " ", h, flags=re.S)
            assert re.search(r"tabourets?(?:\s+\S+){0,2}\s+de\s+bar", texte, re.I), (nom, texte)


COLL_SECTION = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/theme-src/manuel/sections/tb-collection.liquid"


def test_section_collection_bloc_bas():
    s = COLL_SECTION.read_text(encoding="utf-8")
    assert "collection.metafields.tbar.texte_bas" in s
    assert '<details class="tb-coll-seo">' in s
    assert s.index('<details class="tb-coll-seo">') > s.index("endpaginate")
    summary = s[s.index("<summary"):s.index("</summary>")]
    assert "<h" not in summary and "texte_bas_bouton" in summary


def test_section_sans_metafield_rien():
    s = COLL_SECTION.read_text(encoding="utf-8")
    debut = s.index("if collection.metafields.tbar.texte_bas != blank")
    assert debut < s.index('<details class="tb-coll-seo">') < s.index("endif", debut)


def test_section_collection_faq_h2_h3_et_jsonld():
    s = COLL_SECTION.read_text(encoding="utf-8")
    debut = s.index("if collection.metafields.tbar.faq != blank")
    assert s.index('<details class="tb-coll-seo">') < debut  # la FAQ vient après le texte du bas
    faq = s[debut:s.index("{% schema %}")]
    assert "<h2" in faq and "collection.metafields.tbar.faq_titre" in faq
    assert "<summary><h3>" in faq.replace(" ", "")  or "<summary><h3" in faq
    assert '"@type": "FAQPage"' in faq and "| json" in faq


def test_faq_collection_reponse_en_gras_et_jsonld_sans_balise():
    s = COLL_SECTION.read_text(encoding="utf-8")
    faq = s[s.index("if collection.metafields.tbar.faq != blank"):s.index("{% schema %}")]
    assert "<p>{{ q[1] | strip }}</p>" in faq            # le <strong> de la réponse s'affiche
    assert "q[1] | strip | strip_html | json" in faq      # FAQPage : texte sans balise


def _produit(f):
    import re
    return json.loads(re.sub(r"^\s*/\*.*?\*/", "", f["templates/product.json"], flags=re.S))


def test_fiche_sections_image_texte():
    """Raji, 2026-11-27 : deux sections image + texte communes à toutes les fiches (hauteur, solidité)."""
    import re
    f = tb.construire()
    for nom in ("tb-p-hauteur", "tb-p-solidite"):
        c, n = _corps(f, nom)
        assert "section.settings.image" in c, nom
        assert "<svg" not in c, nom
        assert c.count("<strong>") >= 4, nom
        assert n >= 90, (nom, n)
        assert not re.search(r"chine|china|temu", c, re.I), nom


def test_fiche_ordre_et_images():
    f = tb.construire()
    p = _produit(f)
    assert p["order"][:5] == ["main", "avis", "hauteur", "etapes", "solidite"], p["order"]
    assert p["sections"]["solidite"]["type"] == "tb-p-solidite"
    # Raji, 2026-11-28 : les sections partent en ligne sans photo ; la vraie photo (Codex) s'ajoutera plus tard.
    for cle in ("hauteur", "solidite"):
        img = p["sections"][cle]["settings"].get("image")
        assert img is None or img.startswith("shopify://shop_images/tabouret-de-bar-"), cle


def test_fiche_sections_sans_photo_en_texte_seul():
    """Sans photo, la section passe en texte seul : pas de case vide à la place de l'image."""
    f = tb.construire()
    for nom in ("tb-p-hauteur", "tb-p-solidite"):
        c = f[f"sections/{nom}.liquid"]
        assert "p-img-txt--sans-photo" in c and "tb-vide" not in c, nom
    assert ".tb .p-img-txt--sans-photo{" in f["assets/tb-commun.css"]


def test_fiche_aucun_gras_en_double():
    import re
    f = tb.construire()
    p = _produit(f)
    gras = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", g)).strip().lower()
            for c in p["order"] if not p["sections"][c].get("disabled")
            for g in re.findall(r"<strong>(.*?)</strong>", f[f"sections/{p['sections'][c]['type']}.liquid"], re.S)
            if "{{" not in g]  # la note (« 4,7/5 ») se répète exprès : étoiles du haut et section avis du bas
    assert len(gras) == len(set(gras)), sorted(g for g in set(gras) if gras.count(g) > 1)


def test_fiche_selecteur_de_lots():
    # Raji, 2026-11-28 : « Combien de tabourets ? » sous la couleur, paliers selon le format de vente.
    f = tb.construire()
    produit = f["sections/tb-produit.liquid"]
    assert "{% render 'tb-lots'" in produit
    assert produit.index("render 'tb-lots'") < produit.index('id="btn-ajouter"')
    s = f["snippets/tb-lots.liquid"]
    assert 'name="quantity"' in s  # la quantité choisie part avec le formulaire, le panier suit
    assert "Combien de tabourets" in s
    assert "'1,2,4'" in s and "'1,2,3'" in s  # à l'unité : 1/2/4 ; lot de 2 : 1/2/3 lots
    assert "prix-collant" in s and "prix-btn" in s
    for interdit in ("chine", "china", "temu"):
        assert interdit not in s.lower()


def test_bandeau_promo_d_hiver():
    h = tb.construire()["sections/tb-header.liquid"]
    assert "Promo d'hiver" in h


def test_panier_ligne_au_prix_du_lot():
    # La remise de lot (rangée par Shopify au niveau du panier) s'affiche sous la ligne, au prix de la fiche.
    f = tb.construire()
    for nom in ("snippets/tb-panier-article.liquid", "sections/tb-panier-page.liquid"):
        s = f[nom]
        assert "item.discount_allocations" in s, nom
        assert "original_line_price | minus: remise_ligne" in s, nom
    for nom in ("sections/tb-panier.liquid", "sections/tb-panier-page.liquid"):
        assert "remise.target_type == 'line_item'" in f[nom], nom


def _accueil_actif():
    f = tb.construire()
    index = json.loads(f["templates/index.json"])
    return f, index, [index["sections"][c]["type"] for c in index["order"] if not index["sections"][c].get("disabled")]


def test_accueil_phrase_cachee():
    """Raji (28/11) : la phrase « Le bon tabouret de bar se choisit au centimètre près… » est cachée."""
    _, index, actives = _accueil_actif()
    assert index["sections"]["tb_phrase"]["disabled"] is True
    assert "tb-phrase" not in actives


def test_accueil_jamais_deux_fois_le_meme_lien():
    """Règle des 2 liens (La Meute, SEO On-Site leçon 16) : un lien n'apparaît qu'une fois dans l'accueil."""
    import re
    f, _, actives = _accueil_actif()
    liens = [h for t in actives for h in re.findall(r'href="([^"{]+)"', f[f"sections/{t}.liquid"].split("{% schema %}")[0])]
    assert len(liens) == len(set(liens)), sorted({h for h in liens if liens.count(h) > 1})


def test_accueil_bouton_de_la_banniere_vers_une_collection():
    import re
    f, _, _ = _accueil_actif()
    assert re.findall(r'<a class="btn" href="([^"]+)"', f["sections/tb-heros.liquid"]) == ["/collections/all"]


def test_accueil_aucun_h2_cliquable():
    """Raji (28/11, soir) : un H2 n'est jamais un lien cliquable."""
    import re
    f, _, actives = _accueil_actif()
    for t in set(actives):
        for h2 in re.findall(r"<h2\b[^>]*>(.*?)</h2>", f[f"sections/{t}.liquid"], re.S):
            assert "<a" not in h2, (t, h2)


def test_accueil_liens_sous_le_h2_seulement():
    """Raji (28/11, soir) : ni H2 cliquable, ni lien à côté du H2 ; les liens sont les collections, produits
    ou CTA sous le H2."""
    f, _, actives = _accueil_actif()
    for t in set(actives):
        assert "lien-voir" not in f[f"sections/{t}.liquid"], t
    attendus = {
        "tb-ilot": '<a class="btn btn-noir" href="/collections/tabouret-de-bar-cuisine">',
        "tb-annonce-marque": '<a class="btn btn-noir" href="/blogs/actualites/quelle-hauteur-de-tabouret-de-bar-choisir">',
    }
    for nom, lien in attendus.items():
        assert lien in f[f"sections/{nom}.liquid"], nom


def test_accueil_coups_de_coeur_onglet_1_depuis_une_collection():
    f, index, _ = _accueil_actif()
    s = f["sections/tb-coups-de-coeur.liquid"]
    assert '"id": "collection_1"' in s and "section.settings.collection_1" in s
    assert index["sections"]["tb_coups_de_coeur"]["settings"]["collection_1"] == "tabouret-de-bar-coups-de-coeur"


def test_aucun_mot_fournisseur_visible_dans_le_theme():
    """Raji (28/11) : le mot « fournisseur » n'apparaît nulle part sur le site (les commentaires Liquid ne s'affichent pas)."""
    import re
    f = tb.construire()
    for nom, c in f.items():
        if nom.startswith("locales/") and nom.endswith(".schema.json"):
            continue  # libellés de l'éditeur de thème, jamais montrés au client
        visible = re.sub(r"\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}", "", c, flags=re.S)
        assert not re.search(r"fournisseu?r", visible, re.I), nom


def test_faq_accueil_sans_brouillon_et_complete():
    import re
    f = tb.construire()
    faq = f["sections/tb-faq.liquid"]
    reponses = re.findall(r"<summary>.*?</summary>\s*<p>(.*?)</p>", faq, re.S)
    assert len(reponses) == 9 and not [r for r in reponses if "[" in r], reponses
    assert faq.count('"@type": "Question"') == 9


def test_titres_fiche_point_d_interrogation_insecable():
    import re
    f = tb.construire()
    for nom in ("tb-p-hauteur", "tb-p-solidite"):
        for h in re.findall(r"<h2\b[^>]*>(.*?)</h2>", f[f"sections/{nom}.liquid"], re.S):
            assert " ?" not in h, (nom, h)


# --- Section blog de l'accueil (Raji, 30/11 : « une section blog dans la page d'accueil, en dessous ») ---

def _blog_accueil():
    f, index, actives = _accueil_actif()
    return f, index, actives, f["sections/tb-blog-accueil.liquid"].split("{% schema %}")[0]


def test_accueil_section_blog_apres_le_texte_seo():
    _, index, actives, _ = _blog_accueil()
    assert index["order"].index("tb_blog_accueil") == index["order"].index("tb_texte_seo") + 1
    assert "tb-blog-accueil" in actives


def test_accueil_section_blog_un_lien_par_carte_et_cta_noir():
    import re
    _, _, _, corps = _blog_accueil()
    assert re.findall(r"<h2\b[^>]*>(.*?)</h2>", corps, re.S) == ["Nos conseils pour choisir votre tabouret de bar"]
    assert '<a class="btn btn-noir" href="/blogs/actualites">Voir tous nos guides</a>' in corps
    carte = re.search(r"{%-? capture cartes -?%}(.*?){%-? endcapture -?%}", corps, re.S).group(1)
    liens = re.findall(r"<a\b[^>]*>.*?</a>", carte, re.S)
    assert len(liens) == 1 and "Lire le guide" in liens[0] and 'href="{{ a.url }}"' in liens[0]
    assert "<img" not in liens[0] and "image_tag" not in liens[0] and "<h3" not in liens[0]
    assert "<h3" in carte and "image_tag" in carte


def test_accueil_section_blog_exclut_les_articles_deja_lies():
    import re
    f, index, actives, _ = _blog_accueil()
    deja = {h for t in set(actives) if t != "tb-blog-accueil"
            for h in re.findall(r'href="/blogs/actualites/([^"{]+)"', f[f"sections/{t}.liquid"].split("{% schema %}")[0])}
    assert deja
    exclus = index["sections"]["tb_blog_accueil"]["settings"]["exclus"]
    assert {e.strip() for e in exclus.split(",")} == deja
    schema = json.loads(f["sections/tb-blog-accueil.liquid"].split("{% schema %}")[1].split("{% endschema %}")[0])
    assert {e.strip() for e in schema["settings"][0]["default"].split(",")} == deja


def test_accueil_section_blog_trois_articles_et_rien_sans_article():
    import re
    _, _, _, corps = _blog_accueil()
    assert re.search(r"{%-? if n == 3 -?%}\s*{%-? break -?%}", corps)
    assert re.search(r"{%-? if n > 0 -?%}.*<h2", corps, re.S)


def test_accueil_section_blog_compare_le_handle_sans_le_blog():
    """En ligne, article.handle vaut « actualites/<handle> » (trace en préversion, 30/11) : sans retirer
    le blog, aucun article n'est jamais exclu et l'article « bar de 110 cm » apparaissait deux fois."""
    import re
    _, _, _, corps = _blog_accueil()
    assert re.search(r"assign ah = a\.handle \| split: '/' \| last", corps)
    assert "if ah == h" in corps and "a.handle == h" not in corps


# --- Aucun Hn hors SEO, sur tout le site (Raji, 06/12 : « si on en a qui ne sont pas optimisés SEO, supprimer »,
# bannière cookies comprise) ---

def _sans_commentaire_json(s: str) -> dict:
    import re
    return json.loads(re.sub(r"^\s*/\*.*?\*/", "", s, flags=re.S))


def _hn(liquid: str) -> list[str]:
    import re
    return re.findall(r"<h[1-6]\b[^>]*>(.*?)</h[1-6]>", liquid.split("{% schema %}")[0], re.S)


def test_hn_de_toutes_les_sections_de_la_fiche_portent_le_mot_cle():
    """Toutes les sections actives du gabarit produit ; un titre réglable vaut la valeur du gabarit (sinon le
    défaut du schema). Le H1 = titre du produit, contrôlé à l'envoi par tb_produits."""
    import re
    f = tb.construire()
    gabarit = _sans_commentaire_json(f["templates/product.json"])
    for cle, sec in gabarit["sections"].items():
        if sec.get("disabled"):
            continue
        liquid = f[f"sections/{sec['type']}.liquid"]
        schema = json.loads(liquid.split("{% schema %}")[1].split("{% endschema %}")[0])
        valeurs = {s["id"]: s.get("default", "") for s in schema.get("settings", []) if "id" in s}
        valeurs.update(sec.get("settings", {}))
        for h in _hn(liquid):
            texte = re.sub(r"\{\{\s*section\.settings\.(\w+)[^}]*\}\}", lambda m: str(valeurs.get(m.group(1), "")), h)
            if "product.title" in texte:
                continue
            texte = re.sub(r"\{[%{].*?[%}]\}|<[^>]+>", " ", texte, flags=re.S).replace("&nbsp;", " ")
            assert re.search(r"tabourets?(?:\s+\S+){0,2}\s+de\s+bar", texte, re.I), (cle, texte)


def test_panier_sans_aucun_hn():
    """Formation SEO + Raji : aucun Hn dans le panier (page /cart et tiroir)."""
    f = tb.construire()
    for nom in ("tb-panier-page", "tb-panier"):
        assert not _hn(f[f"sections/{nom}.liquid"]), nom


def test_layout_tb_retire_les_hn_de_la_banniere_cookies():
    """La bannière cookies de Shopify (privacy-banner.js, hors thème) injecte un H2 « Consentement aux cookies »,
    puis H2/H3 dans ses préférences : un observateur (snippet partagé avec layout/theme.liquid) les remplace par
    des <p>, rendu avant content_for_header."""
    f = tb.construire()
    lay, snip = f["layout/tb.liquid"], f["snippets/tb-sans-hn-cookies.liquid"]
    assert "MutationObserver" in snip and "shopify-pc__" in snip and "createElement('p')" in snip
    assert lay.index("render 'tb-sans-hn-cookies'") < lay.index("{{ content_for_header }}")

def test_pages_legales_sans_hn_meme_rendu():
    """Page dont le titre ne porte pas « de bar » (mentions, CGV, politiques) : titre et intertitres du contenu en
    <p>, remplacés côté serveur ; une page au titre SEO garde son H1. Le CSS garde le rendu d'un h1 / h2."""
    import re
    f = tb.construire()
    s = f["sections/tb-page.liquid"].split("{% schema %}")[0]
    assert "titre_bas contains 'de bar'" in s
    corps = s.split('<section class="tb-page">', 1)[1]
    seo, legal = corps.split("{%- else -%}", 1)
    legal = legal.split("{%- endif -%}", 1)[0]
    assert "<h1>{{ page.title }}</h1>" in seo
    assert not re.search(r"<h[1-6][\s>]", legal), legal
    for n in range(1, 7):
        assert f"replace: '<h{n}'" in legal and f"replace: '</h{n}>', '</p>'" in legal
    css = f["assets/tb-commun.css"]
    assert ".tb .tb-page .tb-page-titre{" in css.replace(".tb .tb-page h1,", "")
    assert ".tb .rte .tb-inter{" in css