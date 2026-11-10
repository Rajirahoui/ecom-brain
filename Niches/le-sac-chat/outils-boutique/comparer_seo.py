"""Compare la signature SEO de pages entre le thème en ligne et un thème en aperçu.

Pour chaque page : titre, meta description, canonical, robots, hreflang, titres H1-H6 (balise + texte),
liens (href normalisé, avec leur nombre), données structurées JSON-LD, images (fichier + alt)
et texte visible. Le nettoyage du code ne doit rien changer à tout ça.

Usage :
    python3 comparer_seo.py <id_theme_apercu>               # toutes les pages de PAGES
    python3 comparer_seo.py <id_theme_apercu> /collections/x  # une page
Code de sortie 1 si une page diffère.
"""
import collections
import json
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser

BASE = "https://le-sac-chat.com"
PAGES = [
    "/", "/collections/sac-transport-chat-extensible", "/collections/sac-a-dos-pour-chat",
    "/collections/tous-nos-sacs", "/collections/sac-de-transport-pour-chat-xxl",
    "/products/sac-de-transport-zippe-pour-chaton", "/products/sac-a-dos-pliable-ventile-pour-chat",
    "/products/sac-de-transport-cabine-extensible-pour-chat",
    "/blogs/actualites", "/blogs/actualites/comment-choisir-un-sac-de-transport-pour-chat",
    "/pages/notre-histoire", "/pages/contact", "/search?q=sac", "/cart", "/page-qui-nexiste-pas",
]
IGNORER_TEXTE = re.compile(r"preview|aperçu|theme_id", re.I)


class Sig(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titres, self.liens, self.images, self.jsonld, self.texte = [], collections.Counter(), [], [], []
        self.meta, self._t, self._skip, self._ld, self._title = {}, None, 0, None, None

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ("script", "style", "noscript", "template", "svg"):
            self._skip += 1
            if tag == "script" and a.get("type") == "application/ld+json":
                self._ld = ""
        if tag == "title":
            self._title = ""
        if tag == "meta" and (a.get("name") or a.get("property")):
            k = (a.get("name") or a.get("property")).lower()
            if k in ("description", "robots", "og:title", "og:description", "og:url", "og:type", "twitter:title", "twitter:description"):
                self.meta[k] = (a.get("content") or "").strip()
        if tag == "link" and a.get("rel") in ("canonical", "alternate") and a.get("href"):
            self.meta["link:" + a["rel"] + (":" + a.get("hreflang", "") if a.get("hreflang") else "")] = re.sub(r"[?&]preview_theme_id=\d+", "", a["href"])
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._t = [tag, ""]
        if tag == "a" and a.get("href") is not None:
            h = re.sub(r"^https?://(www\.)?le-sac-chat\.com", "", a["href"])
            h = re.sub(r"[?&](preview_theme_id|_pos|_sid|_ss|_psq|_v)=[^&#]*", "", h)
            h = re.sub(r"template--\d+__", "template--N__", h)  # identifiant de section propre à chaque thème
            self.liens[h] += 1
        if tag == "img":
            src = (a.get("src") or a.get("data-src") or "").split("?")[0].split("/")[-1]
            self.images.append((src, (a.get("alt") or "").strip()))

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "template", "svg") and self._skip:
            self._skip -= 1
            if tag == "script" and self._ld is not None:
                try:
                    self.jsonld.append(json.dumps(json.loads(self._ld), sort_keys=True, ensure_ascii=False))
                except ValueError:
                    self.jsonld.append("JSON invalide")
                self._ld = None
        if tag == "title" and self._title is not None:
            self.meta["title"] = " ".join(self._title.split())
            self._title = None
        if self._t and tag == self._t[0]:
            self.titres.append((self._t[0], " ".join(self._t[1].split())))
            self._t = None

    def handle_data(self, d):
        if self._ld is not None:
            self._ld += d
        if self._title is not None:
            self._title += d
        if self._skip:
            return
        if self._t:
            self._t[1] += d
        t = " ".join(d.split())
        if t and not IGNORER_TEXTE.search(t):
            self.texte.append(t)


def lire(chemin, theme=None):
    """L'aperçu d'un thème passe par une redirection qui pose un cookie : il faut garder les cookies,
    sinon Shopify sert le thème en ligne. On vérifie ensuite l'id du thème servi."""
    import http.cookiejar
    sep = "&" if "?" in chemin else "?"
    url = BASE + chemin + sep + (f"preview_theme_id={theme}&pb=0&" if theme else "") + f"_v={int(time.time())}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 Chrome/130", "Accept-Language": "fr-FR"})
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    for essai in range(4):
        try:
            with opener.open(req, timeout=60) as r:
                html = r.read().decode("utf-8", "replace")
                verifier_theme(html, theme, chemin)
                return html
        except urllib.error.HTTPError as e:
            if e.code == 404:
                html = e.read().decode("utf-8", "replace")
                verifier_theme(html, theme, chemin)
                return html
            if e.code in (429, 502, 503) and essai < 3:
                time.sleep(5 + essai * 5)
                continue
            raise


def verifier_theme(html, theme, chemin):
    m = re.search(r'Shopify\.theme = \{"name":"[^"]*","id":(\d+)', html)
    servi = m.group(1) if m else None
    if theme and servi != str(theme):
        raise SystemExit(f"{chemin} : l'aperçu sert le thème {servi}, pas {theme}")
    if not theme and servi == str(THEME_APERCU.get("id")):
        raise SystemExit(f"{chemin} : la version « en ligne » sert le thème d'aperçu")


THEME_APERCU = {}


def signature(html):
    s = Sig()
    s.feed(html)
    return {"meta": s.meta, "titres": s.titres, "liens": dict(s.liens), "images": s.images,
            "jsonld": sorted(s.jsonld), "texte": s.texte}


def comparer(chemin, theme):
    a, b = signature(lire(chemin)), signature(lire(chemin, theme))
    diffs = []
    for k in ("meta", "titres", "liens", "images", "jsonld", "texte"):
        if a[k] != b[k]:
            if k == "texte":
                import difflib
                d = [l for l in difflib.unified_diff(a[k], b[k], lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
                diffs.append(f"texte : {d[:6]}")
            elif isinstance(a[k], dict):
                ks = sorted(set(a[k]) | set(b[k]))
                diffs.append(f"{k} : " + "; ".join(f"{x}: {a[k].get(x)} → {b[k].get(x)}" for x in ks if a[k].get(x) != b[k].get(x))[:600])
            else:
                diffs.append(f"{k} : en ligne {len(a[k])}, aperçu {len(b[k])} ; " + str([x for x in a[k] if x not in b[k]][:4]) + " / " + str([x for x in b[k] if x not in a[k]][:4]))
    return diffs


if __name__ == "__main__":
    theme = sys.argv[1]
    THEME_APERCU["id"] = theme
    pages = sys.argv[2:] or PAGES
    ko = 0
    for p in pages:
        d = comparer(p, theme)
        print(("IDENTIQUE " if not d else "DIFFÉRENT ") + p)
        for x in d:
            print("    " + x)
        ko += bool(d)
        time.sleep(1.5)
    print(f"{len(pages) - ko}/{len(pages)} pages identiques")
    sys.exit(1 if ko else 0)
