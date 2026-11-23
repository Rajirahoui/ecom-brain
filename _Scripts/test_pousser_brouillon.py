#!/usr/bin/env python3
"""Tests de _Scripts/pousser_brouillon.py (transport factice, aucune requete reelle).
Lancer : python3 _Scripts/test_pousser_brouillon.py"""

import hashlib
import json
import re
import sys
import tempfile
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pousser_brouillon as p  # noqa: E402
import verifier_metier as vm  # noqa: E402

BOUTIQUE = "test-1.myshopify.com"
ENV = {"SHOPIFY_SHOP": BOUTIQUE, "SHOPIFY_ACCESS_TOKEN": "t", "SHOPIFY_API_VERSION": "2026-10"}
OFFRE = {"produits": [{"handle": "plaid-x", "titre_provisoire": "Plaid X", "prix_ttc": 39.9,
                       "variantes": [{"titre": "Gris", "prix_ttc": 39.9, "sku": "PX-G"}, {"titre": "Beige", "prix_ttc": 39.9}]}]}
COPY = {"produits": [{"handle": "plaid-x", "titre": "Plaid X chaud", "h1": "Plaid X", "accroche": "a",
                      "benefices": ["Doux", "Lourd"], "recevez": ["Un plaid"], "description_html": "<p>Doux</p>",
                      "faq": [{"q": "Q ?", "r": "R."}], "specs": [{"cle": "Matiere", "valeur": "Laine", "source": "fournisseur"}],
                      "seo": {"title": "Plaid X", "description": "Un plaid doux."}, "alt": ["vue 1", "vue 2"]}],
        "pages": {"livraison": "<p>Livraison</p>", "retours": "<p>Retours sous 14 j</p>", "a_propos": "<p>Qui nous sommes</p>"}}


def md5(b):
    return hashlib.md5(b).hexdigest()


class Faux:
    """Transport factice : enregistre tout, repond selon l'etat."""
    def __init__(self, produits=None, actifs=0, themes=None, domaine=BOUTIQUE, pages=None, echec_sur=None, derive=False):
        self.produits = json.loads(json.dumps(produits or {}))  # handle -> {id,status}
        self.actifs = actifs
        self.themes = themes if themes is not None else [{"id": "gid://shopify/OnlineStoreTheme/2", "role": "UNPUBLISHED"},
                                                         {"id": "gid://shopify/OnlineStoreTheme/1", "role": "MAIN"}]
        self.domaine = domaine
        self.pages = dict(pages or {})
        self.echec_sur = echec_sur
        self.derive = derive
        self.calls = []

    def mutations(self):
        return [c for c in self.calls if c[0].lstrip().startswith("mutation")]

    def __call__(self, env, q, v):
        self.calls.append((q, v))
        d = {}
        if "myshopifyDomain" in q:
            d = {"shop": {"name": "T", "myshopifyDomain": self.domaine}}
        elif "status:active" in q:
            d = {"products": {"edges": [{"node": {"id": "x"}}] * self.actifs}}
        elif "themes(" in q:
            d = {"themes": {"nodes": self.themes}}
        elif "productByIdentifier" in q:
            h = v["h"]
            pr = self.produits.get(h)
            d = {"productByIdentifier": dict(pr, handle=h) if pr else None}
        elif "productSet(" in q:
            i = v["input"]
            if i["handle"] == self.echec_sur:
                raise urllib.error.URLError("reseau coupe")
            self.produits[i["handle"]] = {"id": i.get("id") or f"gid://shopify/Product/{len(self.produits) + 9}",
                                          "status": i["status"], "title": i["title"] + ("!" if self.derive else ""),
                                          "descriptionHtml": i["descriptionHtml"], "seo": i["seo"]}
            d = {"productSet": {"product": dict(self.produits[i["handle"]], handle=i["handle"]), "userErrors": []}}
        elif "metafieldsSet" in q:
            d = {"metafieldsSet": {"userErrors": []}}
        elif "stagedUploadsCreate" in q:
            d = {"stagedUploadsCreate": {"stagedTargets": [{"url": "https://up/x", "resourceUrl": f"https://r/{k}", "parameters": []}
                                                           for k, _ in enumerate(v["input"])], "userErrors": []}}
        elif "productCreateMedia" in q:
            pr = next(x for x in self.produits.values() if x["id"] == v["id"])
            nodes = pr.setdefault("media", {"nodes": []})["nodes"]
            nouveaux = [{"id": f"m{len(nodes) + k}", "alt": m["alt"]} for k, m in enumerate(v["media"])]
            nodes.extend(nouveaux[::-1] if self.derive else nouveaux)
            d = {"productCreateMedia": {"media": nouveaux, "mediaUserErrors": []}}
        elif "productReorderMedia" in q:
            d = {"productReorderMedia": {"userErrors": []}}
        elif "pageCreate" in q:
            p = dict(v["page"], id="gid://shopify/Page/" + v["page"]["handle"])
            self.pages[p["handle"]] = p
            d = {"pageCreate": {"page": {"id": p["id"]}, "userErrors": []}}
        elif "pageUpdate" in q:
            h = next(k for k, x in self.pages.items() if x["id"] == v["id"])
            self.pages[h] = dict(self.pages[h], **dict(v["page"], body=v["page"]["body"] + ("!" if self.derive else "")))
            d = {"pageUpdate": {"page": {"id": v["id"]}, "userErrors": []}}
        elif "pages(" in q:
            d = {"pages": {"nodes": [dict(x, handle=h) for h, x in self.pages.items()]}}
        return {"data": d}


