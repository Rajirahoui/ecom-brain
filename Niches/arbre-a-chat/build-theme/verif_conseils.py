#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le lot « bloc Conseils et gabarit blog » sur le site rendu.

Sans --theme : le theme en ligne. Avec --theme <id> : le theme d'apercu, par le
cookie que pose ?preview_theme_id= sur la premiere requete. Le script refuse de
conclure si la page ne declare pas cet id dans Shopify.theme.

Usage :
    python3 verif_conseils.py                 # site en ligne
    python3 verif_conseils.py --theme 1993…   # theme d'apercu
"""
import http.cookiejar
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BASE = "https://chateliers.com"
MOIS_FR = "janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre"
MOIS_EN = "January|February|March|April|May|June|July|August|September|October|November|December"
RACINE = Path(__file__).parent
FICHIERS_COPY = ["sections/ch-accueil.liquid", "sections/ch-article.liquid", "sections/ch-blog.liquid",
                 "sections/ch-footer.liquid", "snippets/ch-carte-guide.liquid", "snippets/ch-date-fr.liquid",
                 "snippets/ch-conseils-cartes.liquid", "assets/chatelier.css",
                 "templates/article.json", "templates/blog.json"]

jar = http.cookiejar.CookieJar()
ouvre = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
ouvre.addheaders = [("User-Agent", "Mozilla/5.0 (verif Chateliers)")]
THEME = None
_CACHE = {}


def page(chemin):
    if chemin in _CACHE:
        return _CACHE[chemin]
    with ouvre.open(BASE + chemin, timeout=60) as r:
        html = r.read().decode("utf-8", "replace")
    if THEME:
        m = re.search(r'Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)', html)
        assert m and m.group(1) == THEME, f"apercu non applique sur {chemin} (theme rendu : {m and m.group(1)})"
    _CACHE[chemin] = html
    return html


def statut(chemin):
    req = urllib.request.Request(BASE + chemin, method="HEAD")
    try:
        with ouvre.open(req, timeout=60) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def section(html, suffixe):
    """Le HTML de la section dont l'id se termine par __<suffixe>, div equilibres."""
    m = re.search(r'<div id="shopify-section-[^"]*__%s"' % suffixe, html)
    if not m:
        return ""
    depth = 0
    for t in re.finditer(r"<div\b|</div>", html[m.start():]):
        depth += 1 if t.group(0) == "<div" else -1
        if depth == 0:
            return html[m.start():m.start() + t.end()]
    return html[m.start():]


def articles():
    q = ("{ articles(first: 50, sortKey: PUBLISHED_AT, reverse: true) "
         "{ nodes { handle isPublished blog { handle } } } }")
    return [f"/blogs/{a['blog']['handle']}/{a['handle']}"
            for a in gql(q)["data"]["articles"]["nodes"] if a["isPublished"]]


CONTROLES = []


def controle(nom):
    def deco(f):
        CONTROLES.append((nom, f))
        return f
    return deco


@controle("accueil : 3 cartes de guide, toutes vers /blogs/conseils/")
def _accueil_cartes():
    h = page("/")
    hrefs = re.findall(r'<a class="ch-cs-carte" href="([^"]+)"', h)
    assert len(hrefs) == 3, f"{len(hrefs)} carte(s)"
    assert all(u.startswith("/blogs/conseils/") for u in hrefs), hrefs
    return hrefs


@controle("accueil : chaque « Lire le guide » est dans une carte-lien, plus aucun span mort")
def _accueil_lire():
    h = section(page("/"), "main")
    assert not re.search(r"<(span|div)[^>]*>Lire le guide\s*(→)?</\1>", h), "span/div « Lire le guide » sans lien"
    assert h.count("Lire le guide") == h.count('class="ch-cs-carte"') == 3, \
        f"{h.count('Lire le guide')} « Lire le guide » pour {h.count('class=\"ch-cs-carte\"')} carte(s)"


@controle("accueil : bloc statique Maine Coon retire, bloc Conseils entre différence et newsletter")
def _accueil_ordre():
    h = section(page("/"), "main")
    assert "Le marché vend du « XXL »" not in h, "bloc statique toujours la"
    assert 'class="ch-cs"' in h, "bloc Conseils absent"
    i_diff = h.index("Ce qui fait la différence")
    i_cs = h.index('class="ch-cs"')
    i_nl = h.index("Les prochains meubles")
    assert i_diff < i_cs < i_nl, (i_diff, i_cs, i_nl)
    assert h.count("{% render") == 0 and "ch-cs-glisse" in h


