"""Copies de fiches produits par collection (décision de Raji du 14/11) : une copie par mot-clé visé.

Une copie ne stocke que ce qui change : titre, description, meta, collection visée et la fiche d'origine
(`copie_de`). Tout le reste (photos, prix, caractéristiques, FAQ) vient de l'original au moment de l'envoi :
modifier l'original modifie toutes ses copies. L'original perd le tag des collections de ses copies, pour
qu'une collection n'affiche jamais deux fois le même tabouret.

    Niches/tabouret-de-bar/fiches-produits/copies/<slug>.json   (registre lisible : fiches-produits/_copies.md)
    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python -I _Scripts/tb_copies.py <slug-copie>... --push
    python -I _Scripts/tb_copies.py --registre
"""
from __future__ import annotations

import copy
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

RACINE = Path(__file__).resolve().parent.parent
FICHES = RACINE / "Niches/tabouret-de-bar/fiches-produits"
COPIES = FICHES / "copies"


def handle_depuis_titre(titre: str) -> str:
    t = unicodedata.normalize("NFKD", titre).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def est_chaise(collection: str) -> bool:
    return collection.startswith("chaise-de-bar")


def fusion(original: dict, copie: dict) -> dict:
    """Fiche complète d'une copie : l'original, avec le titre, la description et la collection de la copie."""
    f = copy.deepcopy(original)
    f.update({"slug": copie["slug"], "copie_de": copie["copie_de"], "titre": copie["titre"], "seo_titre": copie["titre"],
              "handle": copie.get("handle") or handle_depuis_titre(copie["titre"]),
              "seo_description": copie["seo_description"], "description_html": copie["description_html"],
              "tags": [copie["collection"]] + (["chaise-de-bar"] if copie["collection"].startswith("chaise-de-bar-") else [])})
    if est_chaise(copie["collection"]):
        f["alts"] = [a.replace("Tabourets de bar", "Chaises de bar").replace("tabourets de bar", "chaises de bar")
                     .replace("Tabouret de bar", "Chaise de bar").replace("tabouret de bar", "chaise de bar") for a in f["alts"]]
    return f


def tags_original(tags: list[str], collections_des_copies: list[str]) -> list[str]:
    retirer = set(collections_des_copies)
    return [t for t in tags if t not in retirer]


def charger_copies() -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(COPIES.glob("*.json"))] if COPIES.exists() else []


def toutes_les_fiches() -> list[dict]:
    """Originaux (sans les tags cédés à leurs copies) puis copies complètes."""
    originaux = {json.loads(p.read_text(encoding="utf-8"))["slug"]: json.loads(p.read_text(encoding="utf-8")) for p in sorted(FICHES.glob("*.json"))}
    copies = charger_copies()
    cedes: dict[str, list[str]] = {}
    for c in copies:
        cedes.setdefault(c["copie_de"], []).append(c["collection"])
    out = []
    for s, f in originaux.items():
        f["tags"] = tags_original(f["tags"], cedes.get(s, []))
        out.append(f)
    return out + [fusion(originaux[c["copie_de"]], c) for c in copies]


def ecrire_registre() -> Path:
    copies = charger_copies()
    lignes = ["# Registre des copies de fiches produits", "",
              "> Décision de Raji du 14/11 : une copie par mot-clé de collection.",
              "> Seuls le titre et la description changent ; photos, prix et caractéristiques viennent de l'original.",
              "> Pour « modifier un produit partout », modifier la fiche d'origine, puis renvoyer ses copies avec `tb_copies.py <slug-copie> --push`.", "",
              "| Fiche d'origine | Copie | Collection | Titre |", "|---|---|---|---|"]
    for c in sorted(copies, key=lambda c: (c["copie_de"], c["collection"])):
        lignes.append(f"| `{c['copie_de']}` | `{c['slug']}` | {c['collection']} | {c['titre']} |")
    p = FICHES / "_copies.md"
    p.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    return p


