"""Traductions du contenu Calinuage de, nl, en (auto-runner : python3 tests/test_i18n.py)."""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "i18n"))
import enregistrer
import glossaire
import mots_cles
import segments


def res(gid, type_, poignee, perime=(), **cles):
    return {"resourceId": gid, "type": type_, "handle": poignee,
            "contenu": [{"key": k, "value": v, "digest": "d-" + k,
                         "digest_actuel": ("autre" if k in perime else "d-" + k)} for k, v in cles.items()]}


SOURCE_COLLECTION_CADEAU = [res("gid://shopify/Collection/1", "COLLECTION", "cadeau-naissance",
                                title="Cadeau de naissance", body_html="<p>Un cadeau tout doux.</p>",
                                handle="cadeau-naissance")]
SOURCE_CGV = [res("gid://shopify/ShopPolicy/1", "SHOP_POLICY", "terms-of-service",
                  body="<p>Les présentes conditions.</p>")]
SOURCE_DIGEST_PERIME = [res("gid://shopify/Product/9", "PRODUCT", "lapin", perime=("title",), title="Lapin")]
SOURCE = SOURCE_COLLECTION_CADEAU + [
    res("gid://shopify/Product/1", "PRODUCT", "doudou-lapin", title="Doudou lapin", handle="doudou-lapin"),
    res("gid://shopify/Product/2", "PRODUCT", "doudou-lapin-rose", title="Doudou lapin", handle="doudou-lapin-rose"),
    res("gid://shopify/Product/3", "PRODUCT", "ours-creme", title="Ours crème", handle="ours-creme"),
]
MEMOIRES = {
    "de": {"Cadeau de naissance": "Geburtsgeschenk", "Un cadeau tout doux.": "Ein kuschelweiches Geschenk.",
           "Les présentes conditions.": "Diese Bedingungen.", "Lapin": "Hase", "Doudou lapin": "Schnuffeltuch Hase",
           "Ours crème": "Bär Creme"},
    "nl": {"Cadeau de naissance": "Kraamcadeau", "Un cadeau tout doux.": "Een zacht cadeau.",
           "Les présentes conditions.": "Deze voorwaarden.", "Lapin": "Konijn", "Doudou lapin": "Knuffeldoekje konijn",
           "Ours crème": "Beer crème"},
    "en": {"Cadeau de naissance": "Newborn gift", "Un cadeau tout doux.": "A soft gift.",
           "Les présentes conditions.": "These terms.", "Lapin": "Rabbit", "Doudou lapin": "Rabbit comforter",
           "Ours crème": "Cream bear"},
}


def valeur(e, cle):
    return next(i["value"] for inputs in e.values() for i in inputs if i["key"] == cle)


def handles(e):
    return [i["value"] for inputs in e.values() for i in inputs if i["key"] == "handle"]


def pytest_raises(exc):
    class Ctx:
        def __enter__(self):
            return self

        def __exit__(self, t, v, tb):
            assert t is not None and issubclass(t, exc), f"{exc.__name__} attendue"
            return True
    return Ctx()


def test_aller_retour_identite():
    h = '<p>Un doudou <strong>tout doux</strong>.</p><img alt="Lapin gris">'
    assert segments.recomposer(h, {s: s for s in segments.segmenter(h)}) == h


def test_segment_garde_la_phrase_entiere():
    assert segments.segmenter('<p>Un doudou <strong>tout doux</strong>.</p><img alt="Lapin gris">') == \
        ["Un doudou <strong>tout doux</strong>.", "Lapin gris"]  # la phrase reste entière, balises en ligne comprises


def test_segment_manquant_bloque():
    with pytest_raises(segments.SegmentManquant):
        segments.recomposer("<p>Bonjour</p>", {})


def test_glossaire_respecte():
    m = {"Doudou plat lapin": "Schnuffeltuch Hase"}
    assert glossaire.ecarts(m, "de") == []
    assert glossaire.ecarts({"Doudou plat lapin": "Kuscheltuch Hase"}, "de") != []


