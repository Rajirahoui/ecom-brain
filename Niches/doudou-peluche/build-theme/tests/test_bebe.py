"""Fiches bébé, coffret et peluches du 23/10 : moteur, copy, coefficient."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))


def _faux_produit():
    return {"id": "gid://shopify/Product/1", "handle": "x",
            "options": [{"id": "o1", "name": "Color", "optionValues": [{"id": "v1", "name": "White"}]}],
            "media": {"nodes": [{"id": "gid://shopify/MediaImage/9"}]},
            "variants": {"nodes": [{"id": "pv1", "selectedOptions": [{"name": "Color", "value": "White"}]}]}}


def test_poser_fiche_pose_le_statut_et_le_type():
    import fiches_peluches as fp
    appels = []

    def transport(env, q, v):
        appels.append((q, v))
        if "product(id:" in q:
            return {"data": {"product": _faux_produit()}}
        return {"data": {"x": {"userErrors": []}}}

    fiche = {"id": "gid://shopify/Product/1", "titre": "Lange", "handle": "lange", "seo_titre": "t", "seo_desc": "d",
             "tags": [], "accroche": "a", "benefices": ["b"], "pourquoi": {"titre": "p", "cartes": []},
             "histoire": ["h"], "details": ["d"], "dimensions": "80 x 65 cm", "matiere": "Coton",
             "options": {"Color": ("Modèle", {"White": "Blanc"})}, "prix": {"*": "19.90"},
             "photos": [("9", "alt")], "statut": "DRAFT", "type": "Lange", "format": "lange"}
    fp.poser_fiche({}, "l", transport=transport, fiches={"l": fiche})
    maj = next(v["p"] for q, v in appels if "productUpdate" in q)
    assert maj["status"] == "DRAFT" and maj["productType"] == "Lange", maj
    assert {"namespace": "cal", "key": "format", "type": "single_line_text_field", "value": "lange"} in maj["metafields"]



def _fiche_minimale(**extra):
    return {"id": "gid://shopify/Product/1", "titre": "t", "handle": "h", "seo_titre": "t", "seo_desc": "d", "tags": [],
            "accroche": "a", "benefices": [], "pourquoi": {"titre": "p", "cartes": []}, "histoire": [], "details": [],
            "dimensions": "", "matiere": "", "options": {"Color": ("Modèle", {"White": "Blanc"})}, "prix": {"*": "19.90"},
            "photos": [("9", "alt")], **extra}


def _appels_poser(produit, fiche):
    import fiches_peluches as fp
    appels = []
    def transport(env, q, v):
        appels.append(q)
        return {"data": {"product": produit}} if "product(id:" in q else {"data": {"x": {"userErrors": []}}}
    try:
        fp.poser_fiche({}, "l", transport=transport, fiches={"l": fiche})
    except SystemExit as e:
        return appels, str(e)
    return appels, None


def test_poser_fiche_refuse_de_supprimer_un_carrousel():
    """24/10 : relancer fiches_bebe.py aurait supprimé les carrousels maison (médias absents de f["photos"])."""
    p = _faux_produit()
    p["media"]["nodes"].append({"id": "gid://shopify/MediaImage/50",
                                "image": {"url": "https://cdn.shopify.com/s/files/1/0/files/singe-01-couverture.png"}})
    appels, refus = _appels_poser(p, _fiche_minimale())
    assert refus and "carrousel" in refus, refus
    assert not [q for q in appels if "fileDelete" in q or "productUpdate" in q]


def test_poser_fiche_refuse_de_repasser_en_brouillon():
    p = _faux_produit()
    p["status"] = "ACTIVE"
    appels, refus = _appels_poser(p, _fiche_minimale(statut="DRAFT"))
    assert refus and "ACTIVE" in refus, refus
    assert not [q for q in appels if "productUpdate" in q]


def test_poser_fiche_retire_une_option_sans_choix():
    """« Ships From » (une seule valeur, China Mainland) disparaît au lieu d'exiger une traduction."""
    import fiches_peluches as fp
    appels = []
    p = _faux_produit()
    p["options"].append({"id": "o2", "name": "Ships From", "optionValues": [{"id": "v2", "name": "China Mainland"}]})
    p["variants"]["nodes"][0]["selectedOptions"].append({"name": "Ships From", "value": "China Mainland"})

    def transport(env, q, v):
        appels.append((q, v))
        if "product(id:" in q:
            return {"data": {"product": p}}
        return {"data": {"x": {"userErrors": []}}}

    fiche = {"id": "gid://shopify/Product/1", "titre": "t", "handle": "h", "seo_titre": "t", "seo_desc": "d", "tags": [],
             "accroche": "a", "benefices": [], "pourquoi": {"titre": "p", "cartes": []}, "histoire": [], "details": [],
             "dimensions": "", "matiere": "", "options": {"Color": ("Modèle", {"White": "Blanc"})}, "prix": {"*": "19.90"},
             "photos": [("9", "alt")], "options_retirees": ["Ships From"]}
    fp.poser_fiche({}, "l", transport=transport, fiches={"l": fiche})
    suppr = [v for q, v in appels if "productOptionsDelete" in q]
    assert suppr and suppr[0]["ids"] == ["o2"], suppr


