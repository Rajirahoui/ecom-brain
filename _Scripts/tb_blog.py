"""Robot blog du store tabouret de bar : un article par jour, tiré de la file des PAA.

La stratégie et l'ordre : `Niches/tabouret-de-bar/Blog — Stratégie PAA (2026-11-23).md`.
La file : `Niches/tabouret-de-bar/blog/file-paa.json` (une entrée par article, statut a_faire / publie).
La recette que suit le robot : `Niches/tabouret-de-bar/blog/Recette robot blog.md`.

Commandes :
  python tb_blog.py etat                 -> article publié aujourd'hui ? + titres déjà sur le blog
  python tb_blog.py suivant              -> la prochaine entrée de la file
  python tb_blog.py produits <handle>    -> produits ACTIFS d'une collection (titre, url, prix, image)
  python tb_blog.py lint <dossier>       -> contrôles du corps (corps.html) et du titre (article.json)
  python tb_blog.py devinettes <dossier> -> textes masqués du jeu des devinettes dans <dossier>/devinettes/blog/
  python tb_blog.py publier <dossier>    -> lint, image, articleCreate publié, file mise à jour

Un dossier d'article contient article.json (n, title, handle, summary, seo_title, seo_description,
image_alt, tags), corps.html et image.webp.
"""
from __future__ import annotations

import json
import re
import sys
import time
import unicodedata
from datetime import date, datetime
from pathlib import Path

ICI = Path(__file__).resolve().parent
BLOG_DIR = ICI.parent / "Niches" / "tabouret-de-bar" / "blog"
FILE_PAA = BLOG_DIR / "file-paa.json"
BLOG_ID = "gid://shopify/Blog/134567985477"  # blog « Actualités »
AUTEUR = "Lucka Tart"  # nom de plume de Raji (2026-11-23), affiché dans l'encadré auteur
DOMAINE = "https://le-tabouret-de-bar.com"

# « tabouret de bar » accordé ou coupé : tabouret(s) [haut(s)] de bar.
MOT_CLE = re.compile(r"\btabourets?\b(?:\s+hauts?)?\s+de\s+bar\b", re.I)


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", s)).strip()


def suivant(file: list[dict], titres_existants: list[str]) -> dict | None:
    """Première entrée a_faire dont le titre n'est pas déjà sur le blog."""
    deja = {_norm(t) for t in titres_existants}
    for e in file:
        if e.get("statut") != "publie" and _norm(e["h1"]) not in deja:
            return e
    return None


def publie_aujourdhui(articles: list[dict], jour: date, tz=None) -> bool:
    tz = tz or datetime.now().astimezone().tzinfo
    for a in articles:
        p = a.get("publishedAt")
        if p and datetime.fromisoformat(p.replace("Z", "+00:00")).astimezone(tz).date() == jour:
            return True
    return False


def typo_fr(html: str) -> str:
    """Espace insécable avant « : ; ? ! » dans le texte (pas dans les balises ni le JSON-LD) :
    sinon un « : » peut partir seul à la ligne dans un titre (vu le 23/11)."""
    morceaux = re.split(r"(<script.*?</script>|<[^>]+>)", html, flags=re.S | re.I)
    for i, m in enumerate(morceaux):
        if not m.startswith("<"):
            morceaux[i] = re.sub(r"[  ](?=[:;?!])", " ", m)
    return "".join(morceaux)


