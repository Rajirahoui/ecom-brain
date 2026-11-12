"""Accès Admin GraphQL à la boutique « Le Tabouret de Bar » (nkzpcw-1y).

Le jeton vient de ~/.shopify-tabouret.env (SHOPIFY_SHOP, SHOPIFY_ACCESS_TOKEN),
renouvelé par `SHOPIFY_ENV_FILE=~/.shopify-tabouret.env _Scripts/shopify_token.sh`.
Rien de secret n'est écrit dans le vault.

Usage : import shopify_admin as sa ; sa.assert_shop() ; sa.gql(query, variables)
"""
from __future__ import annotations

import json
import os
import re
import time
import unicodedata
import urllib.request
from pathlib import Path

API_VERSION = "2025-10"
DOMAINE_ATTENDU = "nkzpcw-1y.myshopify.com"
ENV_FILE = Path(os.environ.get("SHOPIFY_ENV_FILE", Path.home() / ".shopify-tabouret.env"))


class ShopifyError(RuntimeError):
    pass


def _env() -> dict:
    vals = {}
    for ligne in ENV_FILE.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#") or "=" not in ligne:
            continue
        k, v = ligne.split("=", 1)
        vals[k.replace("export ", "").strip()] = v.strip().strip('"').strip("'")
    return vals


def _post(payload: dict) -> dict:
    env = _env()
    url = f"https://{env['SHOPIFY_SHOP']}/admin/api/{API_VERSION}/graphql.json"
    data = json.dumps(payload).encode("utf-8")
    for essai in range(5):
        req = urllib.request.Request(url, data=data, method="POST", headers={
            "Content-Type": "application/json; charset=utf-8",
            "X-Shopify-Access-Token": env["SHOPIFY_ACCESS_TOKEN"],
        })
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                rep = json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503) and essai < 4:
                time.sleep(2 * (essai + 1))
                continue
            raise ShopifyError(f"HTTP {e.code} : {e.read().decode('utf-8', 'replace')[:500]}")
        throttled = any("THROTTLED" in json.dumps(err) for err in rep.get("errors", []) or [])
        if throttled and essai < 4:
            time.sleep(3 * (essai + 1))
            continue
        return rep
    return rep


def _user_errors(obj) -> list:
    trouves = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "userErrors" and v:
                trouves.extend(v)
            else:
                trouves.extend(_user_errors(v))
    elif isinstance(obj, list):
        for v in obj:
            trouves.extend(_user_errors(v))
    return trouves


def gql(query: str, variables: dict | None = None) -> dict:
    """Exécute une requête ; lève ShopifyError sur `errors` ou sur des `userErrors` non vides."""
    rep = _post({"query": query, "variables": variables or {}})
    if rep.get("errors"):
        raise ShopifyError(json.dumps(rep["errors"], ensure_ascii=False)[:1500])
    data = rep.get("data") or {}
    ue = _user_errors(data)
    if ue:
        raise ShopifyError(json.dumps(ue, ensure_ascii=False)[:1500])
    return data


def slug(titre: str) -> str:
    s = unicodedata.normalize("NFKD", titre.strip().lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def assert_shop() -> None:
    d = gql("{ shop { myshopifyDomain } }")
    dom = d["shop"]["myshopifyDomain"]
    if dom != DOMAINE_ATTENDU:
        raise ShopifyError(f"Mauvaise boutique : {dom} (attendu {DOMAINE_ATTENDU})")


UPSERT = """mutation tbUpsert($themeId: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $themeId, files: $files) {
    upsertedThemeFiles { filename }
    userErrors { field message filename code }
  }
}"""


def upsert_theme_files(theme_id: str, files: dict[str, str]) -> None:
    """Écrit des fichiers texte dans un thème, par paquets de 10."""
    items = [{"filename": k, "body": {"type": "TEXT", "value": v}} for k, v in files.items()]
    for i in range(0, len(items), 10):
        gql(UPSERT, {"themeId": theme_id, "files": items[i:i + 10]})


def upsert_theme_base64(theme_id: str, files: dict[str, str]) -> None:
    """Écrit des fichiers binaires (valeur déjà encodée en base64), par paquets de 5."""
    items = [{"filename": k, "body": {"type": "BASE64", "value": v}} for k, v in files.items()]
    for i in range(0, len(items), 5):
        gql(UPSERT, {"themeId": theme_id, "files": items[i:i + 5]})


def read_theme_file(theme_id: str, filename: str) -> str | None:
    q = """query($id: ID!, $f: [String!]) { theme(id: $id) { files(filenames: $f, first: 1) {
      nodes { filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
    nodes = gql(q, {"id": theme_id, "f": [filename]})["theme"]["files"]["nodes"]
    return nodes[0]["body"].get("content") if nodes else None