def test_metachamps_omet_une_valeur_vide():
    """Dimensions inconnues (oie B3) : métachamp absent, jamais une chaîne vide (refusée par Shopify)."""
    import fiches_peluches as fp
    f = {"accroche": "a", "benefices": [], "pourquoi": {}, "dimensions": "", "matiere": "Gaze"}
    cles = [m["key"] for m in fp.metachamps(f)]
    assert "dimensions" not in cles and "matiere" in cles, cles


def _texte(f):
    return " ".join([f["titre"], f["accroche"], *f["benefices"], f["pourquoi"]["titre"],
                     *[c["titre"] + " " + c["texte"] for c in f["pourquoi"]["cartes"]], *f["histoire"], *f["details"],
                     f["seo_titre"], f["seo_desc"], *[a for _, a in f["photos"]]])


def test_fiches_bebe_copy_conforme():
    import re
    import fiches_bebe as fb
    assert set(fb.FICHES_BEBE) == {"doudou-plat-lapin", "doudou-oie-prenom", "couverture-doudou", "plaid-bebe", "lange-oursons"}
    for cle, f in fb.FICHES_BEBE.items():
        t = _texte(f)
        assert "—" not in t, cle
        assert not re.search(r"certific|EN ?71|norme|dès la naissance|\b\d+\s*(mois|ans)\b|3\+|0-3", t, re.I), cle
        # Pas de promesse de sommeil : rien de mou dans le lit de bébé (recommandation couchage).
        assert not re.search(r"\b(lit|berceau|nuit|dormir|dodo|endormir)\b", t, re.I), cle
        assert len(f["benefices"]) == 3 and len(f["pourquoi"]["cartes"]) == 3, cle
        assert len(f["seo_titre"]) <= 60 and 120 <= len(f["seo_desc"]) <= 160, (cle, len(f["seo_titre"]), len(f["seo_desc"]))
        assert f["statut"] == "DRAFT", cle
        assert len({i for i, _ in f["photos"]}) == len(f["photos"]), cle


def test_fiches_bebe_coefficient():
    """Prix affiché / (coût le plus haut + port) >= 2,5, valeurs du relevé du 23/10."""
    import json
    import fiches_bebe as fb
    rel = json.load(open(Path(__file__).resolve().parents[2] / "_donnees" / "bebe-2026-10-23.json"))
    for cle, f in fb.FICHES_BEBE.items():
        r = rel[f["releve"]]
        for prix in f["prix"].values():
            assert float(prix) / (r["cout_max"] + r["port"]) >= 2.5, (cle, prix)


def test_photos_refusees_jamais_gardees():
    import json
    import fiches_bebe as fb
    rel = json.load(open(Path(__file__).resolve().parents[2] / "_donnees" / "bebe-2026-10-23.json"))
    for cle, f in fb.FICHES_BEBE.items():
        refus = set(rel[f["releve"]].get("photos_refus", {}))
        assert not refus & {i for i, _ in f["photos"]}, cle


BEBE = ("doudou-plat-lapin", "doudou-oie-prenom", "couverture-doudou", "plaid-bebe", "lange-oursons")


def test_carrousels_bebe_sans_scene_de_lit():
    """Aucun produit bébé posé dans un lit, un berceau ou la nuit (recommandation couchage)."""
    import re
    import carrousel_peluches as cp
    for cle in BEBE:
        for s in cp.PRODUITS[cle]["slides"]:
            assert not re.search(r"\b(bed|crib|cot|cradle|sleep\w*|asleep|pillow|night|duvet)\b", s[4], re.I), (cle, s[0], s[4])