def _texte(h: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


STRONG_MIN, STRONG_MAX, STRONG_PAR_SECTION, STRONG_MOTS = 18, 25, 6, 7


def _lint_strong(visible: str) -> list[str]:
    """Raji, 30/11 : une vingtaine de <strong> par article, bien répartis : le mot-clé
    principal et les mots-clés sémantiques. Le libellé « Conseil : » ne compte pas."""
    err = []
    morceaux = re.split(r"(?=<h2)", visible)
    tous = []
    for i, m in enumerate(morceaux):
        forts = [_texte(s) for s in re.findall(r"<strong>(.*?)</strong>", m, re.S | re.I)]
        forts = [s for s in forts if not re.fullmatch(r"conseil\s*:?", s, re.I)]
        tous += forts
        nom = "intro" if i == 0 else f"section « {_texte(re.match(r'<h2[^>]*>(.*?)</h2>', m, re.S).group(1))} »"
        if not forts:
            err.append(f"aucun <strong> dans l'{nom}" if i == 0 else f"aucun <strong> dans la {nom}")
        elif len(forts) > STRONG_PAR_SECTION:
            err.append(f"{len(forts)} <strong> dans la {nom} ({STRONG_PAR_SECTION} au plus : les répartir)")
    if not STRONG_MIN <= len(tous) <= STRONG_MAX:
        err.append(f"{len(tous)} <strong> (une vingtaine : {STRONG_MIN} à {STRONG_MAX})")
    vus = set()
    for s in tous:
        if _norm(s) in vus:
            err.append(f"<strong> en double : {s}")
        vus.add(_norm(s))
        if len(s.split()) > STRONG_MOTS:
            err.append(f"<strong> de {len(s.split())} mots ({STRONG_MOTS} au plus) : {s}")
    if sum(1 for s in tous if MOT_CLE.search(s)) < 2:
        err.append("mot-clé principal « tabouret de bar » en <strong> 2 fois au moins (formes variées)")
    return err


def lint(html: str, titre: str) -> list[str]:
    """Contrôles bloquants avant publication. Liste vide = conforme."""
    err = []
    if not MOT_CLE.search(titre):
        err.append(f"H1 sans « tabouret de bar » : {titre}")
    for niv, h in re.findall(r"<h([1-4])[^>]*>(.*?)</h\1>", html, re.S | re.I):
        if not MOT_CLE.search(_texte(h)):
            err.append(f"Hn sans « tabouret de bar » (h{niv}) : {_texte(h)}")
        if re.search(r"\b(sources?|ressources?)\b", _texte(h), re.I):
            err.append(f"bloc Sources interdit : {_texte(h)}")
    liens = re.findall(r"<a\s[^>]*href=", html, re.I)
    if len(liens) > 3:
        err.append(f"{len(liens)} liens cliquables (3 au plus)")
    visible = re.sub(r"<script.*?</script>", "", html, flags=re.S | re.I)
    if "—" in visible or "–" in visible:
        err.append("tiret long interdit")
    if "**" in visible:
        err.append("markdown ** dans le HTML")
    if re.search(r"\sstyle=", visible, re.I):
        err.append("style en ligne interdit : la DA vient du thème (assets/tb-blog.css)")
    for carte in re.findall(r'<div class="tb-produit">(.*?)</div>', visible, re.S):
        if re.search(r"<p(?![^>]*tb-produit-nom)", carte):
            err.append("description sous un produit : image, nom et bouton seulement (Raji, 23/11)")
    err += _lint_strong(visible)
    # Raji, 26/11 : des listes à puces dans chaque article (2 au moins, 2 points chacune)
    listes = [u for u in re.findall(r"<ul[^>]*>(.*?)</ul>", visible, re.S | re.I)
              if len(re.findall(r"<li[\s>]", u, re.I)) >= 2]
    if len(listes) < 2:
        err.append(f"{len(listes)} liste(s) à puces de 2 points au moins (2 listes à puces au moins)")
    # produits : 1 ou 2, juste après l'intro (avant le premier h2)
    avant, _, _ = visible.partition("<h2")
    if 'class="tb-produits"' not in avant:
        err.append("bloc produit absent avant le premier H2")
    n_prod = len(re.findall(r'class="tb-produit"', visible))
    if not 1 <= n_prod <= 2:
        err.append(f"{n_prod} produit(s) mis en avant (1 ou 2)")
    intro = _texte(avant.split('<div class="tb-produits"')[0])
    if len(intro.split()) > 90:
        err.append(f"intro de {len(intro.split())} mots (80 visés, 90 au plus)")
    # FAQ : JSON-LD FAQPage d'au moins 3 questions, chacune visible en titre
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    qs = []
    if m:
        try:
            d = json.loads(m.group(1))
            if d.get("@type") == "FAQPage":
                qs = [q["name"] for q in d.get("mainEntity", [])]
        except (ValueError, KeyError, TypeError):
            pass
    titres = {_norm(_texte(h)) for h in re.findall(r"<h[2-4][^>]*>(.*?)</h[2-4]>", visible, re.S)}
    if len(qs) < 3 or any(_norm(q) not in titres for q in qs):
        err.append("FAQ : JSON-LD FAQPage de 3 questions au moins, chacune visible en titre")
    return err


# --- Jeu des devinettes (méthode de Raji, 15/11) -----------------------------

def blocs_devinette(html: str) -> list[tuple[str, str]]:
    """L'intro, puis une section par H2 (titre + contenu), sans bloc produit ni JSON-LD."""
    h = re.sub(r"<script.*?</script>", "", html, flags=re.S | re.I)
    h = re.sub(r'<div class="tb-produits".*?</div>\s*</div>\s*</div>', "", h, flags=re.S)
    h = re.sub(r'<div class="tb-produits".*?(?=<h2|$)', "", h, flags=re.S)
    morceaux = re.split(r"(?=<h2)", h)
    blocs = [("00-intro", _texte(morceaux[0]))] if _texte(morceaux[0]) else []
    for i, m in enumerate(morceaux[1:], 1):
        blocs.append((f"{i:02d}-section", _texte(m)))
    return blocs


def prep_devinettes(html: str, dossier: Path) -> Path:
    """Écrit les textes masqués (mot-clé « tabouret de bar » sous toutes ses coupures) dans <dossier>/blog/."""
    sys.path.insert(0, str(ICI))
    import tb_devinettes as dv
    d = dossier / "blog"
    d.mkdir(parents=True, exist_ok=True)
    mots = ["tabouret", "bar"]
    for nom, texte in blocs_devinette(html):
        (d / f"{nom}.txt").write_text(dv.CONSIGNE.format(dv.masquer(texte, mots)), encoding="utf-8")
    (d / "mots.json").write_text(json.dumps(mots), encoding="utf-8")
    return d


# --- Shopify ---------------------------------------------------------------

def _sa():
    sys.path.insert(0, str(ICI))
    import shopify_admin as sa
    return sa


def articles_du_blog() -> list[dict]:
    q = """query($id:ID!,$c:String){ blog(id:$id){ articles(first:250, after:$c){
      nodes { id title handle publishedAt isPublished } pageInfo { hasNextPage endCursor } } } }"""
    out, c = [], None
    while True:
        r = _sa().gql(q, {"id": BLOG_ID, "c": c})["blog"]["articles"]
        out += r["nodes"]
        if not r["pageInfo"]["hasNextPage"]:
            return out
        c = r["pageInfo"]["endCursor"]


def produits(handle: str) -> list[dict]:
    q = """query($h:String!){ collectionByHandle(handle:$h){ products(first:50){ nodes {
      title handle status onlineStoreUrl priceRangeV2 { minVariantPrice { amount } }
      featuredMedia { preview { image { url altText } } } } } } }"""
    c = _sa().gql(q, {"h": handle})["collectionByHandle"]
    if not c:
        raise SystemExit(f"collection inconnue : {handle}")
    return [{"titre": p["title"], "url": f"/products/{p['handle']}",
             "prix": p["priceRangeV2"]["minVariantPrice"]["amount"],
             "image": (p["featuredMedia"] or {}).get("preview", {}).get("image", {}).get("url"),
             "alt": (p["featuredMedia"] or {}).get("preview", {}).get("image", {}).get("altText")}
            for p in c["products"]["nodes"] if p["status"] == "ACTIVE"]


def _envoyer_image(chemin: Path, alt: str, nom: str | None = None) -> str:
    """Envoie l'image dans Fichiers sous un nom parlant (le handle de l'article) et rend son URL CDN."""
    # L'antivirus AVG intercepte le HTTPS (racine « AVG Web/Mail Shield Root ») : on vérifie avec le
    # magasin de certificats du système, comme tb_produits.py, au lieu du paquet certifi.
    try:
        import truststore
        truststore.inject_into_ssl()
    except ImportError:
        pass
    import requests
    sa = _sa()
    data = chemin.read_bytes()
    nom = nom or chemin.name
    mime = "image/webp" if chemin.suffix == ".webp" else "image/jpeg"
    t = sa.gql("""mutation($i:[StagedUploadInput!]!){ stagedUploadsCreate(input:$i){
      stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }""",
               {"i": [{"resource": "FILE", "filename": nom, "mimeType": mime,
                       "httpMethod": "POST", "fileSize": str(len(data))}]})["stagedUploadsCreate"]["stagedTargets"][0]
    r = requests.post(t["url"], data={p["name"]: p["value"] for p in t["parameters"]},
                      files={"file": (nom, data, mime)}, timeout=180)
    if r.status_code not in (200, 201, 204):
        raise sa.ShopifyError(f"envoi image : HTTP {r.status_code} {r.text[:300]}")
    f = sa.gql("""mutation($f:[FileCreateInput!]!){ fileCreate(files:$f){ files { id } userErrors { field message } } }""",
               {"f": [{"originalSource": t["resourceUrl"], "contentType": "IMAGE", "alt": alt}]})["fileCreate"]["files"][0]
    for _ in range(30):
        n = sa.gql("""query($id:ID!){ node(id:$id){ ... on MediaImage { fileStatus image { url } } } }""", {"id": f["id"]})["node"]
        if n["fileStatus"] == "READY" and n.get("image"):
            return n["image"]["url"]
        if n["fileStatus"] == "FAILED":
            raise sa.ShopifyError("image refusée par Shopify")
        time.sleep(3)
    raise sa.ShopifyError("image pas prête après 90 s")


def publier(dossier: Path) -> dict:
    sa = _sa()
    sa.assert_shop()
    meta = json.loads((dossier / "article.json").read_text(encoding="utf-8"))
    corps = typo_fr((dossier / "corps.html").read_text(encoding="utf-8"))
    erreurs = lint(corps, meta["title"])
    if erreurs:
        raise SystemExit("LINT KO, rien publié :\n- " + "\n- ".join(erreurs))
    arts = articles_du_blog()
    if publie_aujourdhui(arts, date.today()):
        raise SystemExit("Un article est déjà publié aujourd'hui : rien publié (un par jour).")
    if _norm(meta["title"]) in {_norm(a["title"]) for a in arts}:
        raise SystemExit("Ce titre existe déjà sur le blog : rien publié.")
    url_img = _envoyer_image(dossier / "image.webp", meta["image_alt"], meta["handle"] + ".webp")
    entree = {"blogId": BLOG_ID, "title": meta["title"], "handle": meta["handle"], "body": corps,
              "summary": meta["summary"], "isPublished": True, "author": {"name": AUTEUR},
              "tags": meta.get("tags", []), "image": {"url": url_img, "altText": meta["image_alt"]},
              "metafields": [
                  {"namespace": "global", "key": "title_tag", "type": "single_line_text_field", "value": meta["seo_title"]},
                  {"namespace": "global", "key": "description_tag", "type": "single_line_text_field", "value": meta["seo_description"]}]}
    r = sa.gql("""mutation($a:ArticleCreateInput!){ articleCreate(article:$a){
      article { id handle publishedAt } userErrors { field message } } }""", {"a": entree})["articleCreate"]
    art = r["article"]
    url = f"{DOMAINE}/blogs/actualites/{art['handle']}"
    file = json.loads(FILE_PAA.read_text(encoding="utf-8"))
    for e in file:
        if e["n"] == meta["n"]:
            e.update(statut="publie", date=date.today().isoformat(), article_id=art["id"], url=url)
    FILE_PAA.write_text(json.dumps(file, ensure_ascii=False, indent=1), encoding="utf-8")
    meta.update(article_id=art["id"], url=url, publie_le=art["publishedAt"])
    (dossier / "article.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"id": art["id"], "url": url}


def main(argv: list[str]) -> None:
    cmd = argv[0] if argv else "etat"
    sortie = lambda o: print(json.dumps(o, ensure_ascii=False, indent=1))
    if cmd == "etat":
        arts = articles_du_blog()
        sortie({"publie_aujourdhui": publie_aujourdhui(arts, date.today()),
                "titres": [a["title"] for a in arts]})
    elif cmd == "suivant":
        file = json.loads(FILE_PAA.read_text(encoding="utf-8"))
        sortie(suivant(file, [a["title"] for a in articles_du_blog()]))
    elif cmd == "produits":
        sortie(produits(argv[1]))
    elif cmd == "lint":
        d = Path(argv[1])
        e = lint((d / "corps.html").read_text(encoding="utf-8"),
                 json.loads((d / "article.json").read_text(encoding="utf-8"))["title"])
        sortie({"ok": not e, "erreurs": e})
        sys.exit(0 if not e else 1)
    elif cmd == "devinettes":
        d = Path(argv[1])
        print(prep_devinettes((d / "corps.html").read_text(encoding="utf-8"), d / "devinettes"))
    elif cmd == "publier":
        sortie(publier(Path(argv[1])))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