def mondial(tmp, store=BOUTIQUE, offre=OFFRE, copy=COPY):
    """Cree Niches/n/ dans un vault temporaire et pointe le module dessus."""
    n = Path(tmp) / "Niches" / "n"
    n.mkdir(parents=True)
    (n / "_index.md").write_text(f'---\nstore_url: "{store}"\n---\n', encoding="utf-8")
    (n / "offre.json").write_text(json.dumps(offre), encoding="utf-8")
    (n / "copy.json").write_text(json.dumps(copy), encoding="utf-8")
    p.RACINE = Path(tmp)
    return n


SANS_FAUTE = lambda niche, metier, handle=None: ([], [])  # les fixtures minimales ne sont pas des livrables complets


def lancer(quoi, faux, ecrire=False, sonde=lambda e: True, tmp=None, **kw):
    kw.setdefault("verifier", SANS_FAUTE)
    return p.executer("n", quoi, ecrire, transport=faux, sonde=sonde, env=dict(ENV, **kw.pop("env", {})), **kw)


def refus(fn):
    try:
        fn()
    except SystemExit as e:
        assert e.code == 1, e.code
        return
    raise AssertionError("pas de refus")


def test_refuse_store_public_actifs():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        f = Faux(actifs=1)
        refus(lambda: lancer("fiches", f, True))
        assert f.mutations() == []
        assert "actif" in json.loads((n / "brouillon.json").read_text())["refus"][0]


def test_refuse_mot_de_passe_absent():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        refus(lambda: lancer("fiches", f, True, sonde=lambda e: False))
        assert f.mutations() == []


def test_refuse_mot_de_passe_inconnu():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        refus(lambda: lancer("fiches", f, True, sonde=lambda e: None))
        assert f.mutations() == []


def test_refuse_theme_main():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        refus(lambda: lancer("fiches", f, True, theme="gid://shopify/OnlineStoreTheme/1"))
        assert f.mutations() == []
        f2 = Faux(themes=[{"id": "gid://shopify/OnlineStoreTheme/1", "role": "MAIN"}])
        refus(lambda: lancer("fiches", f2, True))  # aucun theme non public : refus


def test_refuse_autre_boutique():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        refus(lambda: lancer("fiches", f, True, env={"SHOPIFY_SHOP": "autre.myshopify.com"}))
        assert f.calls == []
        f2 = Faux(domaine="autre.myshopify.com")  # le jeton repond pour une autre boutique
        refus(lambda: lancer("fiches", f2, True))
        assert f2.mutations() == []


def test_a_blanc_n_ecrit_rien():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        f = Faux()
        lancer("fiches", f, False)
        assert f.mutations() == []
        b = json.loads((n / "brouillon.json").read_text())
        assert b["ecritures"] and all(e["resultat"] == "à blanc" for e in b["ecritures"])