def test_surcharge_mot_cle_prioritaire():
    e = enregistrer.entrees(SOURCE_COLLECTION_CADEAU, MEMOIRES, mots_cles.SURCHARGES, "de")
    assert valeur(e, "title") == "Geschenk zur Geburt"


def test_handles_uniques_et_ascii():
    for l in ("de", "nl", "en"):
        h = handles(enregistrer.entrees(SOURCE, MEMOIRES, mots_cles.SURCHARGES, l))
        assert len(h) == len(SOURCE) and len(h) == len(set(h)), (l, h)
        assert all(re.fullmatch(r"[a-z0-9-]+", x) for x in h), (l, h)


def test_legal_porte_la_clause():
    e = enregistrer.entrees(SOURCE_CGV, MEMOIRES, {}, "nl")
    assert "De Franse versie is bindend." in valeur(e, "body")


def test_digest_frais_sinon_saute():
    assert enregistrer.entrees(SOURCE_DIGEST_PERIME, MEMOIRES, {}, "de") == {}


def test_zero_cadratin_zero_3_plus():
    vraies = {l: enregistrer.memoire(l) for l in ("de", "nl", "en")}
    for l, m in {**MEMOIRES, **{f"vraie-{k}": v for k, v in vraies.items()}}.items():
        assert not any("—" in v or re.search(r"3\s*\+", v) for v in m.values()), l



def test_texte_riche_aller_retour():
    import json
    riche = {"type": "root", "children": [{"type": "paragraph", "children": [
        {"type": "text", "value": "Un "}, {"type": "text", "value": "doudou bébé", "bold": True},
        {"type": "text", "value": ", le "}, {"type": "link", "url": "/collections/doudou-plat", "children": [{"type": "text", "value": "doudou plat"}]},
        {"type": "text", "value": "."}]}]}
    r = {"resourceId": "m", "type": "METAFIELD", "handle": "x", "mf": "cal.seo_texte", "mf_type": "rich_text_field"}
    item = {"key": "value", "value": json.dumps(riche), "digest": "d"}
    vus = enregistrer.textes(r, item, {}, "de")
    assert vus == ['Un <b>doudou bébé</b>, le <a href="/collections/doudou-plat">doudou plat</a>.'], vus
    assert json.loads(enregistrer._appliquer(r, item, lambda s: s, "de")) == riche


def test_avis_traduits_dates_et_marques():
    import json
    r = {"resourceId": "m", "type": "METAFIELD", "handle": "x", "mf": "cal.avis", "mf_type": "json"}
    v = {"avis": [{"texte": "Toute douce !", "date": "29 mars 2026", "pays": "FR", "traduit": False}]}
    out = json.loads(enregistrer._appliquer(r, {"key": "value", "value": json.dumps(v), "digest": "d"}, lambda s: "So weich!", "de"))
    assert out["avis"][0] == {"texte": "So weich!", "date": "29. März 2026", "pays": "FR", "traduit": True}


def test_handle_identique_a_l_original_non_envoye():
    """09/12 : Shopify refuse « contact » traduit en « contact » (déjà pris) ; un handle d'origine est réservé."""
    src = [res("gid://shopify/Page/1", "PAGE", "contact", title="Contact", handle="contact"),
           res("gid://shopify/Page/2", "PAGE", "aide", title="Aide", handle="aide")]
    e = enregistrer.entrees(src, {"en": {"Contact": "Contact", "Aide": "Contact"}}, {}, "en")
    assert handles(e) == ["contact-2"], handles(e)


def test_anglais_australien_au_delai_australie():
    """L'anglais ne sert que /en-au : délai de l'Australie (Raji, 09/12), jamais celui de l'Europe."""
    import json
    from glossaire import GLOSSAIRE
    assert GLOSSAIRE["6 à 10 jours ouvrés"]["en"] == "8 to 15 business days"
    mem = json.loads((Path(__file__).resolve().parents[1] / "i18n" / "memoire" / "en.json").read_text())
    assert not [k for k, v in mem.items() if "6 to 10" in v]
    assert not [v for v in mem.values() if re.search(r"\d\s?€|€\s?\d", v)], "offre en euros promise en AUD"

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