def _medias_original(sa, handle: str) -> list[str]:
    q = """query($q:String!){ products(first:1, query:$q){ nodes { handle media(first:30){ nodes { ... on MediaImage { image { url } } } } } } }"""
    n = sa.gql(q, {"q": f"handle:{handle}"})["products"]["nodes"]
    assert n and n[0]["handle"] == handle, f"original introuvable sur Shopify : {handle}"
    return [m["image"]["url"] for m in n[0]["media"]["nodes"] if m.get("image")]


def erreurs_copie(slug: str) -> list[str]:
    """Erreurs du contrôle SEO (tb_descriptions_seo) pour une copie, description rendue."""
    import tb_collections_seo as tc
    import tb_descriptions_seo as ds
    toutes = toutes_les_fiches()
    f = next(x for x in toutes if x["slug"] == slug)
    existants = set(ds.produits_existants())
    s = ds.suivants(toutes, [h for _, h in tc._menu()], existants)
    titres = {x["handle"]: x["titre"] for x in toutes}
    html = ds.insecables(ds.rendre(f["description_html"], s[f["handle"]], titres[s[f["handle"]]]))
    return ds.controler(html, f["tags"][0], s[f["handle"]], existants, {h for _, h in tc._menu()},
                        tc.lire_semantique().get(f["tags"][0], []), "chaise" if f["titre"].lower().startswith("chaise") else "tabouret")


def pousser_copie(slug: str) -> str:
    erreurs = erreurs_copie(slug)
    if erreurs:
        raise ValueError(f"{slug} : copie non envoyée, contrôle SEO en échec : {erreurs}")
    import shopify_admin as sa
    import tb_produits as tp
    import tb_descriptions_seo as ds
    fiches = {f["slug"]: f for f in toutes_les_fiches()}
    f = fiches[slug]
    orig = fiches[f["copie_de"]]
    existant = tp.produit_existant(f["handle"])
    fichiers = None
    if not existant or not existant["media"]["nodes"]:
        urls = _medias_original(sa, orig["handle"])
        assert len(urls) == len(f["alts"]), f"{slug} : {len(urls)} images pour {len(f['alts'])} alts"
        fichiers = [{"originalSource": u, "alt": a, "contentType": "IMAGE"} for u, a in zip(urls, f["alts"])]
    f["description_html"] = ds.description_rendue(f)
    entree = tp.construire_entree(f, fichiers, existant)
    entree["status"] = existant.get("status", "ACTIVE") if existant else "ACTIVE"
    entree["productType"] = "Chaise de bar" if est_chaise(f["tags"][0]) else "Tabouret de bar"
    entree["tags"] = sorted(set(entree["tags"] + ["copie", "copie-de-" + f["copie_de"]]))
    entree["variants"][0]["sku"] += "-" + f["tags"][0].replace("tabouret-de-bar-", "T-").replace("chaise-de-bar-", "C-")
    m = """mutation($input: ProductSetInput!, $sync: Boolean){ productSet(input:$input, synchronous:$sync){
      product { id handle status media(first:30){ nodes { id } } } userErrors { field message code } } }"""
    r = sa.gql(m, {"input": entree, "sync": True})["productSet"]
    if r["userErrors"]:
        raise RuntimeError(f"{slug} : {r['userErrors']}")
    p = r["product"]
    ds.activer(p["id"], ds.publication_boutique())
    # l'original cède la collection à sa copie
    o = tp.produit_existant(orig["handle"])
    if o:
        mr = "mutation($id:ID!,$t:[String!]!){ tagsRemove(id:$id, tags:$t){ userErrors { message } } }"
        sa.gql(mr, {"id": o["id"], "t": [f["tags"][0]]})
    return f"{p['handle']} | {p['status']} | {len(p['media']['nodes'])} images"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if "--registre" in args:
        print("registre :", ecrire_registre())
    if "--push" in args:
        import shopify_admin as sa
        sa.assert_shop()
        for s in [a for a in args if not a.startswith("--")]:
            print(pousser_copie(s))
        print("registre :", ecrire_registre())
