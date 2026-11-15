"""Descriptions SEO des fiches produits du store tabouret de bar : contrôle, envoi, passage en actif.

Source de vérité : Niches/tabouret-de-bar/fiches-produits/<slug>.json, champ `description_html`.
Maillage (méthode du cerveau 01, § 6, règle de Raji du 15/11) : une fiche = une seule collection, la mère (1er tag).
Chaque fiche porte exactement 2 liens : sa collection mère et le produit qui la suit DANS cette collection, dans l'ordre
d'affichage de la boutique. Le dernier de la collection, ou une fiche seule : 1 lien (la mère), la phrase du produit
suivant est retirée. Le tri des collections est « meilleures ventes » : quand l'ordre change, relancer `--maillage --push`.

    python -I _Scripts/tb_descriptions_seo.py <slug>...              # contrôle
    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python -I _Scripts/tb_descriptions_seo.py --maillage --push   # tout réaligner
    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python -I _Scripts/tb_descriptions_seo.py <slug>... --push [--activer]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tb_collections_seo import normaliser  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
FICHES = RACINE / "Niches/tabouret-de-bar/fiches-produits"
MOTS_CLES = {"tabouret": re.compile(r"\btabourets?( hauts?)? de bar\b"), "chaise": re.compile(r"\bchaises?( hautes?)? de bar\b")}
INTERDITS = ["livraison", "gratuit", "garantie", "fait main", "[", "data-start"]
MOTS_MIN, MOTS_MAX = 220, 500
GRAS_MIN, GRAS_MAX = 4, 10
LIENS = 2  # méthode du cerveau 01, § 6 : la collection mère et le produit suivant, rien de plus
SEM_MIN = 4


def _visible(html: str) -> str:
    return " ".join(re.sub(r"<[^>]+>", " ", html).replace(" ", " ").split())


def insecables(html: str) -> str:
    """Espace insécable devant ? ! : ; dans le texte, jamais dans les balises."""
    morceaux = re.split(r"(<[^>]+>)", html)
    return "".join(m if m.startswith("<") else re.sub(r" ([?!:;])", " \\1", m) for m in morceaux)


REPERE = "{{PRODUIT_SUIVANT}}"


def suivants_par_collection(ordres: dict[str, list[str]], mere: dict[str, str]) -> dict[str, str | None]:
    """Règle de Raji (15/11) : le produit suivant est celui qui suit dans SA collection, dans l'ordre d'affichage.
    Le dernier de la collection ne lie que la collection (pas de retour au premier). Seul : aucun produit suivant.

    `ordres` ne contient que les produits en ligne. Une fiche hors ligne (brouillon, pas encore créée) n'a pas de
    produit suivant, et aucun produit en ligne ne la lie tant qu'elle n'est pas publiée."""
    out: dict[str, str | None] = {}
    for col, handles in ordres.items():
        membres = [h for h in handles if mere.get(h) == col]
        for i, h in enumerate(membres):
            out[h] = membres[i + 1] if i + 1 < len(membres) else None
    for h in mere:
        out.setdefault(h, None)
    return out


PAGE_VITRINE = 250


def ordre_vitrine(reponse: dict) -> list[str]:
    """Handles d'une réponse `/collections/<handle>/products.json`, dans l'ordre affiché."""
    produits = reponse["products"]
    if len(produits) >= PAGE_VITRINE:
        raise ValueError(f"collection de {PAGE_VITRINE} produits ou plus : la pagination n'est pas gérée")
    return [p["handle"] for p in produits]


def ordres_collections(collections: list[str]) -> dict[str, list[str]]:
    """Ordre d'affichage RÉEL de chaque collection : celui de la vitrine (products.json, produits publiés seulement).

    Pas l'API : avec des ventes à égalité, l'API Admin et l'API Storefront départagent le tri « meilleures ventes »
    par date de création, la vitrine autrement (constaté le 15/11 sur 2 collections)."""
    import time
    import urllib.error
    import urllib.request
    boutique = _shopify()._env()["SHOPIFY_SHOP"]
    ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36"
    out = {}
    for col in collections:
        req = urllib.request.Request(f"https://{boutique}/collections/{col}/products.json?limit={PAGE_VITRINE}", headers={"User-Agent": ua})
        for essai in range(5):
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    out[col] = ordre_vitrine(json.loads(r.read().decode("utf-8")))
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or essai == 4:
                    raise
                time.sleep(5 * (essai + 1))
        time.sleep(0.6)  # la vitrine répond 429 aux rafales
    return out


def rendre(html: str, handle: str | None, titre: str | None) -> str:
    """Remplace le repère par un lien vers le produit suivant, ancré sur son titre (mot-clé du produit cible).
    Sans produit suivant (seul dans sa collection), la phrase qui porte le repère est retirée."""
    if handle is None:
        return re.sub(r" [^.<>]*" + re.escape(REPERE) + r"[^.<]*\.", "", html)
    ancre = titre[:1].lower() + titre[1:]
    if ancre.startswith("chaise"):  # le produit suivant est une chaise : l'article s'accorde
        html = html.replace(" au " + REPERE, " à la " + REPERE).replace(" le " + REPERE, " la " + REPERE)
    return html.replace(REPERE, f'<a href="/products/{handle}">{ancre}</a>')


def erreurs_si_derniere(description_html: str) -> list[str]:
    """La fiche garde-t-elle ses MOTS_MIN mots sans la phrase du produit suivant (dernière de sa collection) ?"""
    n = len(_visible(insecables(rendre(description_html, None, None))).split())
    return [f"mots si dernière de sa collection : {n} ({MOTS_MIN} minimum)"] if n < MOTS_MIN else []


def mot_cle_de(collection: str) -> str:
    """Une copie rangée dans une collection « chaise de bar » porte « chaise de bar » (validé par Raji le 14/11)."""
    return "chaise" if collection.startswith("chaise-de-bar") else "tabouret"


def controler(html: str, mere: str, suivant: str, produits: set[str], collections: set[str], semantique: list[str],
              mot_cle: str = "tabouret") -> list[str]:
    err = []
    if "<h1" in html:
        err.append("H1 interdit dans la description (le titre du produit est le H1)")
    for t in re.findall(r"<h[2-6][^>]*>(.*?)</h[2-6]>", html, re.S):
        if not MOTS_CLES[mot_cle].search(normaliser(_visible(t))):
            err.append(f"Hn sans mot-clé : {_visible(t)}")
    texte = _visible(html)
    n = len(texte.split())
    if not MOTS_MIN <= n <= MOTS_MAX:
        err.append(f"mots : {n} ({MOTS_MIN} à {MOTS_MAX})")
    gras = [normaliser(_visible(g)) for g in re.findall(r"<strong>(.*?)</strong>", html, re.S)]
    if not GRAS_MIN <= len(gras) <= GRAS_MAX:
        err.append(f"<strong> : {len(gras)} ({GRAS_MIN} à {GRAS_MAX})")
    for g in sorted({g for g in gras if gras.count(g) > 1}):
        err.append(f"<strong> en double : {g}")
    liens = re.findall(r'href="([^"]+)"', html)
    attendus = LIENS if suivant else 1
    if len(liens) != attendus:
        err.append(f"liens : {len(liens)} ({attendus} : collection mère" + (" et produit suivant)" if suivant else ", seul dans sa collection)"))
    for u in liens:
        m = re.fullmatch(r"/(collections|products)/([a-z0-9-]+)", u)
        connus = collections if m and m.group(1) == "collections" else produits
        if not m or m.group(2) not in connus:
            err.append(f"lien inconnu : {u}")
    if f"/collections/{mere}" not in liens:
        err.append(f"collection mère non liée : /collections/{mere}")
    if suivant and f"/products/{suivant}" not in liens:
        err.append(f"produit suivant non lié : /products/{suivant}")
    t = normaliser(texte)
    for mot in INTERDITS:
        if mot in t:
            err.append(f"mot interdit : {mot}")
    presents = [s for s in semantique if normaliser(s) in t]
    if len(presents) < min(SEM_MIN, len(semantique)):
        err.append(f"sémantique : {len(presents)}/{len(semantique)} ({SEM_MIN} minimum)")
    return err


def ecrire_description(slug: str, html: str) -> None:
    """Remplace description_html dans la fiche JSON sans toucher au reste du fichier."""
    p = FICHES / f"{slug}.json"
    s = p.read_text(encoding="utf-8")
    ancien = '"description_html": ' + json.dumps(json.loads(s)["description_html"], ensure_ascii=False)
    assert s.count(ancien) == 1, f"{slug} : description_html introuvable tel quel"
    p.write_text(s.replace(ancien, '"description_html": ' + json.dumps(html, ensure_ascii=False)), encoding="utf-8", newline="")


def _shopify():
    import shopify_admin as sa
    return sa


def produits_existants() -> dict[str, dict]:
    q = "{ products(first:250){ nodes { id handle status } } }"
    return {p["handle"]: p for p in _shopify().gql(q, {})["products"]["nodes"]}


def publication_boutique() -> str:
    pubs = _shopify().gql("{ publications(first:10){ nodes { id name } } }", {})["publications"]["nodes"]
    return next(p["id"] for p in pubs if p["name"] == "Online Store")


def pousser(pid: str, html: str) -> None:
    m = "mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product { id } userErrors { field message } } }"
    r = _shopify().gql(m, {"p": {"id": pid, "descriptionHtml": html}})["productUpdate"]
    if r["userErrors"]:
        raise RuntimeError(r["userErrors"])


def activer(pid: str, publication: str) -> None:
    sa = _shopify()
    m = "mutation($p:ProductUpdateInput!){ productUpdate(product:$p){ product { status } userErrors { field message } } }"
    r = sa.gql(m, {"p": {"id": pid, "status": "ACTIVE"}})["productUpdate"]
    if r["userErrors"]:
        raise RuntimeError(r["userErrors"])
    m = "mutation($id:ID!,$pub:ID!){ publishablePublish(id:$id, input:[{publicationId:$pub}]){ userErrors { field message } } }"
    r = sa.gql(m, {"id": pid, "pub": publication})["publishablePublish"]
    if r["userErrors"]:
        raise RuntimeError(r["userErrors"])


_MAILLAGE: dict | None = None


def maillage() -> dict:
    """Fiches, collection mère et produit suivant de chacune, d'après l'ordre d'affichage réel (calculé une fois)."""
    global _MAILLAGE
    if _MAILLAGE is None:
        import tb_collections_seo as tc
        from tb_copies import toutes_les_fiches
        toutes = toutes_les_fiches()
        mere = {f["handle"]: f["tags"][0] for f in toutes}
        ordres = ordres_collections(sorted(set(mere.values()) & {h for _, h in tc._menu()}))
        _MAILLAGE = {"fiches": toutes, "mere": mere, "suivant": suivants_par_collection(ordres, mere),
                     "titres": {f["handle"]: f["titre"] for f in toutes}, "ordres": ordres}
    return _MAILLAGE


