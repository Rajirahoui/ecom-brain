import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import verifier_boutique, charger_env, MauvaiseBoutique


def faux_transport(domaine):
    def t(env, requete, variables):
        return {"data": {"shop": {"name": "x", "myshopifyDomain": domaine}}}
    return t


ENV_CHATELIERS = {"SHOPIFY_SHOP": "vzfbgt-k0.myshopify.com", "SHOPIFY_ACCESS_TOKEN": "t", "SHOPIFY_API_VERSION": "2025-07"}
ENV_CALINUAGE = {"SHOPIFY_SHOP": "calinuage-test.myshopify.com", "SHOPIFY_ACCESS_TOKEN": "t", "SHOPIFY_API_VERSION": "2025-07"}


def test_refuse_chateliers():
    try:
        verifier_boutique(ENV_CHATELIERS, "calinuage-test.myshopify.com", transport=faux_transport("vzfbgt-k0.myshopify.com"))
    except MauvaiseBoutique:
        return
    raise AssertionError("la boutique Chateliers aurait dû être refusée")


def test_accepte_calinuage():
    verifier_boutique(ENV_CALINUAGE, "calinuage-test.myshopify.com", transport=faux_transport("calinuage-test.myshopify.com"))


def test_refuse_env_par_defaut():
    try:
        charger_env(str(Path.home() / ".shopify-ecombrain.env"))
    except MauvaiseBoutique:
        return
    raise AssertionError("le fichier d'environnement de Chateliers aurait dû être refusé")


def test_refuse_reponse_sans_shop():
    def vide(env, requete, variables):
        return {"errors": [{"message": "Access denied"}]}
    try:
        verifier_boutique(ENV_CALINUAGE, "calinuage-test.myshopify.com", transport=vide)
    except MauvaiseBoutique:
        return
    raise AssertionError("une réponse sans boutique aurait dû être refusée")


def test_charge_un_env(tmp=Path("/tmp")):
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".env", delete=False) as f:
        f.write("# commentaire\nSHOPIFY_SHOP=calinuage-test.myshopify.com\nSHOPIFY_ACCESS_TOKEN=abc=def\n")
    env = charger_env(f.name)
    assert env["SHOPIFY_SHOP"] == "calinuage-test.myshopify.com"
    assert env["SHOPIFY_ACCESS_TOKEN"] == "abc=def"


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
