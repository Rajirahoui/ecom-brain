"""Tests de _Scripts/shopify_admin.py — appels HTTP simulés, aucun accès réseau."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import shopify_admin as sa  # noqa: E402


def test_slug_accents_et_espaces():
    assert sa.slug("Chaise de bar extérieur") == "chaise-de-bar-exterieur"
    assert sa.slug("Tabouret de bar bois et métal") == "tabouret-de-bar-bois-et-metal"
    assert sa.slug("  Tabouret de bar 65 cm ") == "tabouret-de-bar-65-cm"
    assert sa.slug("Chaise de bar en osier") == "chaise-de-bar-en-osier"


def test_gql_leve_sur_errors(monkeypatch):
    monkeypatch.setattr(sa, "_post", lambda payload: {"errors": [{"message": "boom"}]})
    with pytest.raises(sa.ShopifyError, match="boom"):
        sa.gql("{ shop { name } }")


def test_gql_leve_sur_userErrors(monkeypatch):
    rep = {"data": {"menuUpdate": {"menu": None, "userErrors": [{"field": ["title"], "message": "vide"}]}}}
    monkeypatch.setattr(sa, "_post", lambda payload: rep)
    with pytest.raises(sa.ShopifyError, match="vide"):
        sa.gql("mutation { menuUpdate { userErrors { message } } }")


def test_gql_renvoie_data(monkeypatch):
    monkeypatch.setattr(sa, "_post", lambda payload: {"data": {"shop": {"name": "X"}}})
    assert sa.gql("{ shop { name } }") == {"shop": {"name": "X"}}


def test_upsert_decoupe_par_paquets_de_10(monkeypatch):
    appels = []

    def faux_post(payload):
        appels.append(len(payload["variables"]["files"]))
        return {"data": {"themeFilesUpsert": {"upsertedThemeFiles": [], "userErrors": []}}}

    monkeypatch.setattr(sa, "_post", faux_post)
    fichiers = {f"sections/tb-{i}.liquid": "x" for i in range(23)}
    sa.upsert_theme_files("gid://shopify/OnlineStoreTheme/1", fichiers)
    assert appels == [10, 10, 3]


def test_assert_shop_refuse_un_autre_domaine(monkeypatch):
    monkeypatch.setattr(sa, "_post", lambda p: {"data": {"shop": {"myshopifyDomain": "autre.myshopify.com"}}})
    with pytest.raises(sa.ShopifyError, match="autre.myshopify.com"):
        sa.assert_shop()
