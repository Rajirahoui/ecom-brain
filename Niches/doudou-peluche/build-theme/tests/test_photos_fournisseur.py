import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))
import photos_fournisseur as pf  # noqa: E402


def _img(i, nom):
    return {"id": i, "image": {"url": f"https://cdn.shopify.com/s/files/1/x/files/{nom}?v=1"}}


FICHE = {"id": "P", "status": "ACTIVE",
         "media": {"nodes": [_img("M1", "chat-01-couverture.png"), _img("M2", "chat-06-taille.png"),
                             _img("M3", "Sd0f286eac91c41698f1710b3f416d6a9s.webp")]},
         "variants": {"nodes": [{"id": "V1", "media": {"nodes": [{"id": "M3"}]}},
                                {"id": "V2", "media": {"nodes": [{"id": "M1"}]}}]}}


def test_repere_la_photo_aliexpress():
    assert pf.est_fournisseur("https://cdn.shopify.com/s/files/1/x/files/Sd0f286eac91c41698f1710b3f416d6a9s.webp?v=1")
    assert pf.est_fournisseur("https://cdn.shopify.com/s/files/1/x/files/H5c0f0cf99dfd45af8211f5d9850a0376b.webp?v=1")
    assert not pf.est_fournisseur("https://cdn.shopify.com/s/files/1/x/files/chat-noir-rond-07-synthese_d3bde8a0.png")


def test_plan_variante_vers_couverture_puis_detache():
    p = pf.plan(FICHE)
    assert p == {"produit": "P", "retirer": ["M3"], "variantes": ["V1"], "couverture": "M1"}


def test_fiche_propre_rien_a_faire():
    propre = dict(FICHE, media={"nodes": FICHE["media"]["nodes"][:2]}, variants={"nodes": []})
    assert pf.plan(propre) is None


def test_photo_propre_a_chaque_variante_est_gardee():
    # imprimés ou coloris : chaque variante a SA photo, la remplacer par la couverture fausserait le choix
    coloris = dict(FICHE, media={"nodes": FICHE["media"]["nodes"] + [_img("M4", "Sa0f286eac91c41698f1710b3f416d6a9s.webp")]},
                   variants={"nodes": [{"id": "V1", "media": {"nodes": [{"id": "M3"}]}},
                                       {"id": "V2", "media": {"nodes": [{"id": "M4"}]}}]})
    assert pf.plan(coloris) is None


def test_refuse_une_fiche_sans_autre_photo():
    seule = dict(FICHE, media={"nodes": [FICHE["media"]["nodes"][2]]})
    try:
        pf.plan(seule)
    except ValueError:
        return
    raise AssertionError("une fiche ne doit pas finir sans photo")


def test_variantes_photos_vedette_sur_couverture_et_photos_maison_ignorees():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import variantes_photos as vp
    conf = {"vedette": "Crème"}
    fiche = {"variants": {"nodes": [
        {"id": "V1", "title": "Crème", "media": {"nodes": [_img("M1", "Sd0f286eac91c41698f1710b3f416d6a9s.webp")]}},
        {"id": "V2", "title": "Vert sapin", "media": {"nodes": [_img("M2", "Sa0f286eac91c41698f1710b3f416d6a9s.webp")]}},
        {"id": "V3", "title": "Rose", "media": {"nodes": [_img("M3", "oie-rose.png")]}}]}}
    lignes = vp.plan(fiche, "doudou-oie", conf)
    assert [(v, t, m) for v, t, m, _ in lignes] == [("V1", "Crème", "M1"), ("V2", "Vert sapin", "M2")]
    assert lignes[0][3] is None and lignes[1][3].name == "vert-sapin.png"


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, e)
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
