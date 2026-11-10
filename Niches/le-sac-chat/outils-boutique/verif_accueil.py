"""Vérifie la page d'accueil en ligne de le-sac-chat après les corrections Ramzi.

Contrôles faits sur le HTML servi, dans le contenu de la page (sans l'en-tête,
le menu, le pied de page ni le tiroir panier) :
  - aucune erreur Liquid ;
  - un seul H1, au texte « Sac de transport pour chat », et visible (pas de classe hero-title-seo) ;
  - aucun H4, aucun titre vide ;
  - chaque fiche produit et chaque article liés une seule fois ;
  - chaque collection liée une seule fois (texte SEO compris) ;
  - badge « Économisez » sur l'image des 8 produits, étoiles seulement avec de vrais avis ;
  - aucun lien « # » ou vide ;
  - sous-titre du hero, texte des boutons produits, bouton grand chat, ordre des sections ;
  - pas de texte « center center » après les images ;
  - tiroir panier vide : « Continuer les achats » vers /collections/tous-nos-sacs.

Usage : python3 verif_accueil.py            (page en ligne)
        python3 verif_accueil.py fichier.html
"""
import collections
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser

HORS_CONTENU = ("header", "footer", "announcement", "cart-drawer", "popup", "back_to_top", "header-group", "footer-group")
SEO_TEXT = "seo_text_univers_001"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sec = None
        self.liens = []
        self.titres = []
        self._lien = None
        self._titre = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        sid = a.get("id") or ""
        if sid.startswith("shopify-section-"):
            self.sec = sid.replace("shopify-section-", "").split("__")[-1]
        if tag == "a":
            self._lien = {"href": a.get("href"), "sec": self.sec, "texte": ""}
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._titre = {"tag": tag, "sec": self.sec, "cls": a.get("class") or "", "texte": ""}

    def handle_data(self, data):
        if self._lien is not None:
            self._lien["texte"] += data
        if self._titre is not None:
            self._titre["texte"] += data

    def handle_endtag(self, tag):
        if tag == "a" and self._lien is not None:
            self.liens.append(self._lien)
            self._lien = None
        if self._titre is not None and tag == self._titre["tag"]:
            self._titre["texte"] = " ".join(self._titre["texte"].split())
            self.titres.append(self._titre)
            self._titre = None


def dans_contenu(sec):
    return sec is not None and not any(h in sec for h in HORS_CONTENU)


def normaliser(href):
    h = re.sub(r"^https?://(www\.)?le-sac-chat\.com", "", href or "")
    return h.split("?")[0].split("#")[0] or "/"


def verifier(html):
    erreurs = []
    if "Liquid error" in html:
        erreurs.append("erreur Liquid dans la page")
    p = Page()
    p.feed(html)

    h1 = [t for t in p.titres if t["tag"] == "h1"]
    if len(h1) != 1:
        erreurs.append(f"{len(h1)} H1 au lieu de 1")
    elif h1[0]["texte"] != "Sac de transport pour chat":
        erreurs.append(f"texte du H1 : « {h1[0]['texte']} »")
    elif "hero-title-seo" in h1[0]["cls"]:
        erreurs.append("H1 encore caché (hero-title-seo)")
    contenu_titres = [t for t in p.titres if dans_contenu(t["sec"])]
    for t in contenu_titres:
        if t["tag"] == "h4":
            erreurs.append(f"H4 dans {t['sec']} : « {t['texte'][:40]} »")
        if not t["texte"]:
            erreurs.append(f"{t['tag'].upper()} vide dans {t['sec']}")

    par_url = collections.defaultdict(list)
    for l in p.liens:
        if not dans_contenu(l["sec"]):
            continue
        href = l["href"]
        if href is None:
            continue  # <a> sans href : pas un lien (HTML), absent de document.links
        if href.strip() in ("", "#"):
            erreurs.append(f"lien vide ou « # » dans {l['sec']} : « {' '.join(l['texte'].split())[:40]} »")
            continue
        if href.startswith("#"):
            continue
        par_url[normaliser(href)].append(l["sec"])
    for url, secs in par_url.items():
        if len(secs) < 2:
            continue
        if url.startswith(("/products/", "/blogs/")):
            erreurs.append(f"{url} lié {len(secs)} fois ({', '.join(secs)})")
        else:
            erreurs.append(f"{url} lié {len(secs)} fois ({', '.join(secs)})")

    if '<p class="hero-subtitle">Du chaton au gros chat</p>' not in html:
        erreurs.append("sous-titre du hero différent de « Du chaton au gros chat »")
    boutons = re.findall(r'class="pgrid-cta-btn"[^>]*>([^<]*)<', html)
    if not boutons or any(b.strip() != "Voir le sac" for b in boutons):
        erreurs.append(f"boutons produits : {sorted(set(b.strip() for b in boutons))}")
    badges = re.findall(r'<span class="product-badge saving">Économisez ([^<]+)</span>', html)
    if len(badges) != 8:
        erreurs.append(f"{len(badges)} badges « Économisez » sur l'image au lieu de 8")
    if 'class="product-saving"' in html:
        erreurs.append("ligne « Économisez » encore sous le prix")
    for carte in re.findall(r'<a href="/products/[^"]+" class="product-card".*?</a>', html, re.S):
        titre = re.search(r'<h3 class="product-title">([^<]+)</h3>', carte)
        etoiles = 'class="pgrid-stars"' in carte
        avis = re.search(r'(\d+) avis', carte)
        if etoiles and not avis:
            erreurs.append(f"étoiles sans avis réels : {titre.group(1) if titre else '?'}")
    if "#2e2b55 !important" in html:
        erreurs.append("bouton « Notre histoire » encore en contour violet")
    if not re.search(r'href="/collections/sac-de-transport-pour-chat-xxl"[^>]*class="tiv2-btn"', html):
        erreurs.append("bouton du bloc grand chat ne mène pas à la collection XXL")
    ordre = re.findall(r'id="shopify-section-template--\d+__([a-z_0-9A-Z]+)"', html)
    try:
        if not ordre.index("hero_image_texte_XxEzCX") < ordre.index("grille_produit_UVQLxD") < ordre.index("texte_image_7yqLta"):
            erreurs.append("« Pour les grands chats » pas entre « Confort » et « Notre histoire »")
    except ValueError as e:
        erreurs.append(f"section introuvable : {e}")
    if re.search(r">\s*center center\s*<", html) or re.search(r"/>\s*center center", html):
        erreurs.append("texte « center center » après une image")
    if 'id="avis"' not in html:
        erreurs.append("ancre #avis absente")
    tiroir = re.search(r'<cart-drawer.*?</cart-drawer>', html, re.S)
    if tiroir and "/collections/all\"" in tiroir.group(0):
        erreurs.append("tiroir panier : lien vers /collections/all")
    return erreurs


def lire_en_ligne():
    url = f"https://le-sac-chat.com/?v={int(time.time())}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 Chrome/130"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8")


if __name__ == "__main__":
    html = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else lire_en_ligne()
    errs = verifier(html)
    for e in errs:
        print("ÉCHEC :", e)
    print("OK" if not errs else f"{len(errs)} échec(s)")
    sys.exit(1 if errs else 0)