def test_consigne_papa_autorise_le_pere_et_le_bebe_seulement():
    import carrousel_peluches as cp
    conf = cp.PRODUITS["doudou-plat-lapin"]
    papa = next(s for s in conf["slides"] if s[2] == cp.PAPA)
    texte = cp.consigne(conf, papa)
    assert "father" in texte and "baby" in texte and "no woman" in texte.lower(), texte
    assert "No people in frame" not in texte
    nu = next(s for s in conf["slides"] if s[2] != cp.PAPA)
    assert "No people in frame" in cp.consigne(conf, nu)


def test_galeries_bebe_alignees_sur_les_slides():
    import re
    import carrousel_peluches as cp
    for cle in BEBE:
        g = cp.GALERIES[cle]
        assert [f for f, _ in g["ordre"]] == [s[1] for s in cp.PRODUITS[cle]["slides"]], cle
        for _, alt in g["ordre"]:
            assert "—" not in alt and not re.search(r"\b\d+\s*(mois|ans)\b|\blit\b", alt), (cle, alt)


def test_scission_bebe_reste_en_brouillon_et_hors_ligne():
    """Couverture : une fiche par animal, en DRAFT, type Couverture, jamais publiée en ligne."""
    import fiches_couleurs as fc
    import fiches_bebe as fb
    import carrousel_peluches as cp
    alts = dict(cp.GALERIES["couverture-doudou"]["ordre"])
    def var(i, animal):
        return {"id": f"pv{i}", "price": "34.90", "sku": f"s{i}", "selectedOptions": [{"name": "Animal", "value": animal}],
                "inventoryItem": {"unitCost": {"amount": "12.84"}}, "media": {"nodes": [{"id": f"m{i}"}]}}
    produit = {"id": fb.FICHES_BEBE["couverture-doudou"]["id"], "handle": "couverture-doudou-lapin-gris",
               "options": [{"name": "Animal"}],
               "media": {"nodes": [{"id": "s1", "alt": alts["01-couverture.png"]}, {"id": "s7", "alt": alts["07-synthese.png"]}]},
               "variants": {"nodes": [var(1, "Lapin gris"), var(2, "Ours bleu")]}}
    appels = []
    def transport(env, q, v):
        appels.append((q, v))
        if "product(id:" in q:
            return {"data": {"product": produit}}
        if "productByIdentifier" in q:
            return {"data": {"productByIdentifier": None}}
        if "productSet" in q:
            return {"data": {"productSet": {"product": {"id": "gid://shopify/Product/2", "handle": v["p"]["handle"]}, "userErrors": []}}}
        if "publications" in q:
            return {"data": {"publications": {"nodes": [{"id": "pub", "name": "Online Store"}]}}}
        return {"data": {"x": {"userErrors": []}}}
    fc.poser_famille({}, "couverture-doudou", transport=transport, familles=fb.FAMILLES_BEBE, valeurs=fb.VALEURS_BEBE)
    cree = next(v["p"] for q, v in appels if "productSet" in q)
    assert cree["status"] == "DRAFT" and cree["productType"] == "Couverture", cree
    assert cree["handle"] == "couverture-doudou-ours-bleu" and cree["title"].startswith("Couverture doudou ours bleu")
    assert {"namespace": "cal", "key": "format", "type": "single_line_text_field", "value": "plat"} in cree["metafields"]
    assert not [q for q, _ in appels if "publishablePublish" in q]


