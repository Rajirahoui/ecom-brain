"""Crée les 58 collections du méga-menu (Le Tabouret de Bar) et construit main-menu.

Source : onglet « Collections » de
04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx
Chaque collection est automatique : un produit tagué <handle> y entre tout seul.
Idempotent : une collection existante (même handle) n'est pas recréée.

Usage : python -I _Scripts/tb_collections_menu.py [--menu-seulement]
"""
from __future__ import annotations

import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).parent))
import shopify_admin as sa  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
XLSX = RACINE / "04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx"
ONLINE_STORE = "gid://shopify/Publication/381408411973"

# Décision 1 du plan 2026-11-12-tabouret-build-nuit : regroupement des 21 chaises en 3 colonnes.
CHAISES = {
    "Par matière": ["Chaise de bar bois", "Chaise de bar rotin", "Chaise de bar en osier", "Chaise de bar tissu",
                    "Chaise de bar cuir", "Chaise de bar velours"],
    "Par couleur": ["Chaise de bar noire", "Chaise de bar verte", "Chaise de bar beige", "Chaise de bar terracotta"],
    "Par usage et style": ["Chaise de bar cuisine", "Chaise de bar extérieur", "Chaise de bar design",
                           "Chaise de bar scandinave", "Chaise de bar confortable", "Chaise de bar pivotante",
                           "Chaise de bar réglable", "Chaise de bar pliante", "Chaise de bar avec accoudoir",
                           "Chaise de bar 65 cm"],
}
HAUTEURS = ["Tabouret de bar 65 cm", "Tabouret de bar réglable", "Chaise de bar 65 cm", "Chaise de bar réglable"]
STYLES = ["Tabouret de bar design", "Tabouret de bar scandinave", "Tabouret de bar design italien",
          "Tabouret de bar vintage", "Tabouret de bar moderne", "Chaise de bar design", "Chaise de bar scandinave"]
COLONNES_TABOURETS = ["Par matière", "Par fonction", "Par couleur", "Par style", "Par usage"]


def lire_collections() -> list[tuple[str, str]]:
    ws = openpyxl.load_workbook(XLSX, read_only=True)["Collections"]
    out = []
    for r in ws.iter_rows(values_only=True):
        if r and isinstance(r[0], int) and r[2]:
            out.append((r[1], r[2]))
    return out


def existantes() -> dict[str, str]:
    q = """query($c:String){ collections(first:250, after:$c){ nodes { id handle } pageInfo { hasNextPage endCursor } } }"""
    res, c = {}, None
    while True:
        d = sa.gql(q, {"c": c})["collections"]
        res.update({n["handle"]: n["id"] for n in d["nodes"]})
        if not d["pageInfo"]["hasNextPage"]:
            return res
        c = d["pageInfo"]["endCursor"]


def creer_collections(cols: list[tuple[str, str]]) -> dict[str, str]:
    deja = existantes()
    m = """mutation($input: CollectionInput!){ collectionCreate(input:$input){ collection { id handle } userErrors { field message } } }"""
    pub = """mutation($id:ID!,$p:ID!){ publishablePublish(id:$id, input:{publicationId:$p}){ userErrors { field message } } }"""
    for _, titre in cols:
        h = sa.slug(titre)
        if h in deja:
            continue
        inp = {"title": titre, "handle": h, "templateSuffix": "",
               "ruleSet": {"appliedDisjunctively": False,
                           "rules": [{"column": "TAG", "relation": "EQUALS", "condition": h}]}}
        cid = sa.gql(m, {"input": inp})["collectionCreate"]["collection"]["id"]
        sa.gql(pub, {"id": cid, "p": ONLINE_STORE})
        deja[h] = cid
        print("créée", h)
    return deja


def item(titre: str, ids: dict[str, str], items=None) -> dict:
    h = sa.slug(titre)
    d = {"title": titre, "type": "COLLECTION", "resourceId": ids[h], "items": items or []}
    return d


def construire_menu(cols: list[tuple[str, str]], ids: dict[str, str]) -> list[dict]:
    par_col: dict[str, list[str]] = {}
    for col, titre in cols:
        par_col.setdefault(col, []).append(titre)
    tabourets = [{"title": c, "type": "HTTP", "url": "#", "items": [item(t, ids) for t in par_col[c]]}
                 for c in COLONNES_TABOURETS]
    chaises = [{"title": c, "type": "HTTP", "url": "#", "items": [item(t, ids) for t in lst]}
               for c, lst in CHAISES.items()]
    return [
        {"title": "Tabourets de bar", "type": "CATALOG", "items": tabourets},
        {"title": "Chaises de bar", "type": "COLLECTION", "resourceId": ids["chaise-de-bar"], "items": chaises},
        {"title": "Hauteurs", "type": "HTTP", "url": "/#hauteurs",
         "items": [item(t, ids) for t in HAUTEURS] + [{"title": "Guide des hauteurs", "type": "HTTP", "url": "/#hauteurs", "items": []}]},
        {"title": "Styles", "type": "HTTP", "url": "#", "items": [item(t, ids) for t in STYLES]},
        {"title": "Guide des hauteurs", "type": "HTTP", "url": "/#hauteurs", "items": []},
    ]


def ecrire_menu(items: list[dict]) -> None:
    mid = sa.gql('{ menus(first:20){ nodes { id handle } } }')["menus"]["nodes"]
    mid = next(n["id"] for n in mid if n["handle"] == "main-menu")
    m = """mutation($id:ID!,$t:String!,$h:String,$items:[MenuItemUpdateInput!]!){
      menuUpdate(id:$id, title:$t, handle:$h, items:$items){ menu { id items { title items { title items { title } } } } userErrors { field message } } }"""
    d = sa.gql(m, {"id": mid, "t": "Menu principal", "h": "main-menu", "items": items})
    menu = d["menuUpdate"]["menu"]["items"]
    print("menu :", [(i["title"], len(i["items"])) for i in menu])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sa.assert_shop()
    cols = lire_collections()
    assert len(cols) == 58, len(cols)
    ids = creer_collections(cols)
    ecrire_menu(construire_menu(cols, ids))
