#!/usr/bin/env python3
"""Tests de _Scripts/pousser_brouillon.py (transport factice, aucune requete reelle).
Lancer : python3 _Scripts/test_pousser_brouillon.py"""

import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pousser_brouillon as p  # noqa: E402

BOUTIQUE = "test-1.myshopify.com"
ENV = {"SHOPIFY_SHOP": BOUTIQUE, "SHOPIFY_ACCESS_TOKEN": "t", "SHOPIFY_API_VERSION": "2026-10"}
OFFRE = {"produits": [{"handle": "plaid-x", "titre_provisoire": "Plaid X", "prix_ttc": 39.9,
                       "variantes": [{"titre": "Gris", "prix_ttc": 39.9, "sku": "PX-G"}, {"titre": "Beige", "prix_ttc": 39.9}]}]}
COPY = {"produits": [{"handle": "plaid-x", "titre": "Plaid X chaud", "h1": "Plaid X", "accroche": "a",
                      "benefices": ["Doux", "Lourd"], "recevez": ["Un plaid"], "description_html": "<p>Doux</p>",
                      "faq": [{"q": "Q ?", "r": "R."}], "specs": [{"cle": "Matiere", "valeur": "Laine", "source": "fournisseur"}],
                      "seo": {"title": "Plaid X", "description": "Un plaid doux."}, "alt": ["vue 1", "vue 2"]}],
        "faq_globale": [{"q": "Delai ?", "r": "Sous 30 jours."}],
        "pages": {"livraison": "<p>Livraison</p>", "retours": {"titre": "Retours", "html": "<p>14 j</p>"}}}


def md5(b):
    return hashlib.md5(b).hexdigest()


class Faux:
    """Transport factice : enregistre tout, repond selon l'etat."""
    def __init__(self, produits=None, actifs=0, themes=None, domaine=BOUTIQUE):
        self.produits = dict(produits or {})  # handle -> {id,status}
        self.actifs = actifs
        self.themes = themes if themes is not None else [{"id": "gid://shopify/OnlineStoreTheme/2", "role": "UNPUBLISHED"},
                                                         {"id": "gid://shopify/OnlineStoreTheme/1", "role": "MAIN"}]
        self.domaine = domaine
        self.calls = []

    def mutations(self):
        return [c for c in self.calls if c[0].lstrip().startswith("mutation")]

    def __call__(self, env, q, v):
        self.calls.append((q, v))
        d = {}
        if "metafield(namespace" in q:
            d = {"shop": {"id": "gid://shopify/Shop/1", "metafield": None}}
        elif "myshopifyDomain" in q:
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
            self.produits[i["handle"]] = {"id": i.get("id") or "gid://shopify/Product/9", "status": i["status"],
                                          "title": i["title"], "descriptionHtml": i["descriptionHtml"], "seo": i["seo"]}
            d = {"productSet": {"product": dict(self.produits[i["handle"]], handle=i["handle"]), "userErrors": []}}
        elif "metafieldsSet" in q:
            d = {"metafieldsSet": {"userErrors": []}}
        elif "stagedUploadsCreate" in q:
            d = {"stagedUploadsCreate": {"stagedTargets": [{"url": "https://up/x", "resourceUrl": "https://r/x", "parameters": []}
                                                           for _ in v["input"]], "userErrors": []}}
        elif "productCreateMedia" in q:
            d = {"productCreateMedia": {"media": [{"id": f"m{i}"} for i, _ in enumerate(v["media"])], "mediaUserErrors": []}}
        elif "productReorderMedia" in q:
            d = {"productReorderMedia": {"userErrors": []}}
        elif "pageCreate" in q or "pageUpdate" in q:
            d = {"pageCreate": {"page": {"id": "p"}, "userErrors": []}, "pageUpdate": {"page": {"id": "p"}, "userErrors": []}}
        elif "pages(" in q:
            d = {"pages": {"nodes": []}}
        elif "product(id" in q:
            pr = next((dict(x, handle=h) for h, x in self.produits.items() if x["id"] == v["id"]), None)
            d = {"product": pr}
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


def lancer(quoi, faux, ecrire=False, sonde=lambda e: True, tmp=None, **kw):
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


def test_images_ordre_et_alt():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        (n / "a.webp").write_bytes(b"1")
        (n / "b.webp").write_bytes(b"2")
        (n / "images-plaid-x.json").write_text(json.dumps({"images": [
            {"n": 2, "fichier": "b.webp", "role": "ambiance", "md5": md5(b"2"), "etat": "ok"},
            {"n": 1, "fichier": "a.webp", "role": "principal", "md5": md5(b"1"), "etat": "ok"}]}), encoding="utf-8")
        f = Faux(produits={"plaid-x": {"id": "gid://shopify/Product/9", "status": "DRAFT"}})
        envoyes = []
        lancer("images", f, True, televerser=lambda url, params, data: envoyes.append(data))
        assert envoyes == [b"1", b"2"]  # ordre n
        med = [v["media"] for q, v in f.calls if "productCreateMedia" in q][0]
        assert [m["alt"] for m in med] == ["vue 1", "vue 2"]
        assert any("productReorderMedia" in q for q, v in f.calls)


def test_sauvegarde_et_relecture():
    with tempfile.TemporaryDirectory() as t:
        n = mondial(t)
        f = Faux(produits={"plaid-x": {"id": "gid://shopify/Product/9", "status": "DRAFT", "title": "Ancien"}})
        lancer("fiches", f, True)
        sauv = list((n / "brouillon").glob("backup-*.json"))
        assert len(sauv) == 1 and json.loads(sauv[0].read_text())["produits"]["plaid-x"]["title"] == "Ancien"
        b = json.loads((n / "brouillon.json").read_text())
        assert b["store"] == BOUTIQUE and b["etat_lu"]["mot_de_passe"] is True and b["sauvegarde"]
        assert b["ecritures"][0]["relu"] is True and b["ecritures"][0]["diff"] == []
        # la sauvegarde precede la premiere mutation
        i_mut = next(i for i, (q, v) in enumerate(f.calls) if q.lstrip().startswith("mutation"))
        assert i_mut > 0


def test_pages_non_publiees():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("pages", f, True)
        vs = [v for q, v in f.calls if "pageCreate" in q]
        assert len(vs) == 2 and all(v["page"]["isPublished"] is False for v in vs)


def test_faq_metachamp_boutique():
    with tempfile.TemporaryDirectory() as t:
        mondial(t)
        f = Faux()
        lancer("faq", f, True)
        m = [x for q, v in f.calls if "metafieldsSet" in q for x in v["m"]]
        assert m and m[0]["key"] == "faq_globale" and m[0]["namespace"] == "cx"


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