def test_fiches_cree_puis_remplit():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("fiches", f, True)
        sets = [v["input"] for q, v in f.calls if "productSet(" in q]
        assert len(sets) == 1 and "id" not in sets[0] and sets[0]["status"] == "DRAFT"
        lancer("fiches", f, True)
        sets = [v["input"] for q, v in f.calls if "productSet(" in q]
        assert sets[1]["id"] == "gid://shopify/Product/9"
        assert len(f.produits) == 1


def test_fiche_active_jamais_reecrite():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux(produits={"plaid-x": {"id": "gid://shopify/Product/5", "status": "ACTIVE"}})
        refus(lambda: lancer("fiches", f, True))
        assert f.mutations() == []


def test_seo_toujours_les_deux():
    with tempfile.TemporaryDirectory() as t:
        c = json.loads(json.dumps(COPY))
        c["produits"][0]["seo"] = {"title": "Seul"}
        mondial(t, copy=c)
        f = Faux()
        refus(lambda: lancer("fiches", f, True))
        assert f.mutations() == []
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("fiches", f, True)
        s = [v["input"] for q, v in f.calls if "productSet(" in q][0]["seo"]
        assert s == {"title": "Plaid X", "description": "Un plaid doux."}


def test_metachamp_vide_omis():
    with tempfile.TemporaryDirectory() as t:
        c = json.loads(json.dumps(COPY))
        c["produits"][0].update({"benefices": [], "recevez": [" "], "faq": []})
        mondial(t, copy=c)
        f = Faux()
        lancer("fiches", f, True)
        lots = [v["m"] for q, v in f.calls if "metafieldsSet" in q]
        cles = {m["key"] for lot in lots for m in lot}
        assert cles == {"specs"}, cles
        assert all(str(m["value"]).strip() for lot in lots for m in lot)


def test_metachamps_types():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("fiches", f, True)
        m = {x["key"]: x for q, v in f.calls if "metafieldsSet" in q for x in v["m"]}
        assert set(m) == {"benefices", "recevez", "faq", "specs"}
        assert m["benefices"]["type"] == "list.single_line_text_field" and m["faq"]["type"] == "json"
        assert all(x["namespace"] == "cx" for x in m.values())


def test_aucune_mutation_interdite():
    interdit = re.compile(r'publishable|themePublish|[Dd]iscount|compareAtPrice|articleCreate|status:\s*"?ACTIVE|productPublish|productDelete')
    docs = [v for k, v in vars(p).items() if isinstance(v, str) and ("mutation" in v or "query" in v)]
    assert docs
    for d in docs:
        assert not interdit.search(d), d
    assert all(d.lstrip().startswith("mutation") for d in p.MUTATIONS.values())
    src = Path(p.__file__).read_text(encoding="utf-8")
    # le seul "ACTIVE" admis dans le source : la requete de lecture et la liste de refus
    for ligne in src.splitlines():
        if re.search(r'"ACTIVE"|compareAtPrice', ligne):
            assert "REFUS" in ligne or "interdit" in ligne.lower() or ligne.lstrip().startswith("#"), ligne


def test_mutation_hors_catalogue_refusee():
    f = Faux()
    try:
        p.muter(ENV, "mutation { themePublish(id:\"x\"){ theme{id} } }", {}, f, True)
    except (KeyError, ValueError, SystemExit):
        pass
    else:
        raise AssertionError("document libre accepte")
    assert f.calls == []


def test_status_toujours_draft():
    with tempfile.TemporaryDirectory() as t:
        c = json.loads(json.dumps(OFFRE))
        c["produits"][0]["status"] = "ACTIVE"
        c["produits"][0]["compare_at_price"] = 99
        c["produits"][0]["variantes"][0]["compareAtPrice"] = 99
        mondial(t, offre=c)
        f = Faux()
        lancer("fiches", f, True)
        txt = json.dumps([v for q, v in f.calls])
        assert "ACTIVE" not in txt and "compareAtPrice" not in txt and "compare_at" not in txt


def _images(n, cases, offre_h="plaid-x", **ov):
    """cases : liste de (n, nom, octets, etat, halal)."""
    imgs = []
    for k, nom, o, etat, halal in cases:
        (n / nom).parent.mkdir(parents=True, exist_ok=True)
        (n / nom).write_bytes(o)
        imgs.append({"n": k, "fichier": nom, "role": "cover", "md5": md5(o), "etat": etat, "halal": halal})
    (n / f"images-{offre_h}.json").write_text(json.dumps({"images": imgs}), encoding="utf-8")