def description_rendue(f: dict) -> str:
    """Description prête à envoyer pour une fiche (utilisée aussi par tb_produits.py et tb_copies.py)."""
    m = maillage()
    h = m["suivant"].get(f["handle"])
    return insecables(rendre(f["description_html"], h, m["titres"].get(h)))


def main(args: list[str]) -> int:
    import tb_collections_seo as tc
    sys.stdout.reconfigure(encoding="utf-8")
    push, act = "--push" in args, "--activer" in args
    slugs = [a for a in args if not a.startswith("--")]
    existants = produits_existants()
    m = maillage()
    toutes, suiv = m["fiches"], m["suivant"]
    en_ligne = {h for h, p in existants.items() if p["status"] == "ACTIVE"}
    sem = tc.lire_semantique()
    collections = {h for _, h in tc._menu()}
    par_slug = {f["slug"]: f for f in toutes}
    # Sans slug : les fiches déjà créées (« --toutes » : aussi celles qui attendent leur carrousel, contrôle seul).
    cibles = slugs or [f["slug"] for f in toutes if "--toutes" in args or f["handle"] in existants]
    erreurs = 0
    for s in cibles:
        f = par_slug.get(s)
        if f is None:
            print(f"{s} : fiche inconnue")
            erreurs += 1
            continue
        html = description_rendue(f)
        e = controler(html, f["tags"][0], suiv[f["handle"]], en_ligne, collections, sem.get(f["tags"][0], []),
                     "chaise" if f["titre"].lower().startswith("chaise") else "tabouret") + erreurs_si_derniere(f["description_html"])
        for x in e:
            print(f"{s} : {x}")
        erreurs += len(e)
        if not e and push and f["handle"] not in existants:
            print(f"{s} : pas encore créé sur Shopify, contrôle seul (tb_produits.py le créera avec cette description)")
        elif not e and push:
            pousser(existants[f["handle"]]["id"], html)
            if act:
                activer(existants[f["handle"]]["id"], publication_boutique())
            print(f"poussé {s}" + (" + actif et publié" if act else ""))
    print(f"{len(cibles)} fiche(s), {erreurs} erreur(s)")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
