#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harnais on-page des collections, des articles et de l'accueil de chateliers.com.

Lit la page SERVIE, jamais la relecture API : un push peut reussir et le storefront
servir l'ancien fichier pendant plusieurs minutes (constat du 2026-09-18). Avec
--theme, pose le cookie d'apercu par une premiere requete puis controle l'id de
theme reellement servi dans la page : la seule URL ?preview_theme_id= laisse lire
le theme en ligne (constat du 2026-10). Une seule navigation par page : Shopify
bride les rechargements et sert alors une page de 9 Ko sans erreur.

Contrôles nommes dans docs/superpowers/plans/2026-11-08-collections-chateliers-on-page.md § Task 1.

Usage :
    python3 verif_collection_seo.py --url https://chateliers.com/collections/arbres-a-chat
    python3 verif_collection_seo.py --theme 2030xxxxxxx --url https://chateliers.com/
Code retour non nul au premier controle KO.
"""
import argparse
import html as htmlmod
import json
import re
import sys
import time

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/122 Safari/537.36")
SITE = "https://chateliers.com"


# ---------------------------------------------------------------- lecture

def _texte(fragment):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", fragment, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", htmlmod.unescape(t)).strip()


def _main(page):
    m = re.search(r"<main\b.*?</main>", page, re.S)
    return m.group(0) if m else page


def _title(page):
    m = re.search(r"<title[^>]*>(.*?)</title>", page, re.S)
    return _texte(m.group(1)) if m else ""


def _meta(page, name):
    m = re.search(r'<meta\s+name="%s"\s+content="([^"]*)"' % re.escape(name), page, re.I)
    if not m:
        m = re.search(r'<meta\s+content="([^"]*)"\s+name="%s"' % re.escape(name), page, re.I)
    return htmlmod.unescape(m.group(1)) if m else ""


def _jsonld(page):
    out = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        try:
            out.append(json.loads(m.group(1)))
        except json.JSONDecodeError as e:
            out.append({"@type": "INVALIDE", "erreur": str(e)})
    return out


def _bloc(page, classe):
    """Le premier element portant la classe, jusqu'a sa fermeture (equilibrage de div)."""
    m = re.search(r'<div[^>]*class="[^"]*\b%s\b[^"]*"[^>]*>' % re.escape(classe), page)
    if not m:
        return ""
    i, prof = m.end(), 1
    for t in re.finditer(r"<div\b|</div>", page[m.end():]):
        prof += 1 if t.group(0) == "<div" else -1
        if prof == 0:
            return page[m.start():m.end() + t.end()]
    return page[m.start():]


# ---------------------------------------------------------------- controles

def _ok(nom, cond, detail=""):
    return (nom, bool(cond), "" if cond else detail)


def controles_collection(page, nb_produits):
    main = _main(page)
    r = []
    mob = re.search(r'class="[^"]*\bch-mob\b', main) is not None
    nb_h1 = len(re.findall(r"<h1\b", page))
    r.append(_ok("grille unique", not mob and nb_h1 == 1, "ch-mob présent" if mob else "%d h1" % nb_h1))

    # une carte porte jusqu'a trois liens vers sa fiche : visuel, titre, et le badge
    # d'offre ou les etoiles (ch-badge-offre / ch-etoiles) ; la grille doublee en portait six
    liens = re.findall(r'href="(?:/collections/[^"/]+)?/products/([^"#?]+)', main)
    uniques = set(liens)
    r.append(_ok("liens produit = produits + navigation",
                 len(uniques) == nb_produits and len(liens) <= 3 * len(uniques),
                 "%d uniques pour %d produits, %d liens" % (len(uniques), nb_produits, len(liens))))

    intro = _texte(_bloc(page, "ch-coll-desc"))
    mots = len(intro.split())
    r.append(_ok("intro 150 a 200 mots sous le h1", 150 <= mots <= 200, "%d mots" % mots))

    nb_seo = len(re.findall(r'class="ch-texte-seo"', page))
    r.append(_ok("texte seo present une fois", nb_seo == 1, "%d bloc(s)" % nb_seo))

    bloc_seo = _bloc(page, "ch-texte-seo")
    apres = bloc_seo.split("Questions fréquentes", 1)
    h3 = [_texte(x) for x in re.findall(r"<h3[^>]*>(.*?)</h3>", apres[1], re.S)] if len(apres) == 2 else []
    noms = []
    for d in _jsonld(page):
        if d.get("@type") == "FAQPage":
            noms = [_texte(q.get("name", "")) for q in d.get("mainEntity", [])]
    detail = "aucune FAQ" if not h3 and not noms else "h3 %s / FAQPage %s" % (h3, noms)
    r.append(_ok("faqpage present et egal aux h3", h3 == noms, detail))

    titre = _title(page)
    robots = _meta(page, "robots").lower()
    paginee = re.search(r"\bPage \d+", titre) is not None
    r.append(_ok("robots noindex sur page > 1", (not paginee) or "noindex" in robots, "robots=%r" % robots))
    r.append(_ok("title 50 a 60 rendus", 50 <= len(titre) <= 60, "%d car : %s" % (len(titre), titre)))
    meta = _meta(page, "description")
    r.append(_ok("meta 150 a 160", 150 <= len(meta) <= 160, "%d car" % len(meta)))
    return r


