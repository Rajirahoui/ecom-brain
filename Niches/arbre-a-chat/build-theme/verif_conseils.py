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
import urllib.parse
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
                 "snippets/ch-conseils-cartes.liquid", "snippets/ch-encart-produit.liquid",
                 "snippets/ch-resume-ia.liquid", "snippets/ch-auteur.liquid", "assets/chatelier.css",
                 "templates/article.json", "templates/blog.json"]

jar = http.cookiejar.CookieJar()
ouvre = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
ouvre.addheaders = [("User-Agent", "Mozilla/5.0 (verif Chateliers)")]
THEME = None
TEST = None                 # --test <handle> : article de test, pour la carte produit
REF = "/blogs/conseils/chat-griffe-canape"   # article publie, sert aux controles de theme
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
    """Les articles publies du blog conseils. Un article de test pose ailleurs
    (blog actualites) ne doit pas faire echouer les controles de la rubrique."""
    q = ("{ articles(first: 50, sortKey: PUBLISHED_AT, reverse: true) "
         "{ nodes { handle isPublished blog { handle } } } }")
    return [f"/blogs/{a['blog']['handle']}/{a['handle']}"
            for a in gql(q)["data"]["articles"]["nodes"]
            if a["isPublished"] and a["blog"]["handle"] == "conseils"]


class NonApplicable(Exception):
    """Controle qui n'a pas de cible dans ce run : ni PASS ni FAIL."""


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


@controle("article : auteur en Person dans le JSON-LD, plus l'Organization")
def _schema_auteur():
    h = page(TEST or REF)
    m = re.search(r'"@type":\s*"Article".*?\}\s*</script>', h, re.S)
    assert m, "JSON-LD Article absent"
    bloc = m.group(0)
    a = re.search(r'"author":\s*\{[^}]*\}', bloc)
    assert a, "champ author absent"
    assert '"Person"' in a.group(0), f"author pas en Person : {a.group(0)[:90]}"
    assert "Raji" in a.group(0), f"author sans le nom de l'auteur : {a.group(0)[:90]}"


@controle("article : temps de lecture affiche dans la ligne meta")
def _temps_lecture():
    h = page(TEST or REF)
    m = re.search(r'class="ch-art-meta".*?</div>', h, re.S)
    assert m, "ligne meta absente"
    assert re.search(r"\d+ min de lecture", m.group(0)), "temps de lecture absent de la ligne meta"


@controle("article : barre de progression de lecture")
def _progression():
    h = page(TEST or REF)
    assert 'class="ch-progress"' in h, "barre de progression absente"
    assert 'ch-progress-bar' in h, "remplissage de la barre absent"


@controle("article : quatre boutons de resume IA, prompt vers la bonne URL")
def _resume_ia():
    h = page(TEST or REF)
    m = re.search(r'class="ch-ia".*?</div>\s*</div>', h, re.S)
    assert m, "bloc de resume IA absent"
    bloc = m.group(0)
    for hote in ("chatgpt.com", "claude.ai", "perplexity.ai", "x.com/i/grok"):
        assert hote in bloc, f"lien {hote} absent"
    cible = urllib.parse.quote((TEST or REF), safe="")
    assert cible in bloc or (TEST or REF).lstrip("/") in urllib.parse.unquote(bloc), "le prompt ne cite pas l'URL de l'article"


@controle("article : encadre auteur avec monogramme, titre et bio")
def _encadre_auteur():
    h = page(TEST or REF)
    m = re.search(r'class="ch-auteur".*?</div>\s*</div>\s*</div>', h, re.S)
    assert m, "encadre auteur absent"
    bloc = m.group(0)
    assert "Raji R." in bloc, "nom absent"
    assert "ch-auteur-mono" in bloc, "monogramme absent"
    assert "Fondateur" in bloc, "titre ou bio absents"


@controle("article : capture d'e-mail en fin d'article, sans popup")
def _capture():
    h = page(TEST or REF)
    m = re.search(r'class="ch-capture".*?</form>', h, re.S)
    assert m, "bloc de capture absent"
    bloc = m.group(0)
    assert 'name="contact[email]"' in bloc, "champ e-mail absent"
    assert 'value="newsletter"' in bloc, "tag newsletter absent"
    assert not re.search(r"position:\s*fixed", bloc), "la capture est en position fixe : pas de popup"


@controle("article : carte produit rendue avec le prix de l'objet product (--test requis)")
def _carte_produit():
    if not TEST:
        raise NonApplicable("aucun article de test : relancer avec --test <handle>")
    h = page(TEST)
    m = re.search(r'class="ch-encart-prod".*?</a>\s*</div>\s*</div>', h, re.S)
    assert m, "carte produit absente"
    bloc = m.group(0)
    assert re.search(r"\d+[,.]\d\d\s?€", bloc), "prix absent de la carte"
    assert "[[PRODUIT]]" not in h, "le marqueur est servi tel quel"
    assert bloc.count('href="/products/') == 1, f"{bloc.count('href=\"/products/')} liens produit dans la carte, 1 attendu (toute la carte est le lien)"


@controle("copy : zero cadratin dans les fichiers du lot")
def _cadratins():
    fautifs = [f for f in FICHIERS_COPY
               if (RACINE / f).exists() and "—" in (RACINE / f).read_text(encoding="utf-8")]
    assert not fautifs, fautifs


def main():
    global THEME, TEST
    if "--test" in sys.argv:
        v = sys.argv[sys.argv.index("--test") + 1]
        TEST = v if v.startswith("/") else "/blogs/conseils/" + v
    if "--theme" in sys.argv:
        THEME = sys.argv[sys.argv.index("--theme") + 1]
        with ouvre.open(f"{BASE}/?preview_theme_id={THEME}", timeout=60) as r:   # pose le cookie
            r.read()
    echecs, sautes = 0, 0
    for nom, f in CONTROLES:
        try:
            f()
            print(f"PASS  {nom}")
        except NonApplicable as e:
            sautes += 1
            print(f"SKIP  {nom}\n      {e}")
        except AssertionError as e:
            echecs += 1
            print(f"FAIL  {nom}\n      {e}")
        except Exception as e:  # reseau, parse : on le voit, on ne le cache pas
            echecs += 1
            print(f"FAIL  {nom}\n      {type(e).__name__}: {e}")
    total = len(CONTROLES) - sautes
    print(f"\n{total - echecs}/{total} controles passent" + (f", {sautes} sans cible" if sautes else ""))
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