def _famille_couverture():
    """Faux transport sur la famille couverture (deux animaux), partagé par les tests de scission."""
    import fiches_bebe as fb
    import carrousel_peluches as cp
    alts = dict(cp.GALERIES["couverture-doudou"]["ordre"])
    def var(i, animal):
        return {"id": f"pv{i}", "price": "34.90", "sku": f"s{i}", "selectedOptions": [{"name": "Animal", "value": animal}],
                "inventoryItem": {"unitCost": {"amount": "12.84"}}, "media": {"nodes": [{"id": f"m{i}"}]}}
    produit = {"id": fb.FICHES_BEBE["couverture-doudou"]["id"], "handle": "couverture-doudou-lapin-gris",
               "options": [{"name": "Animal"}],
               "media": {"nodes": [{"id": "s1", "alt": alts["01-couverture.png"]}, {"id": "s7", "alt": alts["07-synthese.png"]}]},
               "variants": {"nodes": [var(1, "Lapin gris"), var(2, "Ours bleu")]}}
    appels = []
    def transport(env, q, v):
        appels.append((q, v))
        if "product(id:" in q:
            return {"data": {"product": produit}}
        if "productByIdentifier" in q:
            return {"data": {"productByIdentifier": None}}
        if "productSet" in q:
            return {"data": {"productSet": {"product": {"id": "gid://shopify/Product/2", "handle": v["p"]["handle"]}, "userErrors": []}}}
        if "publications" in q:
            return {"data": {"publications": {"nodes": [{"id": "pub", "name": "Online Store"}]}}}
        return {"data": {"x": {"userErrors": []}}}
    return produit, transport, appels


def test_creer_famille_ne_touche_pas_l_origine():
    """Bascule au moment de la publication du thème (Raji, 23/10) : la création ne modifie rien d'en ligne."""
    import fiches_couleurs as fc
    import fiches_bebe as fb
    produit, transport, appels = _famille_couverture()
    membres = fc.creer_famille({}, "couverture-doudou", transport=transport, familles=fb.FAMILLES_BEBE, valeurs=fb.VALEURS_BEBE)
    assert membres == {"Lapin gris": produit["id"], "Ours bleu": "gid://shopify/Product/2"}
    assert not [q for q, _ in appels if "productUpdate" in q or "productVariantsBulkDelete" in q or "metafieldsSet" in q
                or "publishablePublish" in q]
    assert all(v["p"]["status"] == "DRAFT" for q, v in appels if "productSet" in q)


def test_basculer_famille_pose_fratrie_apres_activation():
    import fiches_couleurs as fc
    import fiches_bebe as fb
    produit, transport, appels = _famille_couverture()
    membres = {"Lapin gris": produit["id"], "Ours bleu": "gid://shopify/Product/2"}
    fc.basculer_famille({}, "couverture-doudou", membres, transport=transport, familles=fb.FAMILLES_BEBE)
    ordre = [q for q, _ in appels]
    i = lambda mot: next(k for k, q in enumerate(ordre) if mot in q)
    # revue finale 23/10 : pages neuves en ligne d'abord, fratrie ensuite, variantes retirées en dernier
    assert i("publishablePublish") < i("metafieldsSet") < i("productVariantsBulkDelete")
    actives = [v["p"] for q, v in appels if "productUpdate" in q and v["p"].get("status") == "ACTIVE"]
    assert [a["id"] for a in actives] == ["gid://shopify/Product/2"]
    supprimees = next(v for q, v in appels if "productVariantsBulkDelete" in q)
    assert supprimees["ids"] == ["pv2"]


def test_familles_doudou_plat_et_oie_conformes():
    import re
    import fiches_couleurs as fc
    import fiches_bebe as fb
    for fam, n, debut in (("doudou-plat-lapin", 11, "Doudou plat lapin"), ("doudou-oie-prenom", 16, "Doudou oie")):
        vals = fb.VALEURS_BEBE[fam]
        assert len(vals) == n, fam
        fiches = [fc.fiche(fam, v, fb.FAMILLES_BEBE) for v in vals]
        assert len({f["handle"] for f in fiches}) == n, fam
        for v, f in zip(vals, fiches):
            t = " ".join([f["titre"], f["accroche"], *f["benefices"], f["pourquoi"]["titre"],
                          *[c["titre"] + " " + c["texte"] for c in f["pourquoi"]["cartes"]], *f["histoire"], *f["details"],
                          f["seo_titre"], f["seo_desc"]])
            assert "—" not in t, v
            assert not re.search(r"certific|EN ?71|norme|dès la naissance|\b\d+\s*(mois|ans)\b|3\+|0-3", t, re.I), v
            assert not re.search(r"\b(lit|berceau|nuit|dormir|dodo|endormir)\b", t, re.I), v
            assert f["titre"].startswith(debut), f["titre"]
            for champ in ("titre", "seo_titre", "accroche"):
                assert v.lower() in f[champ].lower(), (champ, v, f[champ])
            assert len(f["seo_titre"]) <= 60 and 120 <= len(f["seo_desc"]) <= 160, (v, len(f["seo_titre"]), len(f["seo_desc"]))
            assert re.fullmatch(r"[a-z0-9-]+", f["handle"]) and "nuds" not in f["handle"], f["handle"]
            # revue finale 23/10 : « une gaze gris uni », « gaze semé de... » : la gaze est féminine
            assert not re.search(r"\bgaze(?: de coton)? (semé|couvert|imprimé|gris|blanc|kaki uni|rose semé|rose poudré uni|"
                                 r"brique uni|bleu uni|crème uni|moutarde imprimé|vert d'eau semé|vert sapin uni)\b", t), (v, t)
    assert fc.slug("Rose à nœuds") == "rose-a-noeuds"


