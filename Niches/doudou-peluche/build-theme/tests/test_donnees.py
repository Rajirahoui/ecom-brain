import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))
import navigation


def _feuilles(liens):
    """Ancres réellement rendues : niveau 1, et tout lien sans enfants (les titres de colonne sont des <p>)."""
    out = []
    for t, u, enfants in liens:
        out.append((t, u))
        for tt, uu, petits in enfants:
            if petits:
                out += [(ttt, uuu) for ttt, uuu, _ in petits]
            else:
                out.append((tt, uu))
    return out


def test_menu_principal_suit_la_carte_seo():
    m = navigation.menus_attendus()["main-menu"]
    assert [t for t, _, _ in m] == ["Doudous", "Peluches", "Doudou personnalisé", "Cadeau de naissance", "Conseils"]
    doudous, peluches = m[0], m[1]
    assert doudous[1] == "/collections/doudou"
    assert [c[0] for c in doudous[2]] == ["Doudous", "Par animal"]
    assert [c[0] for c in peluches[2]] == ["Forêt", "Ferme", "Savane et banquise", "Fantastiques", "Domestiques", "Pour dormir"]
    assert ("Ours en peluche", "/collections/ours-en-peluche") in [(t, u) for t, u, _ in peluches[2][0][2]]


def test_trois_niveaux_au_plus():
    for t, u, enfants in navigation.menus_attendus()["main-menu"]:
        for tt, uu, petits in enfants:
            assert all(not p[2] for p in petits), (t, tt)


def test_une_url_par_ancre():
    vu = {}
    for t, u in _feuilles(navigation.menus_attendus()["main-menu"]):
        vu.setdefault(u, set()).add(t)
    variantes_permises = {"/collections/cadeau-naissance": {"Cadeau de naissance", "Idées de cadeau de naissance"},
                          "/collections/doudou": {"Doudous", "Doudou bébé"}}
    for u, t in vu.items():
        assert len(t) == 1 or t <= variantes_permises.get(u, set()), (u, t)


def test_elagage_a_quatre_produits_actifs():
    arbre = [("Doudous", "/collections/doudou", [
                ("Par animal", "/collections/doudou", [("Doudou lapin", "/collections/doudou-lapin", []),
                                                       ("Doudou ours", "/collections/doudou-ours", [])])]),
             ("Peluches", "/collections/peluche", [
                ("Ferme", "/collections/peluche", [("Peluche cheval", "/collections/peluche-cheval", [])])]),
             ("Conseils", "/blogs/conseils", [("Laver un doudou", "/blogs/conseils/laver-un-doudou", []),
                                              ("Choisir", "/blogs/conseils/choisir-premier-doudou", []),
                                              ("Sécurité", "/pages/securite-doudou", [])])]
    comptes = {"doudou": 6, "doudou-lapin": 4, "doudou-ours": 3, "peluche": 2, "peluche-cheval": 1}
    out = navigation.elaguer(arbre, comptes, articles_publies={"choisir-premier-doudou"})
    assert [t for t, _, _ in out] == ["Doudous", "Conseils"]
    assert [p[0] for p in out[0][2][0][2]] == ["Doudou lapin"]
    assert [c[0] for c in out[1][2]] == ["Choisir", "Sécurité"]


def test_ecriture_refuse_une_autre_boutique():
    from boutique import MauvaiseBoutique
    def faux(env, q, v):
        return {"data": {"shop": {"myshopifyDomain": "vzfbgt-k0.myshopify.com"}}}
    try:
        navigation.poser({"SHOPIFY_SHOP": "x"}, transport=faux)
    except MauvaiseBoutique:
        return
    raise AssertionError("navigation.poser a écrit sans vérifier la boutique")


def test_collections_depuis_cats_seo():
    import catalogue
    c = catalogue.collections_attendues()
    assert set(c) == {"doudou", "doudou-personnalise", "doudou-lapin", "ours-en-peluche",
                      "doudou-plat", "cadeau-naissance", "cadeau-naissance-garcon", "coffret-naissance"}
    assert c["doudou"]["title"] == "Doudou bébé, tous nos doudous"
    assert c["doudou-lapin"]["seo"]["title"].endswith("| Calinuage")
    assert all(len(x["seo"]["description"]) <= 160 for x in c.values())


def test_aucun_crochet_dans_les_textes_publies():
    import catalogue
    for h, x in catalogue.collections_attendues().items():
        for champ in ("title", "intro", "seo_h2"):
            assert "[" not in x.get(champ, ""), (h, champ)
        for q, a in x.get("faq", []):
            assert "[" not in q + a, (h, q)


def test_metachamps_definis():
    import metachamps
    noms = {(d["ownerType"], d["key"]) for d in metachamps.definitions()}
    for k in ("trait", "certificat_reference", "matiere", "dimensions", "entretien", "fabricant",
              "reference_modele", "animal", "format", "tous_ages"):
        assert ("PRODUCT", k) in noms, k
    for k in ("intro", "seo_h2", "seo_texte", "faq"):
        assert ("COLLECTION", k) in noms, k


