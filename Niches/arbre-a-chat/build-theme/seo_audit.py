#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditeur SEO live du store Chateliers.

Sert de test a toutes les taches de la passe 7a. Interface figee dans
`Niches/arbre-a-chat/SEO — Plan d'implementation (2026-08-30).md`.

    python3 seo_audit.py --check {h1|meta|schema|schema-prix|maillage|profondeur|all}
                         [--inbound] [--url URL] [--baseline f.json] [--compare f.json]

Code retour non nul des qu'un critere echoue.
"""
import argparse, html, json, re, sys, urllib.error, urllib.request

BASE = "https://chateliers.com"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122 Safari/537.36"}

# Seuils, tous issus du cerveau 01 (Mots_Cles_SEO_GEO SS 5 bis et 6).
TITLE_MIN, TITLE_MAX = 50, 60
META_MIN, META_MAX = 150, 160
LIENS_MIN_FICHE = 2          # dont au moins 1 vers un produit
PROFONDEUR_MAX = 3           # clics depuis l'accueil

ANCRES_GENERIQUES = {"", "ici", "en savoir plus", "voir", "cliquez ici",
                     "decouvrir", "découvrir", "→", "->", "lire la suite"}

# Le sitemap Shopify liste des ressources qui ne sont pas des pages HTML :
# agents.md (decouverte agentique) et les flux .atom. Elles n'ont ni H1 ni title.
EXCLUS = re.compile(r"^%s/(agents\.md|.*\.atom)$" % re.escape(BASE))

# Pages de service et pages legales : elles doivent exister, etre completes et
# indexables, mais elles ne visent aucun mot-cle. Leur imposer un title de
# 50-60 caracteres produirait du remplissage, pas du SEO.
HORS_CIBLE = {"/pages/mentions-legales", "/pages/cgv", "/pages/cgu",
              "/pages/confidentialite", "/pages/informations-legales",
              "/pages/contact", "/pages/suivi-de-commande",
              "/pages/livraison", "/pages/retours",
              # Page de marque : elle sert le signal d'entite, pas une requete.
              # Lui coller un mot-cle rendrait le recit faux.
              "/pages/notre-histoire",
              "/collections/frontpage", "/blogs/actualites",
              "/pages/plan-du-site"}

# Sous ce nombre de H2, on n'exige aucun mot-cle : reclamer une requete dans
# l'unique sous-titre d'une page courte, c'est du bourrage, et le cerveau 01
# l'interdit explicitement (anti-pattern 1).
H2_MINIMUM_POUR_EXIGER = 3


def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as f:
            return f.read().decode("utf-8", "ignore"), f.status
    except urllib.error.HTTPError as e:
        return "", e.code
    except Exception:
        return "", 0


def sitemap_urls():
    """Inventaire reel, lu depuis le sitemap Shopify."""
    idx, _ = get(f"{BASE}/sitemap.xml")
    out = []
    for child in re.findall(r"<loc>([^<]*sitemap_[^<]*)</loc>", idx):
        body, _ = get(child.replace("&amp;", "&"))
        for u in re.findall(r"<loc>([^<]+)</loc>", body):
            if "cdn.shopify" not in u and u.startswith(BASE) and not EXCLUS.match(u):
                out.append(u)
    return sorted(set(out))


def main_block(doc):
    m = re.search(r'<main[^>]*id="MainContent".*?</main>', re.sub(r"\s+", " ", doc), re.S)
    return m.group(0) if m else ""


def parse(url):
    doc, status = get(url)          # jamais `html` : le module est importe sous ce nom
    flat = re.sub(r"\s+", " ", doc)
    main = main_block(doc)
    title = re.search(r"<title>\s*(.*?)\s*</title>", flat)
    desc = re.search(r'<meta name="description" content="(.*?)"', flat)
    canon = re.search(r'<link rel="canonical" href="(.*?)"', flat)
    # Le HTML echappe les entites : « – » s'ecrit « &ndash; », 7 caracteres
    # pour 1. Mesurer le brut surestime chaque title d'une demi-douzaine de
    # caracteres et fabrique de faux depassements.
    dec = lambda m: html.unescape(m.group(1)) if m else None

    lds, ldtypes = [], []
    for blob in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', flat, re.S):
        lds.append(blob)
        try:
            ldtypes += re.findall(r'"@type"\s*:\s*"([A-Za-z]+)"', blob)
        except Exception:
            pass

    anchors = re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', main, re.S)
    liens = [(h, re.sub(r"<[^>]+>", "", t).strip()) for h, t in anchors if h.startswith("/")]

    return {
        "url": url,
        "status": status,
        "title": dec(title),
        "meta": dec(desc),
        "canonical": canon.group(1) if canon else None,
        "h1": len(re.findall(r"<h1[ >]", flat)),
        "h1_texte": (lambda m: html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else "")(
            re.search(r"<h1[^>]*>(.*?)</h1>", main, re.S)),
        "h2_textes": [html.unescape(re.sub(r"<[^>]+>", "", t)).strip()
                      for t in re.findall(r"<h2[^>]*>(.*?)</h2>", main, re.S)],
        "h2_main": len(re.findall(r"<h2[ >]", main)),
        "h3_main": len(re.findall(r"<h3[ >]", main)),
        "ld_blocs": len(lds),
        "ld_types": sorted(set(ldtypes)),
        "ld_raw": lds,
        "liens": liens,
        # La profondeur de crawl se mesure sur TOUS les liens de la page : le
        # pied de page en fait partie. Le maillage editorial, lui, ne compte
        # que <main>, d'ou les deux listes.
        "liens_page": sorted({h.split("?")[0] for h in re.findall(r'href="(/[^"]+)"', flat)}),
        "liens_produit": [l for l in liens if l[0].startswith("/products/")],
        "liens_collection": [l for l in liens if l[0].startswith("/collections/")],
        "ancres_generiques": [t for _, t in liens if t.lower() in ANCRES_GENERIQUES],
        "prix_affiche": sorted(set(re.findall(r"(\d{1,4},\d{2})\s*&nbsp;?€", main))),
    }


# --------------------------------------------------------------------------- checks

# Requetes de `SEO — Carte mots-cles.md`, graphie sans accents, minuscules.
# Un Hn de page commerciale doit en porter au moins une : sans ca, il occupe
# la zone la plus lourde de la page (§ 5 bis) avec du vocabulaire de marque
# que personne ne tape.
REQUETES = ["arbre a chat", "arbres a chat", "griffoir", "herbe a chat",
            "maine coon", "poteau", "sisal", "parcours mural", "hamac",
            "piece detachee", "pieces detachees"]


def sans_accents(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t.lower())
                   if unicodedata.category(c) != "Mn")


def porte_une_requete(texte):
    n = sans_accents(texte)
    return any(r in n for r in REQUETES)


def check_hn_motscles(pages, fails):
    """Le H1 et au moins un H2 doivent porter une requete, hors pages de service."""
    for p in pages:
        chemin = p["url"].replace(BASE, "") or "/"
        if chemin in HORS_CIBLE:
            continue
        if p["h1_texte"] and not porte_une_requete(p["h1_texte"]):
            fails.append(f"MOTCLE {chemin} : le H1 ne porte aucune requete -> {p['h1_texte'][:60]!r}")
        h2 = [t for t in p["h2_textes"] if porte_une_requete(t)]
        if len(p["h2_textes"]) >= H2_MINIMUM_POUR_EXIGER and not h2:
            fails.append(f"MOTCLE {chemin} : aucun des {len(p['h2_textes'])} H2 ne porte de requete")


def check_page_servie(pages, fails):
    """Refuse de juger une page qu'on n'a pas lue : 429, 404, ou title vide.

    Sous throttle, `get()` rend ("", code) et tous les compteurs tombent a zero ;
    les autres controles sautent alors la page au lieu de la signaler.
    """
    for p in pages:
        chemin = p["url"].replace(BASE, "") or "/"
        if p["status"] != 200:
            fails.append(f"SERVIE {chemin} : HTTP {p['status']}, page non lue, aucun verdict possible")
        elif not p["title"]:
            fails.append(f"SERVIE {chemin} : title vide, page probablement servie vide")


def check_h1(pages, fails):
    for p in pages:
        if p["h1"] != 1:
            fails.append(f"H1  {p['url']} : {p['h1']} balise(s) h1, attendu exactement 1")
        elif p["h2_main"] == 0 and p["h3_main"] == 0:
            fails.append(f"Hn  {p['url']} : aucun h2 ni h3 dans <main>")


def check_meta(pages, fails):
    for p in pages:
        if p["url"].replace(BASE, "") in HORS_CIBLE:
            continue
        t, m = p["title"], p["meta"]
        if not t:
            fails.append(f"TITLE {p['url']} : absent")
        elif not (TITLE_MIN <= len(t) <= TITLE_MAX):
            fails.append(f"TITLE {p['url']} : {len(t)} car, hors bornes {TITLE_MIN}-{TITLE_MAX} -> {t!r}")
        if not m:
            fails.append(f"META  {p['url']} : absente")
        elif not (META_MIN <= len(m) <= META_MAX):
            fails.append(f"META  {p['url']} : {len(m)} car, hors bornes {META_MIN}-{META_MAX}")
        if not p["canonical"]:
            fails.append(f"CANON {p['url']} : absente")


ATTENDU = {"/products/": {"Product", "Offer", "BreadcrumbList"},
           "/collections/": {"ItemList", "BreadcrumbList"},
           "/blogs/": {"Article", "BreadcrumbList"}}


def est_index_de_blog(url):
    """/blogs/<blog> est un index, /blogs/<blog>/<article> est un article.

    Un index n'a pas a porter Article : lui reclamer le type de ses enfants
    fabrique un faux echec.
    """
    reste = url.replace(BASE, "").strip("/")
    return reste.startswith("blogs/") and reste.count("/") == 1


def check_schema(pages, fails):
    for p in pages:
        for blob in p["ld_raw"]:
            try:
                json.loads(blob)
            except Exception as e:
                fails.append(f"LD    {p['url']} : JSON invalide ({e})")
        types = set(p["ld_types"])
        if {"AggregateRating", "Review"} & types:
            fails.append(f"GATE  {p['url']} : AggregateRating/Review present sans avis reels affiches")
        if p["url"].rstrip("/") == BASE:
            manquants = {"Organization"} - types
        else:
            manquants = set()
            if not est_index_de_blog(p["url"]):
                for frag, need in ATTENDU.items():
                    if frag in p["url"]:
                        manquants = need - types
        if manquants:
            fails.append(f"LD    {p['url']} : types manquants {sorted(manquants)} (presents : {sorted(types)})")


def check_schema_prix(pages, fails):
    for p in pages:
        if "/products/" not in p["url"]:
            continue
        prix_ld = set()
        for blob in p["ld_raw"]:
            prix_ld |= set(re.findall(r'"price"\s*:\s*"?([0-9]+(?:\.[0-9]{1,2})?)"?', blob))
        if not prix_ld:
            fails.append(f"PRIX  {p['url']} : aucun price dans le JSON-LD")
            continue
        affiches = {x.replace(",", ".") for x in p["prix_affiche"]}
        normalises = {f"{float(x):.2f}" for x in prix_ld}
        if affiches and not (normalises & {f"{float(a):.2f}" for a in affiches}):
            fails.append(f"PRIX  {p['url']} : LD {sorted(normalises)} absent de l'affichage {sorted(affiches)}")


def check_maillage(pages, fails, inbound=False):
    for p in pages:
        if "/products/" not in p["url"]:
            continue
        if len(p["liens_produit"]) < 1:
            fails.append(f"LIEN  {p['url']} : 0 lien vers un produit, la regle en exige 1 (produit suivant)")
        if len(p["liens_produit"]) + len(p["liens_collection"]) < LIENS_MIN_FICHE:
            fails.append(f"LIEN  {p['url']} : {len(p['liens_produit']) + len(p['liens_collection'])} liens "
                         f"contextuels, minimum {LIENS_MIN_FICHE}")
        if p["ancres_generiques"]:
            fails.append(f"ANCRE {p['url']} : {len(p['ancres_generiques'])} ancre(s) non descriptive(s)")
    if inbound:
        recus = {}
        for p in pages:
            for href, _ in p["liens"]:
                recus[href.split("?")[0]] = recus.get(href.split("?")[0], 0) + 1
        for p in pages:
            path = p["url"].replace(BASE, "") or "/"
            if "/products/" in path and recus.get(path, 0) < 2:
                fails.append(f"RECU  {path} : {recus.get(path, 0)} lien recu, en emet {len(p['liens'])}")


def check_profondeur(pages, fails):
    """Largeur d'abord depuis l'accueil, sur les liens reellement rendus."""
    par_url = {p["url"]: p for p in pages}
    vus, front, prof = {BASE + "/"}, [BASE + "/"], 0
    while front and prof < PROFONDEUR_MAX:
        prof += 1
        suivant = []
        for u in front:
            p = par_url.get(u) or parse(u)
            for href in p["liens_page"]:
                cible = BASE + href
                if cible not in vus:
                    vus.add(cible)
                    suivant.append(cible)
        front = suivant
    for u in sitemap_urls():
        if u not in vus and u.rstrip("/") != BASE:
            fails.append(f"PROF  {u} : non atteinte en {PROFONDEUR_MAX} clics depuis l'accueil")


CHECKS = {"h1": check_h1, "motscles": check_hn_motscles, "meta": check_meta,
          "schema": check_schema, "schema-prix": check_schema_prix,
          "profondeur": check_profondeur}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", required=True,
                    choices=["h1", "motscles", "meta", "schema", "schema-prix",
                             "maillage", "profondeur", "all"])
    ap.add_argument("--inbound", action="store_true")
    ap.add_argument("--url")
    ap.add_argument("--baseline")
    ap.add_argument("--compare")
    a = ap.parse_args()

    urls = [a.url] if a.url else sitemap_urls()
    if not urls:
        print("Aucune URL : sitemap illisible."); return 2
    pages = [parse(u) for u in urls]

    print(f"{len(pages)} URL auditees\n")
    print(f"{'PAGE':52} {'H1':>3} {'H2':>3} {'LD':>3} {'title':>6} {'meta':>5} {'prod':>5}")
    for p in pages:
        print(f"{p['url'].replace(BASE, '') or '/':52} {p['h1']:>3} {p['h2_main']:>3} "
              f"{p['ld_blocs']:>3} {len(p['title'] or ''):>6} {len(p['meta'] or ''):>5} "
              f"{len(p['liens_produit']):>5}")

    fails = []
    check_page_servie(pages, fails)
    todo = list(CHECKS) if a.check == "all" else ([a.check] if a.check != "maillage" else [])
    for name in todo:
        if name == "profondeur" and a.url:
            continue
        CHECKS[name](pages, fails)
    if a.check in ("maillage", "all"):
        check_maillage(pages, fails, inbound=a.inbound or a.check == "all")

    if a.baseline:
        snap = {p["url"]: {k: v for k, v in p.items() if k not in ("ld_raw", "liens")} for p in pages}
        json.dump(snap, open(a.baseline, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"\nligne de base ecrite : {a.baseline}")

    if a.compare:
        old = json.load(open(a.compare, encoding="utf-8"))
        print(f"\n=== evolution depuis {a.compare} ===")
        for p in pages:
            o = old.get(p["url"])
            if not o:
                print(f"  NOUVELLE  {p['url']}"); continue
            for k in ("h1", "h2_main", "ld_blocs"):
                if o.get(k) != p[k]:
                    print(f"  {k:9} {p['url'].replace(BASE, '') or '/':46} {o.get(k)} -> {p[k]}")

    print(f"\n=== {len(fails)} echec(s) ===")
    for f in fails:
        print("  " + f)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