def test_oie_gabarit_standard():
    """23/10 : le gabarit perso montrait un ours illustré et un autre coloris ; l'oie reste sur la fiche standard,
    qui porte le champ prénom des produits format:perso."""
    import fiches_bebe as fb
    assert "gabarit_theme" not in fb.FAMILLES_BEBE["doudou-oie-prenom"]
    assert fb.FAMILLES_BEBE["doudou-oie-prenom"]["slides"] == []  # toutes les slides montrent le coloris crème


def test_basculer_refuse_une_fratrie_d_un_seul_membre():
    """I2 : après bascule, une relance de --creer rend {vedette: origine} ; basculer ne doit pas vider les pastilles."""
    import fiches_couleurs as fc
    import fiches_bebe as fb
    produit, transport, appels = _famille_couverture()
    try:
        fc.basculer_famille({}, "couverture-doudou", {"Lapin gris": produit["id"]}, transport=transport, familles=fb.FAMILLES_BEBE)
    except SystemExit:
        assert not [q for q, _ in appels if "metafieldsSet" in q or "productVariantsBulkDelete" in q]
        return
    raise AssertionError("une fratrie d'un seul membre doit être refusée")


def test_membres_fusionnes_a_la_relance():
    import pages_variantes as pv
    ancien = {"doudou-plat-lapin": {"A": "1", "B": "2"}, "doudou-oie-prenom": {"C": "3", "D": "4"}}
    assert pv.fusionner(ancien, {"doudou-plat-lapin": {"A": "1"}, "doudou-oie-prenom": {"C": "3"}}) == ancien


def test_actualiser_famille_ne_touche_que_le_texte():
    import fiches_couleurs as fc
    import fiches_bebe as fb
    produit, transport, appels = _famille_couverture()
    fc.actualiser_famille({}, "couverture-doudou", {"Lapin gris": produit["id"], "Ours bleu": "gid://shopify/Product/2"},
                          transport=transport, familles=fb.FAMILLES_BEBE)
    maj = [v["p"] for q, v in appels if "productUpdate" in q]
    assert [m["id"] for m in maj] == [produit["id"], "gid://shopify/Product/2"]
    assert all(set(m) == {"id", "title", "descriptionHtml", "seo", "metafields"} for m in maj), maj


HUMAINES = ("21", "22", "23", "24")  # cadeau, jumeau, papa, nuit (Raji, 24/10)


def _base(p):
    return [s for s in p["slides"] if s[0] not in HUMAINES]


def test_photos_humaines_par_ligne():
    """Cadeau partout ; jumeau si la fiche a la formule 1 + 1 ; papa et nuit sur les peluches seulement (couchage)."""
    import carrousel_peluches as cp
    for k, g in cp.GALERIES.items():
        p = cp.PRODUITS[k]
        fam = cp.famille(k)
        attendu = ["21"] if fam in cp.BEBE_SANS_DOUBLE else ["21", "22"] if fam in cp.LIGNE_BEBE else list(HUMAINES)
        assert sorted(s[0] for s in p["slides"] if s[0] in HUMAINES) == attendu, (k, fam)
        assert p["slides"][2][0] == "21", (k, "le cadeau suit la photo de l'enfant")
        assert all("\n" not in (x[3] or "") + x[4] for x in p["slides"]), (k, "un retour ligne enverrait le prompt")
        assert all((cp.AMBIANCE / x[2]).exists() for x in p["slides"]), k
        assert [f for f, _ in g["ordre"]] == [s[1] for s in p["slides"]], k
        for f, alt in g["ordre"]:
            if f[:2] in HUMAINES:
                assert "{nom}" in alt and "—" not in alt, (k, alt)


