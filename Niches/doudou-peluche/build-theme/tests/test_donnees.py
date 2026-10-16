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


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
