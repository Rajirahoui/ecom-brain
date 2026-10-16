import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))
import navigation


def test_menu_principal_suit_la_carte_seo():
    titres = [t for t, _, _ in navigation.menus_attendus()["main-menu"]]
    assert titres == ["Doudous", "Doudou lapin", "Ours en peluche", "Cadeau de naissance",
                      "Doudou personnalisé", "Conseils"]
    doudous = navigation.menus_attendus()["main-menu"][0]
    assert doudous[1] == "/collections/doudou"
    assert [e[0] for e in doudous[2]] == ["Doudou bébé", "Doudou personnalisé", "Doudou lapin",
                                          "Ours en peluche", "Doudou plat"]


def test_une_url_par_ancre():
    vu = {}
    for t, u, enfants in navigation.menus_attendus()["main-menu"]:
        for tt, uu, _ in [(t, u, None)] + list(enfants):
            vu.setdefault(uu, set()).add(tt)
    variantes_permises = {"/collections/cadeau-naissance": {"Cadeau de naissance", "Idées de cadeau de naissance"},
                          "/collections/doudou": {"Doudous", "Doudou bébé"}}
    for u, t in vu.items():
        assert len(t) == 1 or t <= variantes_permises.get(u, set()), (u, t)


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


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