def test_consignes_humaines_personnes_autorisees():
    import carrousel_peluches as cp
    conf = cp.PRODUITS["ours-boucle"]
    s = {x[0]: x for x in conf["slides"]}
    papa, nuit = cp.consigne(conf, s["23"]), cp.consigne(conf, s["24"])
    for t in (papa, nuit):
        assert "father" in t and "no woman" in t.lower() and "five years old" in t, t
        assert "One single boy and nobody else" not in t and "baby boy: no woman" not in t, t
    assert "asleep" in nuit
    assert "One single boy and nobody else" in cp.consigne(conf, s["21"])
    jumeau = cp.consigne(conf, s["22"])
    assert "No people in frame" in jumeau and "Exactly two" in jumeau
    bebe = cp.PRODUITS["doudou-plat-lapin"]
    cadeau_bebe = cp.consigne(bebe, next(x for x in bebe["slides"] if x[0] == "21"))
    assert "baby" in cadeau_bebe and "no woman" in cadeau_bebe.lower()


def test_alt_resolu_au_nom_de_la_fiche():
    import carrousel_peluches as cp
    assert (cp.alt_resolu("Un petit garçon découvre {nom} en ouvrant son cadeau", "Peluche ours beige tout bouclé, 29 cm")
            == "Un petit garçon découvre la peluche ours beige tout bouclé en ouvrant son cadeau")
    assert cp.alt_resolu("Avec {nom}", "Lange bébé en mousseline, oursons, 80 x 65 cm") == "Avec le lange bébé en mousseline"
    assert cp.alt_resolu("Avec {nom}", "Grande peluche requin 40 ou 58 cm, toute douce") == "Avec la grande peluche requin 40 ou 58 cm"
    assert cp.alt_resolu("Sans gabarit", "Peluche x") == "Sans gabarit"


def test_carrousels_peluches_23_alignes_et_references_presentes():
    import carrousel_peluches as cp
    for cle in ("girafe", "dino-pastel", "dino-doux", "tortue", "herisson", "oie-50", "ours-boucle", "singe", "avocat", "ours-coeur"):
        g, p = cp.GALERIES[cle], cp.PRODUITS[cle]
        assert [f for f, _ in g["ordre"]] == [s[1] for s in p["slides"]] and len(_base(p)) == 7, cle
        assert all((cp.REFS / l).exists() for l in p["locks"]), cle
        assert all("—" not in a for _, a in g["ordre"]), cle


def test_ligne_de_commande_connait_toutes_les_series():
    """Le 23/10, des séries ajoutées après le bloc __main__ étaient inconnues en ligne de commande."""
    import subprocess
    ici = Path(__file__).resolve().parents[1]
    for cle in ("girafe", "oie-50", "doudou-plat-lapin"):
        r = subprocess.run([sys.executable, str(ici / "carrousel_peluches.py"), "--plan", cle], capture_output=True, text=True)
        assert r.returncode == 0 and "01-couverture.png" in r.stdout, (cle, r.stderr[-300:])


def test_declinaisons_23_une_serie_par_fiche_scindee():
    import re
    import carrousel_peluches as cp
    cles = [k for k in cp.PRODUITS if k.startswith(tuple(f + "-" for f in cp.DECLI_23))]
    assert len(cles) == 25, len(cles)
    for k in cles:
        p, g = cp.PRODUITS[k], cp.GALERIES[k]
        assert [s[0] for s in _base(p)] == ["01", "02", "03", "04", "06"], k
        assert all((cp.REFS / l).exists() for l in p["locks"]), k
        assert g["fiche"] is None and g["handle"] and g["garder"] == "tout", k
        assert [f for f, _ in g["ordre"]] == [s[1] for s in p["slides"]], k
        assert all("\u2014" not in a and not re.search(r"\b\d+\s*(mois|ans)\b", a) for _, a in g["ordre"]), k
    for k in [k for k in cles if k.startswith(("couverture-doudou-", "plaid-bebe-"))]:
        for s in cp.PRODUITS[k]["slides"]:
            assert not re.search(r"\b(bed|crib|cot|sleep\w*|pillow|night|duvet)\b", s[4], re.I), (k, s[0])