def test_catalogue_refuse_une_autre_boutique():
    import catalogue
    from boutique import MauvaiseBoutique
    def faux(env, q, v):
        return {"data": {"shop": {"myshopifyDomain": "vzfbgt-k0.myshopify.com"}}}
    try:
        catalogue.poser({"SHOPIFY_SHOP": "x"}, transport=faux)
    except MauvaiseBoutique:
        return
    raise AssertionError("catalogue.poser a écrit sans vérifier la boutique")


def test_namespace_au_moins_trois_caracteres():
    import metachamps, catalogue
    espaces = {d["namespace"] for d in metachamps.definitions()}
    for x in catalogue.collections_attendues().values():
        espaces |= {m["namespace"] for m in catalogue._metachamps(x)}
    assert all(len(e) >= 3 for e in espaces), espaces


def test_elagage_verifie_aussi_l_entree_de_niveau_1():
    arbre = [("Cadeau de naissance", "/collections/cadeau-naissance", [
                ("Conseils", "/blogs/conseils", [("Sécurité", "/pages/securite-doudou", [])])])]
    assert navigation.elaguer(arbre, {"cadeau-naissance": 0}, set()) == []


def test_pages_attendues():
    import pages
    handles = {p["handle"] for p in pages.pages_attendues()}
    assert handles >= {"securite-doudou", "aide"}
    assert "coffret-naissance" not in handles, "le coffret vit sur /collections/coffret-naissance (carte SEO)"
    assert all("\u2014" not in p["body"] and "[" not in p["body"] for p in pages.pages_attendues())

def test_articles_sans_crochet_et_un_seul_publie():
    import pages
    arts = pages.articles_attendus()
    assert [a["handle"] for a in arts if a["publie"]] == ["choisir-premier-doudou"]
    assert all("[" not in a["body"] and "\u2014" not in a["body"] for a in arts)

def test_pages_refuse_une_autre_boutique():
    import pages
    from boutique import MauvaiseBoutique
    def faux(env, q, v):
        return {"data": {"shop": {"myshopifyDomain": "vzfbgt-k0.myshopify.com"}}}
    try:
        pages.poser({"SHOPIFY_SHOP": "x"}, transport=faux)
    except MauvaiseBoutique:
        return
    raise AssertionError("pages.poser a écrit sans vérifier la boutique")


def test_produits_restent_en_brouillon():
    import produits_dev
    assert all(p["status"] == "DRAFT" for p in produits_dev.produits_attendus())

def test_perso_au_bon_gabarit_et_prix():
    import produits_dev
    perso = [p for p in produits_dev.produits_attendus() if "format:perso" in p["tags"]]
    assert len(perso) == 4
    assert all(p["templateSuffix"] == "perso" and p["prix"] == "29.90" for p in perso)

def test_aucune_mention_d_age():
    import produits_dev, re
    for p in produits_dev.produits_attendus():
        assert not re.search(r"\b\d+\s*(mois|ans)\b|\b3\+|0-3", p["descriptionHtml"] + p["title"]), p["title"]

def test_aucune_preuve_inventee():
    """Certificat, fabricant, matière, tous âges : vides tant que le fournisseur ne les a pas transmis."""
    import produits_dev
    for p in produits_dev.produits_attendus():
        cles = {m["key"] for m in p["metafields"]}
        assert not cles & {"certificat_reference", "fabricant", "tous_ages", "dimensions", "entretien", "reference_modele"}, (p["title"], cles)

def test_images_jamais_webp_ni_age_dans_le_nom():
    import images
    for src, nom, alt in images.images_attendues():
        assert not nom.endswith(".webp") and not re.search(r"\d+-\d+|ans|mois", nom), nom
        assert alt and "\u2014" not in alt

def test_produits_refuse_une_autre_boutique():
    import produits_dev
    from boutique import MauvaiseBoutique
    def faux(env, q, v):
        return {"data": {"shop": {"myshopifyDomain": "vzfbgt-k0.myshopify.com"}}}
    try:
        produits_dev.poser({"SHOPIFY_SHOP": "x"}, transport=faux)
    except MauvaiseBoutique:
        return
    raise AssertionError("produits_dev.poser a écrit sans vérifier la boutique")


def test_fermeture_de_fenetre_echoue_bruyamment():
    """I-4 : si le retour en DRAFT échoue, fermer() lève au lieu de laisser un produit actif en silence."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
    import fenetre_test
    def faux(env, q, v):
        if "myshopifyDomain" in q:
            return {"data": {"shop": {"myshopifyDomain": "016bth-kb.myshopify.com"}}}
        if "publications" in q:
            return {"data": {"publications": {"nodes": [{"id": "gid://p/1", "name": "Online Store"}]}}}
        if "products(first: 1" in q:
            return {"data": {"products": {"nodes": [{"id": "gid://P/1", "handle": v["q"].split(":", 1)[1], "status": "ACTIVE"}]}}}
        if "publishableUnpublish" in q:
            return {"data": {"publishableUnpublish": {"userErrors": []}}}
        if "productUpdate" in q:
            return {"data": {"productUpdate": {"product": {"status": "ACTIVE"}, "userErrors": [{"message": "refus"}]}}}
        raise AssertionError("appel inattendu : " + q[:60])
    try:
        fenetre_test.fermer({"SHOPIFY_SHOP": "x"}, transport=faux)
    except RuntimeError:
        return
    raise AssertionError("fermer() a avalé un échec de retour en DRAFT")


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