PROPRE = {"femme": False, "logo_concurrent": False, "texte": False}
DRAFT9 = {"plaid-x": {"id": "gid://shopify/Product/9", "status": "DRAFT"}}


def test_images_ordre_et_alt_par_n():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        _images(n, [(2, "b.webp", b"2", "ok", PROPRE), (1, "a.webp", b"1", "ok", PROPRE)])
        f = Faux(produits=DRAFT9)
        envoyes = []
        lancer("images", f, True, televerser=lambda url, params, data: envoyes.append(data))
        assert envoyes == [b"1", b"2"]
        med = [v["media"] for q, v in f.calls if "productCreateMedia" in q][0]
        assert [m["alt"] for m in med] == ["vue 1", "vue 2"]
        assert any("productReorderMedia" in q for q, v in f.calls)


def test_alt_suit_n_pas_la_position():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        _images(n, [(2, "b.webp", b"2", "ok", PROPRE)])  # seule l'image 2 : alt[1]
        f = Faux(produits=DRAFT9)
        lancer("images", f, True, televerser=lambda *a: None)
        assert [m["alt"] for q, v in f.calls if "productCreateMedia" in q for m in v["media"]] == ["vue 2"]


def test_images_halal_et_etat_refuses():
    for halal, etat in (({"femme": True, "logo_concurrent": False, "texte": False}, "ok"),
                        ({"femme": False, "logo_concurrent": True, "texte": False}, "ok"),
                        ({"femme": False, "logo_concurrent": False, "texte": True}, "ok"),
                        ({"femme": False, "logo_concurrent": False}, "ok"),
                        (PROPRE, "valide"), (PROPRE, "a_refaire")):
        with tempfile.TemporaryDirectory() as t:
            n = mondial(t)
            _images(n, [(1, "a.webp", b"1", etat, halal)])
            f = Faux(produits=DRAFT9)
            refus(lambda: lancer("images", f, True, televerser=lambda *a: None))
            assert f.mutations() == [], (halal, etat)


def test_images_chemin_hors_niche():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        (Path(t) / "secret.webp").write_bytes(b"s")
        _images(n, [(1, "a.webp", b"1", "ok", PROPRE)])
        j = json.loads((n / "images-plaid-x.json").read_text())
        j["images"][0]["fichier"] = "../../secret.webp"
        j["images"][0]["md5"] = md5(b"s")
        (n / "images-plaid-x.json").write_text(json.dumps(j))
        f = Faux(produits=DRAFT9)
        refus(lambda: lancer("images", f, True, televerser=lambda *a: None))
        assert f.mutations() == []


def test_images_relecture_ordre_faux():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        _images(n, [(1, "a.webp", b"1", "ok", PROPRE), (2, "b.webp", b"2", "ok", PROPRE)])
        f = Faux(produits=DRAFT9, derive=True)
        refus(lambda: lancer("images", f, True, televerser=lambda *a: None))
        assert "relecture" in json.loads((n / "brouillon.json").read_text())["refus"][0]


def test_sauvegarde_relecture_et_contrat():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        f = Faux(produits={"plaid-x": {"id": "gid://shopify/Product/9", "status": "DRAFT", "title": "Ancien"}})
        lancer("fiches", f, True)
        sauv = list((n / "brouillon").glob("backup-*.json"))
        assert len(sauv) == 1 and json.loads(sauv[0].read_text())["produits"]["plaid-x"]["title"] == "Ancien"
        b = json.loads((n / "brouillon.json").read_text())
        assert b["store"] == BOUTIQUE and b["sauvegarde"] and b["lecture"]["actifs"] == 0
        assert b["etat_lu"] == {"mot_de_passe": True, "theme_role": True, "actifs": True}
        assert [e["quoi"] for e in b["ecritures"]] == ["productSet", "metafieldsSet"]
        fautes, avert = vm.verifier_donnees("brouillon", b)
        assert fautes == [] and avert == [], (fautes, avert)
        i_mut = next(i for i, (q, v) in enumerate(f.calls) if q.lstrip().startswith("mutation"))
        assert i_mut > 0