def test_doublon_de_slide_detecte():
    """Le 23/10, la slide 03 a été tirée identique octet pour octet à la 02 : on doit le voir."""
    import tempfile
    import carrousel_peluches as cp
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "02-papa.png").write_bytes(b"meme image")
        (d / "03-vie.png").write_bytes(b"meme image")
        (d / "01-couverture.png").write_bytes(b"autre")
        assert cp.doublon(d / "03-vie.png") == "02-papa.png"
        assert cp.doublon(d / "01-couverture.png") is None


def test_fiches_peluches_23_copy_et_coefficient():
    import re
    import fiches_nouvelles as fn
    assert set(fn.FICHES_NOUV) == {"girafe", "dino-pastel", "dino-doux", "tortue", "herisson", "oie-50", "ours-boucle", "singe", "avocat", "ours-coeur"}
    for cle, f in fn.FICHES_NOUV.items():
        t = _texte(f)
        assert f["titre"].startswith("Peluche ") and f["statut"] == "DRAFT", cle
        assert "—" not in t and not re.search(r"certific|EN ?71|norme|dès la naissance|\b\d+\s*(mois|ans)\b|3\+", t, re.I), cle
        assert len(f["benefices"]) == 3 and len(f["pourquoi"]["cartes"]) == 3 and max(map(len, f["benefices"])) <= 38, cle
        assert len(f["seo_titre"]) <= 60 and 120 <= len(f["seo_desc"]) <= 160, (cle, len(f["seo_titre"]), len(f["seo_desc"]))
        for k, prix in f["prix"].items():
            assert float(prix) / (f["couts"][k] + 1.99) >= 2.5 and float(prix) >= 19.90, (cle, k, prix)
    for fam, vals in fn.VALEURS_NOUV.items():
        for v in vals:
            f = fn.fc.fiche(fam, v, fn.FAMILLES_NOUV)
            assert len(f["seo_titre"]) <= 60 and 120 <= len(f["seo_desc"]) <= 160, (fam, v, len(f["seo_desc"]))
        handles = {fn.fc.fiche(fam, v, fn.FAMILLES_NOUV)["handle"] for v in vals}
        assert len(handles) == len(vals), fam


def test_trio_copy_conforme():
    import re
    import trio_naissance as tn
    f = tn.FICHE
    t = _texte(f)
    assert "—" not in t
    assert not re.search(r"certific|EN ?71|norme|dès la naissance|\b\d+\s*(mois|ans)\b|3\+|0-3", t, re.I)
    assert not re.search(r"\b(lit|berceau|nuit|dormir|dodo|endormir|coffret|boîte cadeau incluse)\b", t, re.I)
    # trois fournisseurs : la fiche le dit, pas de boîte promise (Raji, 23/10)
    assert "trois colis" in t and "sans boîte cadeau" in t
    assert len(f["benefices"]) == 3 and len(f["pourquoi"]["cartes"]) == 3
    assert len(f["seo_titre"]) <= 60 and 120 <= len(f["seo_desc"]) <= 160, (len(f["seo_titre"]), len(f["seo_desc"]))


def test_trio_coefficient():
    import json
    import trio_naissance as tn
    rel = json.load(open(Path(__file__).resolve().parents[2] / "_donnees" / "bebe-2026-10-23.json"))
    cout = tn.COUT_KAWAII_MAX + tn.PORT + sum(rel[k]["cout_max"] + rel[k]["port"] for k in ("B1", "B6"))
    assert float(tn.PRIX) / cout >= 2.5, round(float(tn.PRIX) / cout, 2)


def test_trio_entree_productset():
    import trio_naissance as tn
    couts = {a: 5.0 for a in tn.ANIMAUX}
    e = tn.entree(couts, 4.59 + 6.19)
    assert e["status"] == "DRAFT" and e["productType"] == "Coffret" and "id" not in e
    assert [v["name"] for v in e["productOptions"][0]["values"]] == tn.ANIMAUX and len(tn.ANIMAUX) == 14
    assert len(e["variants"]) == 14 and {v["price"] for v in e["variants"]} == {tn.PRIX}
    assert all(v["inventoryItem"]["cost"] == 15.78 for v in e["variants"])
    assert tn.entree(couts, 10.78, "gid://shopify/Product/9")["id"] == "gid://shopify/Product/9"  # productSet sans id = doublon


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
