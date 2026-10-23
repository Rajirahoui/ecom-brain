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


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