def test_sauvegarde_jamais_ecrasee():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        f = Faux()
        for _ in range(3):
            lancer("fiches", f, False)
        assert len(list((n / "brouillon").glob("backup-*.json"))) == 3


def test_trace_a_blanc_et_refus_valides():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        lancer("fiches", Faux(), False)
        b = json.loads((n / "brouillon.json").read_text())
        assert vm.verifier_donnees("brouillon", b) == ([], [])
        assert all(e["resultat"] == "à blanc" for e in b["ecritures"])
        refus(lambda: lancer("fiches", Faux(actifs=2), True))
        b = json.loads((n / "brouillon.json").read_text())
        assert b["etat_lu"]["actifs"] is False and b["refus"]
        fautes, avert = vm.verifier_donnees("brouillon", b)
        assert fautes and avert  # l'etat faux est une faute, le refus un avertissement


FIX = Path(__file__).resolve().parent / "fixtures" / "metiers"


def _niche_reelle(tmp, copy="copy-ok.json"):
    """Vrais livrables des fixtures du verificateur, sans stub : le pousseur relance verifier_metier."""
    n = mondial(tmp)
    shutil_copy = __import__("shutil").copy
    for m, src in (("offre", "offre-ok.json"), ("copy", copy)):
        shutil_copy(FIX / src, n / f"{m}.json")
    shutil_copy(FIX / "fournisseur-plaid-laine.md", n / "fournisseur-plaid-laine.md")
    return n


def test_faute_du_verificateur_refuse_avant_toute_mutation():
    with tempfile.TemporaryDirectory() as t:
        n = _niche_reelle(t, "copy-piege.json")
        f = Faux()
        refus(lambda: lancer("fiches", f, True, verifier=None))
        assert f.mutations() == []
        assert json.loads((n / "brouillon.json").read_text())["refus"][0].startswith("verificateur :")


def test_verificateur_vert_laisse_passer():
    with tempfile.TemporaryDirectory() as t:
        n = _niche_reelle(t)
        lancer("fiches", Faux(), False, verifier=None)
        assert json.loads((n / "brouillon.json").read_text())["refus"] == []


def test_trace_par_passe_et_agregat():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        lancer("fiches", Faux(), False)
        refus(lambda: lancer("pages", Faux(actifs=1), False))
        b = json.loads((n / "brouillon.json").read_text())
        assert set(b["passes"]) == {"fiches", "pages"} and (n / "brouillon-fiches.json").is_file()
        assert b["passes"]["fiches"]["refus"] == [] and b["refus"] and "actifs" in b["refus"][0]
        assert b["ecritures"] and all(e["resultat"] == "à blanc" for e in b["ecritures"])  # ceux de fiches, pas ecrases
        assert b["lecture"]["mot_de_passe"] is True and b["lecture"]["theme_id"] == "gid://shopify/OnlineStoreTheme/2"
        assert b["lecture"]["lu_le"]


def test_plantage_laisse_une_trace_d_un_mot():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        lancer("fiches", Faux(), False)  # succes precedent
        boom = lambda *a, **k: (_ for _ in ()).throw(TimeoutError("lent"))
        refus(lambda: lancer("fiches", Faux(), False, sonde=boom))
        b = json.loads((n / "brouillon-fiches.json").read_text())
        assert b["refus"] == ["TimeoutError"]
        refus(lambda: lancer("fiches", Faux(), False, sonde=lambda e: (_ for _ in ()).throw(KeyboardInterrupt())))
        assert json.loads((n / "brouillon.json").read_text())["refus"] == ["interrompu"]


def test_ecriture_partielle_tracee():
    with tempfile.TemporaryDirectory() as t:
        o = json.loads(json.dumps(OFFRE))
        o["produits"].append(dict(o["produits"][0], handle="plaid-y"))
        c = json.loads(json.dumps(COPY))
        c["produits"].append(dict(c["produits"][0], handle="plaid-y"))
        n = mondial(t, offre=o, copy=c)
        f = Faux(echec_sur="plaid-y")
        refus(lambda: lancer("fiches", f, True))
        b = json.loads((n / "brouillon.json").read_text())
        assert [(e["quoi"], e["handle"]) for e in b["ecritures"]] == [("productSet", "plaid-x"), ("metafieldsSet", "plaid-x")]
        assert b["refus"][0].startswith("fiche plaid-y :") and "reseau coupe" in b["refus"][0]