@controle("accueil : feuille de style porte le bloc Conseils (fond #F5EFE6, 16:9, rangee mobile)")
def _css():
    h = page("/")
    m = re.search(r'href="([^"]*chatelier\.css[^"]*)"', h)
    assert m, "chatelier.css non lie"
    url = m.group(1)
    url = url if url.startswith("http") else "https:" + url
    with ouvre.open(url, timeout=60) as r:
        css = r.read().decode("utf-8", "replace")
    # Shopify minifie les assets CSS : on compare sans aucun espace.
    compact = re.sub(r"\s+", "", css).lower()   # et passe les couleurs en minuscules
    for attendu in [".ch-cs{background:#f5efe6", "aspect-ratio:16/9", ".ch-cs-glisse",
                    "scroll-snap-type:xmandatory"]:
        assert attendu in compact, f"manque : {attendu}"


@controle("articles : tous rendus par ch-article (section main, ch-prose, ch-art-h1)")
def _articles_gabarit():
    for u in articles():
        h = page(u)
        assert re.search(r'id="shopify-section-template--\d+__main"', h), \
            f"{u} : section main absente (template Horizon ?)"
        assert 'class="ch-prose"' in h and "ch-art-h1" in h, f"{u} : gabarit ch-article absent"


@controle("articles : dates en francais, jamais en anglais")
def _articles_dates():
    for u in articles():
        h = page(u)
        assert re.search(r"Publié le \d{1,2} (%s) \d{4}" % MOIS_FR, h), f"{u} : date FR absente"
        assert not re.search(r"(Publié|mis à jour) le \d{1,2} (%s) \d{4}" % MOIS_EN, h), f"{u} : date anglaise"


@controle("articles : « À lire ensuite » avec 3 autres guides, jamais soi-meme")
def _articles_suite():
    for u in articles():
        h = page(u)
        assert "À lire ensuite" in h, f"{u} : bloc absent"
        hrefs = re.findall(r'<a class="ch-cs-carte" href="([^"]+)"', h)
        assert len(hrefs) == 3, f"{u} : {len(hrefs)} carte(s)"
        assert u not in hrefs, f"{u} : se cite lui-meme"


@controle("index du blog : une carte par article publie, un seul H1")
def _index():
    h = page("/blogs/conseils")
    n = len([a for a in articles() if a.startswith("/blogs/conseils/")])
    cartes = len(re.findall(r'<a class="ch-cs-carte"', h))
    assert cartes == n, f"{cartes} cartes pour {n} articles"
    assert len(re.findall(r"<h1\b", section(h, "main"))) == 1


@controle("footer : « Conseils » vers l'index du blog, plus de lien vers le seul Maine Coon")
def _footer():
    f = section(page("/"), "ch_footer")
    assert f, "footer introuvable"
    assert "Guide Maine Coon" not in f
    assert 'href="/blogs/conseils"' in f


@controle("liens : les 3 cartes de l'accueil repondent 200")
def _liens():
    for u in _accueil_cartes():
        s = statut(u)
        assert s == 200, f"{u} : {s}"


@controle("copy : zero cadratin dans les fichiers du lot")
def _cadratins():
    fautifs = [f for f in FICHIERS_COPY
               if (RACINE / f).exists() and "—" in (RACINE / f).read_text(encoding="utf-8")]
    assert not fautifs, fautifs


def main():
    global THEME
    if "--theme" in sys.argv:
        THEME = sys.argv[sys.argv.index("--theme") + 1]
        with ouvre.open(f"{BASE}/?preview_theme_id={THEME}", timeout=60) as r:   # pose le cookie
            r.read()
    echecs = 0
    for nom, f in CONTROLES:
        try:
            f()
            print(f"PASS  {nom}")
        except AssertionError as e:
            echecs += 1
            print(f"FAIL  {nom}\n      {e}")
        except Exception as e:  # reseau, parse : on le voit, on ne le cache pas
            echecs += 1
            print(f"FAIL  {nom}\n      {type(e).__name__}: {e}")
    print(f"\n{len(CONTROLES) - echecs}/{len(CONTROLES)} controles passent")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
