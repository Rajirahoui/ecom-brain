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


def test_menu_principal_suit_l_arborescence():
    """Raji, 21/10 : arborescence complète, Peluches en tête, familles en colonnes, une sous-collection par animal."""
    m = navigation.menus_attendus()["main-menu"]
    assert [t for t, _, _ in m] == ["Peluches", "Doudous", "Bébé", "Cadeau de naissance", "Conseils"]  # Bébé : 23/10 soir
    peluches = m[0]
    assert peluches[1] == "/collections/peluche"
    assert [c[0] for c in peluches[2]] == ["Forêt", "Ferme", "Savane et banquise", "Mer et rivière", "Domestiques", "Fantastiques"]
    assert ("Ours en peluche", "/collections/ours-en-peluche") in [(t, u) for t, u, _ in peluches[2][0][2]]
    assert ("Peluche chat", "/collections/peluche-chat") in [(t, u) for c in peluches[2] for t, u, _ in c[2]]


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
    # une entrée dont la page passe le seuil reste, en lien simple, même sans colonne
    out = navigation.elaguer(arbre, dict(comptes, peluche=12), articles_publies=set())
    assert ("Peluches", "/collections/peluche", []) in out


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
    assert set(c) == {"peluche", "doudou", "doudou-personnalise", "doudou-lapin", "ours-en-peluche",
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
    for h, x in catalogue.collections_attendues().items():
        espaces |= {m["namespace"] for m in catalogue._metachamps(x, h)}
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


def test_fiches_peluches_copy_conforme():
    """Zéro tiret cadratin, zéro âge, zéro certificat ; 3 bénéfices, 3 cartes ; SEO dans les longueurs."""
    import fiches_peluches as fp
    for cle, f in fp.FICHES.items():
        texte = " ".join([f["titre"], f["accroche"], *f["benefices"], f["pourquoi"]["titre"],
                          *[c["titre"] + " " + c["texte"] for c in f["pourquoi"]["cartes"]], *f["histoire"], *f["details"],
                          f["seo_titre"], f["seo_desc"], *[a for _, a in f["photos"]]])
        assert "\u2014" not in texte, cle
        assert not re.search(r"certific|EN ?71|norme|dès la naissance|\b\d+\s*(mois|ans)\b|3\+", texte, re.I), cle
        assert len(f["benefices"]) == 3 and len(f["pourquoi"]["cartes"]) == 3, cle
        assert len(f["seo_titre"]) <= 60 and 120 <= len(f["seo_desc"]) <= 160, (cle, len(f["seo_titre"]), len(f["seo_desc"]))
        assert len({i for i, _ in f["photos"]}) == len(f["photos"]), cle

def test_peluches_hors_collections_naissance():
    """Peluches marquées 3 ans et plus : jamais dans « Cadeau de naissance » (règle TAG cadeau)."""
    import fiches_peluches as fp
    assert not [k for k, f in fp.FICHES.items() if {"cadeau", "cadeau-garcon"} & set(f["tags"])]

def test_fiches_peluches_prix_au_dessus_du_plancher():
    import fiches_peluches as fp
    for cle, f in fp.FICHES.items():
        assert all(float(p) >= 19.90 for p in f["prix"].values()), cle


def test_fiches_couleurs_h1_seo_et_copy():
    """Une couleur = une fiche : H1 commence par le mot-clé « Peluche », SEO dans les longueurs, handles uniques."""
    import fiches_couleurs as fc
    vus = set()
    for fam, vals in fc.VALEURS.items():
        assert fc.FAMILLES[fam]["vedette"] in vals, fam
        for v in vals:
            f = fc.fiche(fam, v)
            texte = " ".join([f["titre"], f["accroche"], *f["benefices"], *f["histoire"], *f["details"], f["seo_titre"], f["seo_desc"],
                              f["pourquoi"]["titre"], *[c["titre"] + c["texte"] for c in f["pourquoi"]["cartes"]]])
            assert f["titre"].startswith("Peluche "), (fam, v)
            assert "\u2014" not in texte and not re.search(r"certific|EN ?71|norme|dès la naissance|\b\d+\s*(mois|ans)\b", texte, re.I), (fam, v)
            assert len(f["seo_titre"]) <= 60 and 120 <= len(f["seo_desc"]) <= 160, (fam, v, len(f["seo_titre"]), len(f["seo_desc"]))
            assert f["handle"] not in vus, f["handle"]
            vus.add(f["handle"])
    assert len(vus) == 36


def test_arborescence_h1_seo_et_boucle():
    import arborescence as ar
    noeuds = ar.arbre()
    handles = [n["handle"] for n in noeuds]
    assert len(handles) == len(set(handles))
    for n in noeuds:
        c = n["copy"]
        if c:
            assert c["title"].split(",")[0] == n["menu"], n["handle"]  # H1 = mot-cle du menu
            assert len(c["seo"]["title"]) <= 60 and 110 <= len(c["seo"]["description"]) <= 160, (n["handle"], len(c["seo"]["description"]))
            assert "\u2014" not in " ".join([c["title"], c["intro"], *c["seo_texte"], c["seo"]["description"]])
    assert {n["handle"] for n in noeuds if n["copy"] is None} <= ar.COPY_EXISTANTE | {"peluche", "doudou", "cadeau-naissance"}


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


def test_menu_v2_sans_collection_vide():
    """Raji, 23/10 : les collections vides sortent du menu (remplace le choix du 21/10)."""
    import navigation as nav
    import arborescence as ar
    comptes = {n["handle"]: 2 for n in ar.arbre()}
    comptes.update({"peluche-cheval": 0, "doudou-souris": 0})
    menu = nav.menu_v2(comptes, set())
    urls = [u for _, u, cols in menu for _, uu, liens in cols for _, u2, _ in liens for u in (u2,)]
    assert "/collections/peluche-cheval" not in urls and "/collections/doudou-souris" not in urls
    assert "/collections/peluche-lion" in urls


def test_menu_v2_colonne_bebe():
    """Raji, 23/10 soir : 80 % du trafic sur téléphone, Bébé en entrée de premier niveau (un seul geste)."""
    import navigation as nav
    import arborescence as ar
    menu = nav.menu_v2({n["handle"]: 3 for n in ar.arbre()}, set())
    assert [t for t, _, _ in menu][:4] == ["Peluches", "Doudous", "Bébé", "Cadeau de naissance"]
    bebe = next(cols for t, _, cols in menu if t == "Bébé")
    assert [u for _, _, liens in bebe for _, u, _ in liens] == [
        "/collections/plaid-bebe", "/collections/lange-bebe", "/collections/couverture-doudou", "/collections/coffret-naissance"]
    doudous = dict((t, liens) for t, _, cols in menu if t == "Doudous" for t, _, liens in cols)
    assert "Bébé" not in doudous and "/collections/doudou-plat" in {u for _, u, _ in doudous["Doudous"]}
    racine = next(n for n in ar.arbre() if n["handle"] == "bebe")
    assert racine["copy"]["title"].split(",")[0] == "Bébé" and racine["disjonctif"]
    assert {r[2] for r in racine["regle"]} == {"Plaid", "Lange", "Couverture"}

def test_collections_bebe_et_coffret_disent_vrai():
    import re
    import arborescence as ar
    import catalogue
    bebe = {n["handle"]: n for n in ar.arbre() if n["handle"] in ("couverture-doudou", "plaid-bebe", "lange-bebe")}
    assert len(bebe) == 3
    assert {h: n["regle"] for h, n in bebe.items()} == {
        "couverture-doudou": [("TYPE", "EQUALS", "Couverture")], "plaid-bebe": [("TYPE", "EQUALS", "Plaid")],
        "lange-bebe": [("TYPE", "EQUALS", "Lange")]}
    for h, n in bebe.items():
        c = n["copy"]
        assert len(c["seo"]["title"]) <= 60 and 120 <= len(c["seo"]["description"]) <= 160, h
        t = " ".join([c["title"], c["intro"], c["seo"]["title"], c["seo"]["description"], *c["seo_texte"]])
        assert "—" not in t and not re.search(r"\b(lit|berceau|nuit|dormir|dodo|endormir)\b|dès la naissance", t, re.I), h
    co = catalogue.COFFRET
    t = " ".join([co["title"], co["intro"], co["seo"]["title"], co["seo"]["description"]])
    assert not re.search(r"plaid|carte|boîte qui|dès la naissance|testé", t, re.I), t
    assert "trois colis" in t and len(co["seo"]["title"]) <= 60 and 120 <= len(co["seo"]["description"]) <= 160


def test_cadeau_et_bebe_se_proposent_dans_a_decouvrir_aussi():
    """Raji, 23/10 soir : sur les pages Cadeau de naissance, proposer aussi plaids, langes et couvertures (et l'inverse)."""
    import arborescence as ar
    noeuds = ar.arbre()
    coffret = next(n for n in noeuds if n["handle"] == "coffret-naissance")
    assert {"plaid-bebe", "lange-bebe", "couverture-doudou", "cadeau-naissance-garcon"} <= set(ar.soeurs(noeuds, coffret))
    plaid = next(n for n in noeuds if n["handle"] == "plaid-bebe")
    assert "coffret-naissance" in ar.soeurs(noeuds, plaid)
    chat = next(n for n in noeuds if n["handle"] == "peluche-chat")
    assert all(h.startswith("peluche-") for h in ar.soeurs(noeuds, chat))


def test_univers_lus_dans_menu_v2():
    theme = Path(__file__).resolve().parents[1] / "theme"
    col = (theme / "sections/cl-collection.liquid").read_text()
    assert "linklists['menu-v2']" in col



BEBE = {"couverture-doudou", "plaid-bebe", "doudou-plat-lapin", "doudou-oie-prenom", "lange-oursons"}
SANS_DOUBLE = {"couverture-doudou", "plaid-bebe", "lange-oursons", "doudou-oie-prenom"}  # hors remise 1 + 1 (brodé : le 2e partirait sans prénom)


def test_copy_emotionnelle_toutes_pages():
    """Raji, 24/10 : puces et cartes « Pourquoi » émotionnelles (trois pourquoi), jamais une spec, une ligne mobile."""
    import fiches_couleurs as fc
    pages = fc.pages_publiees()
    assert len(pages) == 105 and len({h for h, _, _ in pages}) == 105, len(pages)
    spec = re.compile(r"^\d|\d\s*cm|%|coloris|imprimés|au choix", re.I)
    compte = re.compile(r"\b(quatre|cinq|sept|onze|seize|\d+)\s+(coloris|couleurs|animaux|imprimés|dinosaures)\b", re.I)
    for h, cle, f in pages:
        puces, cartes = f["benefices"], f["pourquoi"]["cartes"]
        assert len(puces) == 3 and len(cartes) == 3, h
        assert max(map(len, puces)) <= 38, (h, [p for p in puces if len(p) > 38])
        titres = [*puces, f["pourquoi"]["titre"], *[c["titre"] for c in cartes]]
        assert not [x for x in titres if spec.search(x) or compte.search(x)], (h, [x for x in titres if spec.search(x) or compte.search(x)])
        texte = " ".join([*puces, f["pourquoi"]["titre"], *[c["titre"] + " " + c["texte"] for c in cartes]])
        assert "\u2014" not in texte, h
        assert not re.search(r"certific|EN ?71|norme|dès la naissance|sécurit|\b\d+\s*(mois|ans)\b|3\+", texte, re.I), h
        if cle in BEBE:
            assert not re.search(r"\b(lit|berceau|nuit|dormir|dodo|endormir|soir)\b", texte, re.I), h
        if cle in SANS_DOUBLE:
            assert not re.search(r"double|jumeau|jumelle|5 €|1 \+ 1", texte, re.I), h
        if cle in BEBE:  # revue du 24/10 : un tissu sur la nacelle fait monter la chaleur
            assert not re.search(r"sur la poussette|contre le soleil", texte, re.I), h
        else:  # peluches marquées 3 ans et plus
            assert not re.search(r"naissance", texte, re.I), h
        assert not re.search(r"cou[^.]*scratch|scratch[^.]*cou", texte, re.I), h  # rien de fermé autour du cou


def _pages_factices():
    f = {"benefices": ["Un", "Deux", "Trois"], "pourquoi": {"titre": "T", "cartes": [{"titre": "a", "texte": "b"}] * 3}}
    return [("page-une", "kawaii-16", f), ("page-deux", "lange-oursons", f)]


def _faux_magasin(connus):
    """Transport factice : produits par handle, métachamps écrits gardés pour la relecture."""
    import json
    appels, ecrits = [], {}
    def faux(env, q, v):
        appels.append((q, v))
        if "shop {" in q:
            return {"data": {"shop": {"name": "x", "myshopifyDomain": "016bth-kb.myshopify.com"}}}
        if "metafieldsSet" in q:
            for m in v["m"]:
                ecrits[(m["ownerId"], m["key"])] = m["value"]
            return {"data": {"metafieldsSet": {"userErrors": []}}}
        h = v["h"]
        if h not in connus:
            return {"data": {"productByIdentifier": None}}
        pid = "gid://shopify/Product/" + str(connus.index(h))
        return {"data": {"productByIdentifier": {"id": pid, "status": "ACTIVE", "mediaCount": {"count": 5},
                                                 "benefices": {"value": ecrits.get((pid, "benefices"), "[]")},
                                                 "pourquoi": {"value": ecrits.get((pid, "pourquoi"), "{}")}}}}
    return faux, appels, ecrits


def test_poser_copy_ne_touche_que_deux_metachamps():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
    import poser_copy
    faux, appels, ecrits = _faux_magasin(["page-une", "page-deux"])
    poser_copy.poser_copy({"SHOPIFY_SHOP": "x"}, pages=_pages_factices(), transport=faux, ecrire=True)
    mutations = [q for q, _ in appels if q.lstrip().startswith("mutation")]
    assert mutations and all("metafieldsSet" in q for q in mutations), mutations
    assert not [q for q, _ in appels if re.search(r"productUpdate|productSet|fileDelete|fileUpdate", q)]
    assert {k for _, k in ecrits} == {"benefices", "pourquoi"} and len(ecrits) == 4, ecrits


def test_poser_copy_handle_introuvable_n_ecrit_rien():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
    import poser_copy
    faux, appels, ecrits = _faux_magasin(["page-une"])
    try:
        poser_copy.poser_copy({"SHOPIFY_SHOP": "x"}, pages=_pages_factices(), transport=faux, ecrire=True)
    except SystemExit as e:
        assert "page-deux" in str(e)
    else:
        raise AssertionError("handle introuvable accepte")
    assert not ecrits and not [q for q, _ in appels if "metafieldsSet" in q]


def test_poser_copy_erreur_graphql_signale_le_lot():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
    import poser_copy
    faux, appels, ecrits = _faux_magasin(["page-une", "page-deux"])
    def bride(env, q, v):
        return {"errors": [{"message": "Throttled"}]} if "metafieldsSet" in q else faux(env, q, v)
    try:
        poser_copy.poser_copy({"SHOPIFY_SHOP": "x"}, pages=_pages_factices(), transport=bride, ecrire=True)
    except SystemExit as e:
        assert "lot 1" in str(e) and "Throttled" in str(e), e
    else:
        raise AssertionError("erreur GraphQL avalée")

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)