def test_preflight_zero_mutation():
    with tempfile.TemporaryDirectory() as t:
        o = json.loads(json.dumps(OFFRE))
        o["produits"].append(dict(o["produits"][0], handle="plaid-y"))  # pas de copy pour plaid-y
        mondial(t, offre=o)
        f = Faux()
        refus(lambda: lancer("fiches", f, True))
        assert f.mutations() == []
    with tempfile.TemporaryDirectory() as t:
        o = json.loads(json.dumps(OFFRE))
        o["produits"].append(dict(o["produits"][0], handle="plaid-y", prix_ttc=0, variantes=[]))
        c = json.loads(json.dumps(COPY))
        c["produits"].append(dict(c["produits"][0], handle="plaid-y"))
        mondial(t, offre=o, copy=c)
        f = Faux()
        refus(lambda: lancer("fiches", f, True))
        assert f.mutations() == []


def test_tags():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("fiches", f, True)
        assert [v["input"]["tags"] for q, v in f.calls if "productSet(" in q] == [["cortex", "n"]]


def test_pages_non_publiees_et_titres():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("pages", f, True)
        vs = [v["page"] for q, v in f.calls if "pageCreate" in q]
        assert [(x["handle"], x["title"]) for x in vs] == [("livraison", "Livraison"), ("retours", "Retours"), ("a-propos", "À propos")]
        assert all(x["isPublished"] is False for x in vs)


def test_page_publiee_jamais_touchee():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        f = Faux(pages={"retours": {"id": "gid://shopify/Page/r", "title": "Retours", "body": "x", "isPublished": True}})
        refus(lambda: lancer("pages", f, True))
        assert f.mutations() == []
        assert "page retours publiée : pas touchée" in json.loads((n / "brouillon.json").read_text())["refus"][0]


def test_page_existante_sauvegardee_et_relecture():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        f = Faux(pages={"retours": {"id": "gid://shopify/Page/r", "title": "R", "body": "ancien", "isPublished": False}})
        lancer("pages", f, True)
        sauv = json.loads(next((n / "brouillon").glob("backup-*.json")).read_text())
        assert sauv["pages"]["retours"]["body"] == "ancien"
        f2 = Faux(pages={"retours": {"id": "gid://shopify/Page/r", "title": "R", "body": "ancien", "isPublished": False}}, derive=True)
        refus(lambda: lancer("pages", f2, True))  # relecture ne concorde pas


def test_faq_est_une_page():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("faq", f, True)
        assert not any("metafieldsSet" in q for q, v in f.calls)
        pg = [v["page"] for q, v in f.calls if "pageCreate" in q]
        assert len(pg) == 1 and pg[0]["handle"] == "faq" and pg[0]["title"] == "FAQ" and pg[0]["isPublished"] is False
        assert "Q ?" in pg[0]["body"]


def test_jeton_apres_verification_boutique():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        appels = []
        orig = p.jeton
        p.jeton = lambda niche, env: appels.append(1) or env
        try:
            refus(lambda: lancer("fiches", Faux(), True, env={"SHOPIFY_SHOP": "autre.myshopify.com"}))
            assert appels == []
            lancer("fiches", Faux(), False)
            assert appels == [1]
        finally:
            p.jeton = orig


def test_store_url_frontmatter_seulement():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        (n / "_index.md").write_text('---\ntitre: x\n---\nstore_url: "autre.myshopify.com"\n', encoding="utf-8")
        refus(lambda: lancer("fiches", Faux(), False))


def test_cli_codes():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        assert p.main(["n", "n_importe_quoi"]) == 2
        assert p.main(["inconnue", "fiches"]) == 1  # pas de _index.md : refus propre


if __name__ == "__main__":
    echecs = 0
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_") and callable(f):
            try:
                f()
                print(f"  ok   {nom}")
            except BaseException as e:  # noqa: BLE001
                echecs += 1
                print(f"  FAIL {nom} {e!r}")
    sys.exit(1 if echecs else 0)