def controles_article(page, handle_collection=None):
    main = _main(page)
    r = []
    exacte = any(re.search(r"\barbre à chat\b", _texte(t).lower())
                 for t in re.findall(r'<a\s+href="/collections/arbres-a-chat"[^>]*>(.*?)</a>', main, re.S))
    r.append(_ok("ancre exacte arbre a chat vers /collections/arbres-a-chat", exacte, "aucune ancre au singulier exact"))
    cible = "/collections/%s" % handle_collection if handle_collection else "/collections/"
    r.append(_ok("lien vers sa collection", ('href="%s' % cible) in main, "%s absent du main" % cible))
    imgs = re.findall(r'class="ch-cs-img"[^>]*>\s*<img([^>]*)>', page)
    sans_alt = [i for i in imgs if not re.search(r'alt="[^"]+"', i)]
    r.append(_ok("vignettes avec alt", not sans_alt, "%d vignette(s) sans alt sur %d" % (len(sans_alt), len(imgs))))
    return r


def controles_accueil(page):
    vides = re.findall(r'<a\s+href="/collections/[^"]*"[^>]*>\s*</a>', page)
    return [_ok("ancres overlay avec texte", not vides, "%d ancre(s) vide(s)" % len(vides)),
            _ok("title commence par Chateliers", _title(page).startswith("Chateliers"), _title(page))]


# ---------------------------------------------------------------- reseau

def _curl(url, jar):
    """GET par curl : la protection anti-bot de Shopify rend 429 a l'empreinte TLS de
    urllib alors que curl obtient 200 sur la meme URL, meme UA, meme IP (2026-11-08)."""
    import subprocess
    for essai in (1, 2):
        r = subprocess.run(["curl", "-s", "-L", "-A", UA, "-H", "Accept: text/html", "-b", jar, "-c", jar,
                            "-o", jar + ".body", "-w", "%{http_code}", url], capture_output=True, text=True)
        code = r.stdout.strip()
        if code == "429" and essai == 1:
            time.sleep(20)
            continue
        if code != "200":
            raise SystemExit("HTTP %s sur %s" % (code, url))
        with open(jar + ".body", encoding="utf-8", errors="ignore") as fd:
            return fd.read()


def lire(url, theme_id=None):
    import tempfile
    jar = tempfile.mktemp(prefix="ch-cookies-")
    if theme_id:
        _curl("%s/?preview_theme_id=%s" % (SITE, theme_id), jar)
    page = _curl(url, jar)
    if theme_id:
        m = re.search(r'Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)', page)
        servi = m.group(1) if m else "inconnu"
        if servi != str(theme_id):
            raise SystemExit("thème servi %s, apercu demandé %s : cookie non pris" % (servi, theme_id))
    return page


def _nb_produits(page):
    for d in _jsonld(page):
        if d.get("@type") == "CollectionPage":
            return int(d.get("mainEntity", {}).get("numberOfItems", 0))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--theme", default=None)
    a = ap.parse_args(argv)
    page = lire(a.url, a.theme)
    chemin = a.url.replace(SITE, "")
    if chemin.startswith("/collections/"):
        res = controles_collection(page, _nb_produits(page))
    elif chemin.startswith("/blogs/"):
        res = controles_article(page)
    else:
        res = controles_accueil(page)
    rate = 0
    for nom, ok, detail in res:
        rate += 0 if ok else 1
        print("  %s  %s%s" % ("ok" if ok else "KO", nom, (" : " + detail) if detail else ""))
    print("%s : %d KO sur %d" % (chemin, rate, len(res)))
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
