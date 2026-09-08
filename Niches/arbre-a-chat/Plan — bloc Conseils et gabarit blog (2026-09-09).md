---
type: plan
niche: "Arbre à chat"
created: 2026-09-09
statut: en cours
tags: [ecom, niche, plan, blog, accueil]
---

# Bloc Conseils et gabarit blog : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** l'accueil de chateliers.com montre les trois derniers guides du blog dans un bloc dynamique, toute page d'article est habillée par `ch-article` sans geste, et le lien « Lire le guide » mène quelque part.

**Architecture:** une carte de guide vit dans un snippet unique (`ch-carte-guide`) consommé par trois sections (accueil, index du blog, bas d'article). Ses styles vivent dans `assets/chatelier.css`, chargé par `layout/theme.liquid` sur toutes les pages. L'accueil est restructuré par un patcher versionné et testé (jamais à la main) pour intercaler le bloc entre « Ce qui fait la différence » et la newsletter, rendu une seule fois. Les templates par défaut `article.json` et `blog.json` montent nos sections : plus de suffixe à poser article par article.

**Tech Stack:** Liquid (thème Horizon, sections autoportées `ch-*`), Admin GraphQL API via `build-theme/shopify.py` (jeton `~/.shopify-ecombrain.env`), push par `build-theme/push_sections.py`, vérification par `curl`/`urllib` sur un thème d'aperçu puis sur le thème en ligne, captures par `_Scripts/cdp_headless.py`, tests `pytest`.

**Spec:** design validé par Raji le 2026-09-09 dans la session (GO, tout le lot, mobile en rangée à faire glisser). Maquette de référence : https://claude.ai/code/artifact/3294823b-90d1-4eef-9819-ceb541ce42dd . Constats d'analyse : « Lire le guide » est un `<span>` (desktop) et un `<div>` (mobile) dans `ch-accueil.liquid`, jamais un lien ; deux blocs consécutifs sur `#FDFBF7` (différence puis CONSEILS statique) ; 5 articles sur 6 sans `templateSuffix`, rendus par le `article.json` Horizon ; dates du gabarit article en anglais (`date: '%-d %B %Y'`) ; index du blog en liste texte ; footer qui pointe un seul article.

## Global Constraints

- Zéro tiret cadratin (—) dans tout fichier `.liquid`, `.json`, `.css` touché : `grep -c '—'` doit rendre 0.
- Voix : vouvoiement, concret, phrases courtes, aucun superlatif non chiffré. Aucun chiffre inventé : dates et temps de lecture sont calculés depuis l'objet `article`.
- Palette et polices existantes : `#FDFBF7` papier, `#F5EFE6` fond, `#EDE4D3` trame, `#2B1F14` sombre, `#B4532A` terra, `#5C4B3A` texte2, `#E2D7C3` bord ; Young Serif pour les titres, Figtree pour le reste.
- Un seul lien par carte de guide (toute la carte est le lien). Jamais deux liens vers la même cible dans un bloc.
- Images de carte en 16:9, `object-fit: cover`, recadrées au centre.
- Ordre de push : une section ou un snippet avant tout template qui le référence. Tout push d'abord sur le thème d'aperçu, jamais directement sur MAIN.
- Avant d'écrire une section, diff local ↔ live (une autre session peut avoir poussé). Les quatre fichiers étaient identiques au live le 2026-09-09 à 00:40.
- Aucun produit, aucune page, aucune redirection touchée par ce lot.
- Répertoire de travail : `Niches/arbre-a-chat/build-theme/`. Branche git courante : `fiche-produit-socle`.

---

### Task 1 : harnais de vérification (rouge d'abord)

**Files:**
- Create: `build-theme/verif_conseils.py`
- Create: `build-theme/apercu_theme.py`
- Move: `build-theme/chatelier.css` → `build-theme/assets/chatelier.css` (push_sections.py ne reconnaît que les dossiers `sections`, `snippets`, `layout`, `templates`, `assets`)

**Interfaces:**
- Produces: `python3 verif_conseils.py [--theme <id numerique>]` : exécute toutes les vérifications sur le site (aperçu si `--theme`, sinon le thème en ligne), imprime `PASS`/`FAIL` par contrôle, code retour 1 si un contrôle échoue.
- Produces: `python3 apercu_theme.py "<nom>"` : duplique le thème MAIN, attend la fin de la copie, imprime l'id numérique du thème d'aperçu sur la dernière ligne.

- [ ] **Step 1: déplacer la feuille de style dans `assets/`**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
mkdir -p assets && git mv chatelier.css assets/chatelier.css
python3 push_sections.py --dry-run assets/chatelier.css   # attendu : « assets/chatelier.css »
```

- [ ] **Step 2: écrire `apercu_theme.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cree un theme d'apercu par copie du theme en ligne et attend la fin de la copie.

themeDuplicate est asynchrone : pousser des fichiers pendant la copie les fait
ecraser en silence par la copie qui se termine. On attend donc `processing: false`.

Usage :
    python3 apercu_theme.py "Apercu conseils 2026-09-09"   -> id numerique en derniere ligne
"""
import sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

DUP = """mutation($id: ID!, $name: String) {
  themeDuplicate(id: $id, name: $name) {
    theme { id name role processing }
    userErrors { field message }
  }
}"""
ETAT = "query($id: ID!) { theme(id: $id) { id processing } }"


def main(nom):
    main_id = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")["data"]["themes"]["nodes"][0]
    print("source :", main_id["name"], main_id["id"])
    r = gql(DUP, {"id": main_id["id"], "name": nom})
    if "errors" in r:
        print("ERREUR GraphQL :", r["errors"])
        print("repli : reutiliser un theme UNPUBLISHED existant (publier_theme.py --liste) et y pousser TOUS les fichiers du lot plus assets/chatelier.css")
        return 2
    d = r["data"]["themeDuplicate"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    tid = d["theme"]["id"]
    for _ in range(60):
        if not gql(ETAT, {"id": tid})["data"]["theme"]["processing"]:
            break
        time.sleep(3)
    else:
        print("copie toujours en cours apres 180 s, on ne pousse rien dessus")
        return 1
    print("apercu pret :", d["theme"]["name"])
    print(tid.split("/")[-1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "Apercu conseils"))
```

- [ ] **Step 3: écrire `verif_conseils.py`** (les contrôles décrivent l'état attendu APRÈS le lot)

```python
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
import http.cookiejar, re, sys, urllib.request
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


def page(chemin):
    with ouvre.open(BASE + chemin, timeout=60) as r:
        html = r.read().decode("utf-8", "replace")
    if THEME:
        m = re.search(r'Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)', html)
        assert m and m.group(1) == THEME, f"apercu non applique sur {chemin} (theme rendu : {m and m.group(1)})"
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
    depth, i = 0, m.start()
    for t in re.finditer(r"<div\b|</div>", html[m.start():]):
        depth += 1 if t.group(0) == "<div" else -1
        if depth == 0:
            return html[m.start():m.start() + t.end()]
    return html[m.start():]


def articles():
    q = "{ articles(first: 50, sortKey: PUBLISHED_AT, reverse: true) { nodes { handle isPublished blog { handle } } } }"
    return [f"/blogs/{a['blog']['handle']}/{a['handle']}" for a in gql(q)["data"]["articles"]["nodes"] if a["isPublished"]]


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
    assert h.count("Lire le guide") == h.count('class="ch-cs-carte"') == 3


@controle("accueil : bloc statique Maine Coon retire, bloc Conseils entre différence et newsletter")
def _accueil_ordre():
    h = section(page("/"), "main")
    assert "Le marché vend du « XXL »" not in h, "bloc statique toujours la"
    i_diff = h.index("Ce qui fait la différence")
    i_cs = h.index('class="ch-cs"')
    i_nl = h.index("Les prochains meubles")
    assert i_diff < i_cs < i_nl, (i_diff, i_cs, i_nl)
    assert h.count('{% render') == 0 and 'ch-cs-glisse' in h


@controle("accueil : feuille de style porte le bloc Conseils (fond #F5EFE6, 16:9, rangee mobile)")
def _css():
    h = page("/")
    m = re.search(r'href="([^"]*chatelier\.css[^"]*)"', h)
    assert m, "chatelier.css non lie"
    url = m.group(1)
    url = url if url.startswith("http") else "https:" + url
    with ouvre.open(url, timeout=60) as r:
        css = r.read().decode("utf-8", "replace")
    for attendu in [".ch-cs { background: #F5EFE6", "aspect-ratio: 16 / 9", ".ch-cs-glisse", "scroll-snap-type: x mandatory"]:
        assert attendu in css, f"manque : {attendu}"


@controle("articles : tous rendus par ch-article (section main, ch-prose, ch-art-h1)")
def _articles_gabarit():
    for u in articles():
        h = page(u)
        assert re.search(r'id="shopify-section-template--\d+__main"', h), f"{u} : section main absente (template Horizon ?)"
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
        assert statut(u) == 200, f"{u} : {statut(u)}"


@controle("copy : zero cadratin dans les fichiers du lot")
def _cadratins():
    fautifs = [f for f in FICHIERS_COPY if (RACINE / f).exists() and "—" in (RACINE / f).read_text(encoding="utf-8")]
    assert not fautifs, fautifs


def main():
    global THEME
    if "--theme" in sys.argv:
        THEME = sys.argv[sys.argv.index("--theme") + 1]
        page(f"/?preview_theme_id={THEME}")   # pose le cookie d'apercu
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
```

- [ ] **Step 4: lancer le harnais sur le site en ligne, il doit être rouge**

Run: `python3 verif_conseils.py`
Expected: FAIL sur accueil (cartes 0), Lire le guide (span), ordre (bloc statique présent), css (`.ch-cs` absent), articles gabarit (5 sur template Horizon), dates, À lire ensuite, index, footer. PASS sur cadratins seulement. Code retour 1.

- [ ] **Step 5: créer le thème d'aperçu**

Run: `python3 apercu_theme.py "Apercu conseils 2026-09-09"`
Expected: dernière ligne = id numérique. Noter cet id : `APERCU=<id>`. Si code 2 (mutation inconnue) : `python3 publier_theme.py --liste`, prendre un UNPUBLISHED, et pousser aussi `assets/chatelier.css` dessus à chaque étape.

- [ ] **Step 6: commit**

```bash
git add assets/chatelier.css apercu_theme.py verif_conseils.py
git commit -m "build(arbre-a-chat): harnais du lot Conseils, theme d'apercu, css sous assets/"
```

---

### Task 2 : la carte de guide, la date en français, l'index du blog

**Files:**
- Create: `build-theme/snippets/ch-date-fr.liquid`
- Create: `build-theme/snippets/ch-carte-guide.liquid`
- Modify: `build-theme/assets/chatelier.css` (ajout en fin de fichier)
- Modify: `build-theme/sections/ch-blog.liquid` (réécriture complète)

**Interfaces:**
- Produces: `{% render 'ch-date-fr', date: <datetime> %}` → texte « 8 septembre 2026 ».
- Produces: `{% render 'ch-carte-guide', article: <article>, niveau: 'h2'|'h3' %}` → un `<a class="ch-cs-carte" href="{{ article.url }}">`, image 16:9, `<time>` + « N min de lecture », titre dans la balise `niveau` (défaut `h3`), résumé, « Lire le guide → ».
- Produces: classes CSS `ch-cs`, `ch-cs-in`, `ch-cs-tete`, `ch-cs-tete-txt`, `ch-cs-kicker`, `ch-cs-h2`, `ch-cs-sub`, `ch-cs-tous`, `ch-cs-grille`, `ch-cs-glisse` (rangée à glisser sur mobile), `ch-cs-index` (index du blog), `ch-cs-suite` (bas d'article), `ch-cs-carte`, `ch-cs-img`, `ch-cs-corps`, `ch-cs-meta`, `ch-cs-t`, `ch-cs-x`, `ch-cs-lire`.

- [ ] **Step 1: écrire `snippets/ch-date-fr.liquid`**

```liquid
{%- comment -%}
  CHATELIERS : date en francais, « 8 septembre 2026 ».
  Le filtre date de Liquid sort les mois en anglais sur cette boutique.
  Parametre : date (datetime).
{%- endcomment -%}
{%- liquid
  assign mois = 'janvier,février,mars,avril,mai,juin,juillet,août,septembre,octobre,novembre,décembre' | split: ','
  assign m = date | date: '%-m' | plus: 0 | minus: 1
  echo date | date: '%-d'
  echo ' '
  echo mois[m]
  echo ' '
  echo date | date: '%Y'
-%}
```

- [ ] **Step 2: écrire `snippets/ch-carte-guide.liquid`**

```liquid
{%- comment -%}
  CHATELIERS : une carte de guide, consommee par l'accueil, l'index du blog et
  le bas d'article. Parametres : article (objet), niveau ('h2' ou 'h3', defaut h3).

  Toute la carte est le lien : un seul lien par guide, jamais deux vers la meme
  cible dans un bloc. Date en francais par ch-date-fr. Temps de lecture calcule
  sur le corps a 200 mots par minute : un chiffre lu, jamais pose a la main.
  Image en 16:9 recadree au centre : le format qui menage le mieux les deux
  gabarits d'images a la une deja produits (bandeau 1600x587, duo 1400x1176).
  L'alt est vide : le titre porte deja le texte du lien.
  Styles : assets/chatelier.css, bloc « Cartes guide ».
{%- endcomment -%}
{%- liquid
  assign tag = niveau | default: 'h3'
  assign mots = article.content | strip_html | split: ' ' | size
  assign minutes = mots | divided_by: 200.0 | round
  if minutes < 1
    assign minutes = 1
  endif
-%}
<a class="ch-cs-carte" href="{{ article.url }}">
  <div class="ch-cs-img">
    {%- if article.image -%}
    <img src="{{ article.image | image_url: width: 800 }}"
         srcset="{{ article.image | image_url: width: 400 }} 400w, {{ article.image | image_url: width: 800 }} 800w, {{ article.image | image_url: width: 1200 }} 1200w"
         sizes="(max-width: 767px) 82vw, 400px"
         alt="" width="800" height="450" loading="lazy" decoding="async">
    {%- endif -%}
  </div>
  <div class="ch-cs-corps">
    <div class="ch-cs-meta">
      <time datetime="{{ article.published_at | date: '%Y-%m-%d' }}">{%- render 'ch-date-fr', date: article.published_at -%}</time>
      <span aria-hidden="true">·</span>
      <span>{{ minutes }} min de lecture</span>
    </div>
    <{{ tag }} class="ch-cs-t">{{ article.title | escape }}</{{ tag }}>
    <p class="ch-cs-x">{{ article.excerpt_or_content | strip_html | truncate: 170 }}</p>
    <span class="ch-cs-lire">Lire le guide <span aria-hidden="true">→</span></span>
  </div>
</a>
```

- [ ] **Step 3: ajouter le bloc CSS en fin de `assets/chatelier.css`**

```css

/* Cartes guide : accueil (bloc Conseils), index du blog, bas d'article.
   Un markup (snippets/ch-carte-guide.liquid), deux dispositions. */
.ch-root .ch-cs { background: #F5EFE6; padding: 88px 32px; }
.ch-root .ch-cs-in { max-width: 1280px; margin: 0 auto; }
.ch-root .ch-cs-tete { display: flex; justify-content: space-between; align-items: flex-end; gap: 32px; margin-bottom: 36px; }
.ch-root .ch-cs-kicker { font-size: 12px; font-weight: 700; letter-spacing: 0.14em; color: #A64B23; margin-bottom: 12px; }
.ch-root .ch-cs-h2 { font-family: 'Young Serif', Georgia, serif; font-size: 36px; line-height: 1.1; font-weight: 400; color: #2B1F14; margin: 0 0 12px 0; text-wrap: balance; }
.ch-root .ch-cs-sub { font-size: 15.5px; line-height: 1.6; color: #5C4B3A; max-width: 560px; margin: 0; }
.ch-root .ch-cs-tous { flex-shrink: 0; font-size: 15px; font-weight: 600; color: #2B1F14; border-bottom: 1.5px solid #2B1F14; padding-bottom: 2px; margin-bottom: 6px; }
.ch-root .ch-cs-tous:hover { color: #B4532A; border-color: #B4532A; }
.ch-root .ch-cs-grille { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; }
.ch-root .ch-cs-carte { display: flex; flex-direction: column; background: #FDFBF7; border: 1px solid #E2D7C3; border-radius: 16px; overflow: hidden; color: inherit; transition: transform .2s ease, border-color .2s ease; }
.ch-root .ch-cs-carte:hover { transform: translateY(-3px); border-color: #C9A576; }
.ch-root .ch-cs-carte:focus-visible { outline: 2px solid #B4532A; outline-offset: 3px; }
.ch-root .ch-cs-img { aspect-ratio: 16 / 9; overflow: hidden; background: #EDE4D3; }
.ch-root .ch-cs-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
.ch-root .ch-cs-corps { padding: 22px 24px 24px 24px; display: flex; flex-direction: column; gap: 10px; flex-grow: 1; }
.ch-root .ch-cs-meta { font-size: 12.5px; color: #7A6850; display: flex; gap: 8px; font-variant-numeric: tabular-nums; }
.ch-root .ch-cs-t { font-family: 'Young Serif', Georgia, serif; font-size: 21px; line-height: 1.25; font-weight: 400; color: #2B1F14; margin: 0; text-wrap: pretty; }
.ch-root .ch-cs-x { font-size: 14.5px; line-height: 1.6; color: #5C4B3A; margin: 0; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.ch-root .ch-cs-lire { margin-top: auto; padding-top: 6px; font-size: 14.5px; font-weight: 700; color: #B4532A; }
/* Index du blog : le fil d'Ariane et le H1 sont au-dessus, on serre le haut. */
.ch-root .ch-cs-index { padding-top: 40px; }
.ch-root .ch-cs-index .ch-cs-grille { margin-top: 34px; }
/* Bas d'article : separe du maillage produit par un filet. */
.ch-root .ch-cs-suite { border-top: 1px solid #E2D7C3; padding-top: 56px; }
.ch-root .ch-cs-suite .ch-cs-in { max-width: 1120px; }
@media (max-width: 767px) {
  .ch-root .ch-cs { padding: 44px 0 48px 0; }
  .ch-root .ch-cs-in { padding: 0 16px; }
  .ch-root .ch-cs-tete { flex-direction: column; align-items: flex-start; gap: 14px; margin-bottom: 22px; }
  .ch-root .ch-cs-h2 { font-size: 28px; }
  .ch-root .ch-cs-grille { grid-template-columns: 1fr; gap: 16px; }
  .ch-root .ch-cs-glisse { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 14px; margin: 0 -16px; padding: 0 16px 8px 16px; scrollbar-width: none; -webkit-overflow-scrolling: touch; }
  .ch-root .ch-cs-glisse::-webkit-scrollbar { display: none; }
  .ch-root .ch-cs-glisse .ch-cs-carte { flex: 0 0 82%; scroll-snap-align: start; }
  .ch-root .ch-cs-corps { padding: 18px 18px 20px 18px; }
  .ch-root .ch-cs-t { font-size: 20px; }
  .ch-root .ch-cs-index { padding-top: 28px; }
  .ch-root .ch-cs-suite { padding-top: 40px; }
}
@media (prefers-reduced-motion: reduce) { .ch-root .ch-cs-carte { transition: none; } .ch-root .ch-cs-carte:hover { transform: none; } }
```

- [ ] **Step 4: réécrire `sections/ch-blog.liquid`**

```liquid
{%- comment -%}
  CHATELIERS : index du blog, en grille de cartes (snippets/ch-carte-guide).
  Le H1 du blog conseils porte la requete de la rubrique, pas le seul mot
  « Conseils » qui ne se tape nulle part. Tout autre blog prend son titre.
  Monte par templates/blog.json (par defaut) et templates/blog.ch-conseils.json.
  Pagine par 12 : au-dela, des liens « guides precedents / suivants ».
{%- endcomment -%}
<div class="ch-root">
<div class="ch-cs ch-cs-index">
  <div class="ch-cs-in">
    <div style="font-size: 13px; color: #7A6850; margin-bottom: 14px;">
      <a href="/" style="color: inherit;">Accueil</a>&nbsp;&nbsp;/&nbsp;&nbsp;<span style="color: #2B1F14;">{{ blog.title | escape }}</span>
    </div>
    {%- if blog.handle == 'conseils' -%}
    <h1 class="ch-bl-h1">Conseils pour choisir un arbre à chat</h1>
    <p class="ch-bl-intro">Ce qu'il faut regarder avant d'acheter, et ce qu'une fiche produit devrait publier. Des chiffres quand ils sont mesurés, et rien quand ils ne le sont pas.</p>
    {%- else -%}
    <h1 class="ch-bl-h1">{{ blog.title | escape }}</h1>
    {%- endif -%}
    {%- paginate blog.articles by 12 -%}
    <div class="ch-cs-grille">
      {%- for a in blog.articles -%}
        {%- render 'ch-carte-guide', article: a, niveau: 'h2' -%}
      {%- else -%}
        <p style="font-size: 16px; color: #5C4B3A;">Les premiers guides arrivent.</p>
      {%- endfor -%}
    </div>
    {%- if paginate.pages > 1 -%}
    <nav class="ch-bl-pages" aria-label="Pages du blog">
      {%- if paginate.previous -%}<a href="{{ paginate.previous.url }}">← Guides précédents</a>{%- endif -%}
      <span>Page {{ paginate.current_page }} sur {{ paginate.pages }}</span>
      {%- if paginate.next -%}<a href="{{ paginate.next.url }}">Guides suivants →</a>{%- endif -%}
    </nav>
    {%- endif -%}
    {%- endpaginate -%}
  </div>
</div>
</div>
<style>
.ch-root { color: #2B1F14; background: #F5EFE6; font-family: 'Figtree', 'Avenir Next', 'Segoe UI', sans-serif; }
.ch-root a { text-decoration: none; }
.ch-root .ch-bl-h1 { font-family: 'Young Serif', Georgia, serif; font-size: 40px; line-height: 1.08; font-weight: 400; color: #2B1F14; margin: 0 0 12px 0; text-wrap: balance; }
.ch-root .ch-bl-intro { font-size: 16.5px; line-height: 1.65; color: #5C4B3A; max-width: 700px; margin: 0; }
.ch-root .ch-bl-pages { display: flex; gap: 18px; align-items: center; justify-content: center; margin-top: 36px; font-size: 14.5px; color: #7A6850; }
.ch-root .ch-bl-pages a { color: #B4532A; font-weight: 600; }
@media (max-width: 767px) { .ch-root .ch-bl-h1 { font-size: 28px; } }
</style>
{% schema %}
{ "name": "CH Blog", "settings": [], "presets": [{ "name": "CH Blog" }] }
{% endschema %}
```

- [ ] **Step 5: pousser sur l'aperçu, snippets et CSS avant la section**

```bash
python3 push_sections.py --theme=$APERCU snippets/ch-date-fr.liquid snippets/ch-carte-guide.liquid assets/chatelier.css
python3 push_sections.py --theme=$APERCU sections/ch-blog.liquid
```
Expected: `4 fichier(s) pousse(s)` au total, aucune ligne ERREURS.

- [ ] **Step 6: vérifier l'index sur l'aperçu**

Run: `python3 verif_conseils.py --theme $APERCU 2>&1 | grep -E "index du blog|feuille de style"`
Expected: `PASS  index du blog : une carte par article publie, un seul H1` et `PASS  accueil : feuille de style porte le bloc Conseils`. Puis ouvrir `https://chateliers.com/blogs/conseils?preview_theme_id=$APERCU` et vérifier à l'œil : 6 cartes, dates en français, « 10 min de lecture ».

- [ ] **Step 7: commit**

```bash
git add snippets/ch-date-fr.liquid snippets/ch-carte-guide.liquid assets/chatelier.css sections/ch-blog.liquid
git commit -m "feat(arbre-a-chat): carte de guide unique, date en francais, index du blog en grille"
```

---

### Task 3 : le bloc Conseils sur l'accueil, par patcher testé

**Files:**
- Create: `build-theme/snippets/ch-conseils-cartes.liquid`
- Create: `build-theme/patcher_conseils.py`
- Create: `build-theme/test_patcher_conseils.py`
- Modify: `build-theme/sections/ch-accueil.liquid` (par le patcher, jamais à la main)

**Interfaces:**
- Consumes: `ch-carte-guide` (Task 2), classes CSS `ch-cs*` (Task 2).
- Produces: `patcher_conseils.transformer(texte: str) -> str` : retire les deux blocs CONSEILS statiques (desktop et mobile), scinde les wrappers `.ch-desk`/`.ch-mob` juste avant la newsletter, et insère `{% render 'ch-conseils-cartes' %}` une seule fois entre les deux moitiés. Lève `ValueError("deja patche")` si l'ancre du bloc statique n'existe plus.
- Produces: `python3 patcher_conseils.py --ecrire` : applique sur `sections/ch-accueil.liquid` après sauvegarde dans `backup-accueil-2026-09-09/`.

- [ ] **Step 1: écrire le test `test_patcher_conseils.py`** (aucun réseau, aucune écriture)

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comportement de patcher_conseils.transformer() sur la vraie section d'accueil.

Le fichier de section est lu comme fixture, jamais ecrit : on teste la
transformation pure. Ce qu'elle doit garantir : le bloc statique Maine Coon
disparait sur les deux branches, « Lire le guide » ne survit nulle part dans
la section (les cartes viennent du snippet), le bloc dynamique est rendu une
seule fois entre « différence » et newsletter, et chaque wrapper reste
equilibre en div. Rejouer le patch sur sa propre sortie doit echouer net.
"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import patcher_conseils as pc  # noqa: E402

SRC = Path(__file__).parent / "sections" / "ch-accueil.liquid"
RENDER = "{% render 'ch-conseils-cartes' %}"


@pytest.fixture(scope="module")
def sortie():
    return pc.transformer(SRC.read_text(encoding="utf-8"))


def _corps(t):
    """Le markup avant <style>, la seule zone ou l'on compte des div."""
    return t.split("<style>")[0]


def test_bloc_statique_retire(sortie):
    assert "Le marché vend du « XXL »" not in sortie
    assert "chatelier-mainecoon-plateau" not in sortie


def test_plus_aucun_lire_le_guide_mort(sortie):
    assert "Lire le guide" not in sortie


def test_render_unique_entre_difference_et_newsletter(sortie):
    c = _corps(sortie)
    assert c.count(RENDER) == 1
    i_diff = [m.start() for m in re.finditer("Ce qui fait la différence", c)]
    i_nl = [m.start() for m in re.finditer("Les prochains meubles", c)]
    i_render = c.index(RENDER)
    assert len(i_diff) == 2 and len(i_nl) == 2
    assert max(i_diff) < i_render < min(i_nl)


def test_wrappers_scindes_et_equilibres(sortie):
    c = _corps(sortie)
    assert c.count('<div class="ch-desk">') == 2 and c.count('<div class="ch-mob">') == 2
    assert c.count("<div") == c.count("</div>")
    # chaque wrapper, pris isolement, est equilibre
    for m in re.finditer(r'<div class="ch-(desk|mob)">', c):
        depth, fin = 0, None
        for t in re.finditer(r"<div\b|</div>", c[m.start():]):
            depth += 1 if t.group(0) == "<div" else -1
            if depth == 0:
                fin = t.end()
                break
        assert fin is not None, "wrapper jamais referme"


def test_reste_intact(sortie):
    src = SRC.read_text(encoding="utf-8")
    for marqueur in ["Le salon est à lui aussi.", "Ce qui fait la différence", "Les prochains meubles",
                     "{% form \"customer\", class: \"ch-nl\" %}", "{% schema %}"]:
        assert sortie.count(marqueur) == src.count(marqueur)


def test_rejouer_echoue():
    with pytest.raises(ValueError, match="deja patche"):
        pc.transformer(pc.transformer(SRC.read_text(encoding="utf-8")))
```

- [ ] **Step 2: lancer le test, il doit échouer**

Run: `cd build-theme && python3 -m pytest test_patcher_conseils.py -q`
Expected: `ModuleNotFoundError: No module named 'patcher_conseils'` (ou `ImportError`).

- [ ] **Step 3: écrire `patcher_conseils.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose le bloc Conseils dynamique sur la section d'accueil.

La section duplique tout son markup en deux branches (.ch-desk, .ch-mob). Le
bloc CONSEILS statique (Maine Coon, « Lire le guide » sans lien) existe dans
chacune. On le retire des deux, on scinde chaque wrapper juste avant la
newsletter, et on rend le snippet ch-conseils-cartes UNE fois entre les deux
moities : diff(desk) diff(mob) [conseils] nl(desk) nl(mob). Le snippet porte
ses propres media queries, il n'a pas besoin des wrappers.

Les ancres sont des textes, pas des numeros de ligne : si le fichier a bouge,
le patch refuse au lieu de couper au mauvais endroit.

Usage :
    python3 patcher_conseils.py            # simulation : imprime le plan des blocs
    python3 patcher_conseils.py --ecrire   # sauvegarde puis ecrit sections/ch-accueil.liquid
"""
import re
import shutil
import sys
from datetime import date
from pathlib import Path

RACINE = Path(__file__).parent
CIBLE = RACINE / "sections" / "ch-accueil.liquid"
ANCRE_STATIQUE = "Le marché vend du « XXL »"
ANCRE_NEWSLETTER = "Les prochains meubles"
RENDER = "{% render 'ch-conseils-cartes' %}"


def _debut_bloc(lignes, i):
    """Remonte depuis la ligne i jusqu'au debut du bloc de premier niveau
    de la branche : deux espaces d'indentation puis <div style="background:"""
    while i >= 0 and not re.match(r'^  <div style="background:', lignes[i]):
        i -= 1
    if i < 0:
        raise ValueError("debut de bloc introuvable")
    return i


def _fin_bloc(lignes, debut):
    """Ligne (incluse) qui referme le bloc ouvert en `debut`, par equilibrage."""
    depth = 0
    for j in range(debut, len(lignes)):
        depth += lignes[j].count("<div") - lignes[j].count("</div>")
        if depth == 0:
            return j
    raise ValueError("bloc jamais referme")


def _retirer_statique(lignes, branche):
    """Retire le bloc statique de la branche (`desk` ou `mob`)."""
    occ = [i for i, l in enumerate(lignes) if ANCRE_STATIQUE in l]
    if not occ:
        raise ValueError("deja patche : bloc statique absent")
    i = occ[0] if branche == "desk" else occ[-1]
    d = _debut_bloc(lignes, i)
    f = _fin_bloc(lignes, d)
    # la ligne vide qui suit le bloc part avec lui
    if f + 1 < len(lignes) and lignes[f + 1].strip() == "":
        f += 1
    return lignes[:d] + lignes[f + 1:]


def _scinder(lignes, wrapper, ordre):
    """Insere `</div>` + marqueur + `<div class="wrapper">` juste avant le bloc
    newsletter de la branche. `ordre` = 0 pour desk, 1 pour mob."""
    occ = [i for i, l in enumerate(lignes) if ANCRE_NEWSLETTER in l]
    if len(occ) != 2:
        raise ValueError(f"{len(occ)} bloc(s) newsletter, 2 attendus")
    d = _debut_bloc(lignes, occ[ordre])
    marqueur = f"__SCISSION_{wrapper}__"
    return lignes[:d] + ["</div>", marqueur, f'<div class="{wrapper}">'] + lignes[d:]


def transformer(texte):
    lignes = texte.split("\n")
    if lignes.count('<div class="ch-desk">') != 1 or lignes.count('<div class="ch-mob">') != 1:
        raise ValueError("deja patche : wrappers deja scindes")
    lignes = _retirer_statique(lignes, "desk")
    lignes = _retirer_statique(lignes, "mob")
    lignes = _scinder(lignes, "ch-desk", 0)
    lignes = _scinder(lignes, "ch-mob", 1)
    # On veut : desk1 mob1 RENDER desk2 mob2. Apres scission on a
    # desk1 [S] desk2 mob1 [S] mob2 : on deplace mob1 devant desk2.
    i_sd = lignes.index("__SCISSION_ch-desk__")
    i_mob = lignes.index('<div class="ch-mob">')          # ouverture du wrapper mob (mob1)
    i_sm = lignes.index("__SCISSION_ch-mob__")
    desk1 = lignes[:i_sd]                                  # ... </div>  (desk1 referme)
    desk2 = lignes[i_sd + 1:i_mob]                         # <div class="ch-desk"> ... </div>
    mob1 = lignes[i_mob:i_sm]                              # <div class="ch-mob"> ... </div>
    mob2 = lignes[i_sm + 1:]                               # <div class="ch-mob"> ... reste du fichier
    return "\n".join(desk1 + mob1 + ["", RENDER, ""] + desk2 + mob2)


def main():
    src = CIBLE.read_text(encoding="utf-8")
    out = transformer(src)
    print(f"{len(src.splitlines())} -> {len(out.splitlines())} lignes")
    for i, l in enumerate(out.splitlines(), 1):
        if re.match(r'^(</?div class="ch-(desk|mob)">|</div>|\{% render)', l) or "Ce qui fait la différence" in l or ANCRE_NEWSLETTER in l:
            print(f"  {i:4} {l.strip()[:90]}")
    if "--ecrire" in sys.argv:
        sauv = RACINE / f"backup-accueil-{date.today().isoformat()}"
        sauv.mkdir(exist_ok=True)
        shutil.copy(CIBLE, sauv / CIBLE.name)
        CIBLE.write_text(out, encoding="utf-8")
        print(f"ecrit : {CIBLE}  (sauvegarde : {sauv / CIBLE.name})")
    else:
        print("\nsimulation, rien ecrit (--ecrire pour appliquer)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: lancer le test, il doit passer**

Run: `python3 -m pytest test_patcher_conseils.py -q`
Expected: `6 passed`. Si `test_render_unique_entre_difference_et_newsletter` échoue sur l'ordre, imprimer `python3 patcher_conseils.py` (simulation) et lire le plan des blocs : l'ordre attendu est `ch-desk` … `</div>` `ch-mob` … `</div>` `{% render` `ch-desk` … `</div>` `ch-mob` … `</div>`.

- [ ] **Step 5: écrire `snippets/ch-conseils-cartes.liquid`**

```liquid
{%- comment -%}
  CHATELIERS : bloc Conseils de l'accueil. Lit les trois derniers guides de
  blogs.conseils, du plus recent au plus ancien. Un article publie demain
  matin est en accueil demain matin, sans retoucher le theme.
  Rendu une seule fois par ch-accueil, entre « Ce qui fait la différence »
  et la newsletter : fond #F5EFE6 entre le papier et la trame.
  Sur mobile la grille devient une rangee a faire glisser (ch-cs-glisse).
  Styles : assets/chatelier.css, bloc « Cartes guide ».
{%- endcomment -%}
{%- assign guides = blogs.conseils.articles -%}
{%- if guides.size > 0 -%}
<section class="ch-cs" aria-labelledby="ch-cs-titre">
  <div class="ch-cs-in">
    <div class="ch-cs-tete">
      <div class="ch-cs-tete-txt">
        <div class="ch-cs-kicker">CONSEILS</div>
        <h2 id="ch-cs-titre" class="ch-cs-h2">Ce qu'il faut regarder avant d'acheter</h2>
        <p class="ch-cs-sub">Des guides qui répondent en chiffres : charge par plateau, diamètre des poteaux, hauteur utile.</p>
      </div>
      <a class="ch-cs-tous" href="{{ blogs.conseils.url }}">Tous les conseils <span aria-hidden="true">→</span></a>
    </div>
    <div class="ch-cs-grille ch-cs-glisse">
      {%- for a in guides limit: 3 -%}
        {%- render 'ch-carte-guide', article: a, niveau: 'h3' -%}
      {%- endfor -%}
    </div>
  </div>
</section>
{%- endif -%}
```

- [ ] **Step 6: appliquer le patch après diff avec le live**

```bash
python3 shopify.py - <<'EOF' | python3 -c "import json,sys,pathlib; live=json.load(sys.stdin)['data']['themes']['nodes'][0]['files']['nodes'][0]['body']['content']; print('IDENTIQUE' if live==pathlib.Path('sections/ch-accueil.liquid').read_text(encoding='utf-8') else 'DIFFERE : STOP, une autre session a pousse')"
{ themes(first:1, roles:[MAIN]) { nodes { files(filenames:["sections/ch-accueil.liquid"]) { nodes { body { ... on OnlineStoreThemeFileBodyText { content } } } } } } }
EOF
python3 patcher_conseils.py --ecrire
grep -c "Lire le guide" sections/ch-accueil.liquid   # attendu : 0
```

- [ ] **Step 7: pousser sur l'aperçu, snippet avant section**

```bash
python3 push_sections.py --theme=$APERCU snippets/ch-conseils-cartes.liquid
python3 push_sections.py --theme=$APERCU sections/ch-accueil.liquid
python3 verif_conseils.py --theme $APERCU 2>&1 | grep -E "^(PASS|FAIL)  (accueil|liens)"
```
Expected: les 4 contrôles `accueil` et `liens` en PASS.

- [ ] **Step 8: commit**

```bash
git add snippets/ch-conseils-cartes.liquid patcher_conseils.py test_patcher_conseils.py sections/ch-accueil.liquid backup-accueil-*/
git commit -m "feat(arbre-a-chat): bloc Conseils dynamique en accueil, Lire le guide relie, plus deux blancs colles"
```

---

### Task 4 : la page d'article pour tous, dates en français, « À lire ensuite »

**Files:**
- Modify: `build-theme/sections/ch-article.liquid` (ligne 43-47 pour les dates ; insertion avant le `</div>` qui ferme `.ch-root`, après le bloc `{%- if coll -%} … {%- endif -%}`)
- Modify: `build-theme/templates/article.json` (nouveau fichier local ; le live est un template Horizon, sauvegardé dans `backup-templates-2026-09-09/`)
- Modify: `build-theme/templates/blog.json` (idem)

**Interfaces:**
- Consumes: `ch-date-fr`, `ch-carte-guide`, classes `ch-cs-suite`, `ch-cs-glisse` (Task 2).

- [ ] **Step 1: sauvegarder les templates Horizon**

```bash
mkdir -p backup-templates-2026-09-09
cp "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/dc54a5df-ab98-48ab-8b0d-b4443f73377a/scratchpad/live-templates_article.json" backup-templates-2026-09-09/article.json
cp "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/dc54a5df-ab98-48ab-8b0d-b4443f73377a/scratchpad/live-templates_blog.json" backup-templates-2026-09-09/blog.json
```
Si le scratchpad a disparu : relire les deux fichiers sur le thème MAIN par la requête `files(filenames:["templates/article.json","templates/blog.json"])` et les écrire là.

- [ ] **Step 2: dates en français dans `ch-article.liquid`**

Remplacer, dans le bloc `.ch-art-meta` :
```liquid
      <span>Publié le {{ article.published_at | date: '%-d %B %Y' }}</span>
      {%- if article.updated_at > article.published_at -%}
        <span aria-hidden="true">·</span><span>mis à jour le {{ article.updated_at | date: '%-d %B %Y' }}</span>
      {%- endif -%}
```
par :
```liquid
      <span>Publié le {% render 'ch-date-fr', date: article.published_at %}</span>
      {%- if article.updated_at > article.published_at -%}
        <span aria-hidden="true">·</span><span>mis à jour le {% render 'ch-date-fr', date: article.updated_at %}</span>
      {%- endif -%}
```

- [ ] **Step 3: bloc « À lire ensuite »**

Insérer juste après la ligne `{%- endif -%}` qui ferme le bloc `{%- if coll -%}` (maillage descendant) et avant le `</div>` qui ferme `.ch-root` :
```liquid

{%- comment -%}
  Maillage horizontal : trois autres guides du meme blog, le courant exclu.
  Meme carte que l'accueil (snippets/ch-carte-guide). Vient APRES le maillage
  produit : la destination commerciale d'abord, la lecture ensuite.
{%- endcomment -%}
{%- assign n = 0 -%}
{%- capture autres -%}
  {%- for a in blog.articles -%}
    {%- if a.id != article.id and n < 3 -%}
      {%- render 'ch-carte-guide', article: a, niveau: 'h3' -%}
      {%- assign n = n | plus: 1 -%}
    {%- endif -%}
  {%- endfor -%}
{%- endcapture -%}
{%- if n > 0 -%}
<div class="ch-cs ch-cs-suite">
  <div class="ch-cs-in">
    <div class="ch-cs-tete">
      <div class="ch-cs-tete-txt">
        <div class="ch-cs-kicker">CONSEILS</div>
        <h2 class="ch-cs-h2">À lire ensuite</h2>
      </div>
      <a class="ch-cs-tous" href="{{ blog.url }}">Tous les conseils <span aria-hidden="true">→</span></a>
    </div>
    <div class="ch-cs-grille ch-cs-glisse">{{ autres }}</div>
  </div>
</div>
{%- endif -%}
```

- [ ] **Step 4: écrire les templates par défaut**

`templates/article.json` :
```json
{
  "sections": {
    "main": { "type": "ch-article", "settings": {} }
  },
  "order": ["main"]
}
```
`templates/blog.json` :
```json
{
  "sections": { "main": { "type": "ch-blog", "settings": {} } },
  "order": ["main"]
}
```

- [ ] **Step 5: pousser sur l'aperçu, section puis templates**

```bash
python3 push_sections.py --theme=$APERCU sections/ch-article.liquid
python3 push_sections.py --theme=$APERCU templates/article.json templates/blog.json
python3 verif_conseils.py --theme $APERCU 2>&1 | grep -E "^(PASS|FAIL)  (articles|index)"
```
Expected: 3 contrôles `articles` + `index du blog` en PASS. Ouvrir `https://chateliers.com/blogs/conseils/chat-griffe-canape?preview_theme_id=$APERCU` : fil d'Ariane, kicker, H1 Young Serif à gauche, « Par Raji R. · Publié le 4 septembre 2026 », encart « À retenir » stylé, « À lire ensuite » en bas.

- [ ] **Step 6: commit**

```bash
git add sections/ch-article.liquid templates/article.json templates/blog.json backup-templates-2026-09-09/
git commit -m "feat(arbre-a-chat): ch-article par defaut pour tout article, dates en francais, A lire ensuite"
```

---

### Task 5 : footer vers l'index du blog

**Files:**
- Modify: `build-theme/sections/ch-footer.liquid:16` et `:57`

- [ ] **Step 1: remplacer les deux liens**

```bash
python3 - <<'EOF'
from pathlib import Path
p = Path("sections/ch-footer.liquid"); t = p.read_text(encoding="utf-8")
avant = '<a href="/blogs/conseils/arbre-a-chat-maine-coon" style="color: inherit;">Guide Maine Coon</a>'
apres = '<a href="/blogs/conseils" style="color: inherit;">Conseils</a>'
assert t.count(avant) == 2, t.count(avant)
p.write_text(t.replace(avant, apres), encoding="utf-8"); print("footer : 2 liens remplaces")
EOF
```

- [ ] **Step 2: pousser et vérifier**

```bash
python3 push_sections.py --theme=$APERCU sections/ch-footer.liquid
python3 verif_conseils.py --theme $APERCU 2>&1 | grep -E "^(PASS|FAIL)  footer"
```
Expected: PASS.

- [ ] **Step 3: commit**

```bash
git add sections/ch-footer.liquid
git commit -m "fix(arbre-a-chat): le footer lie l'index des conseils, pas un seul guide"
```

---

### Task 6 : contrôle visuel, bascule en ligne, journal

**Files:**
- Modify: `Niches/arbre-a-chat/_index.md` (frontmatter `etape_suivante`, `updated`)
- Modify: `📜 Journal sessions.md` (entrée du jour)
- Modify: ce plan (`statut: fait`)

- [ ] **Step 1: harnais complet sur l'aperçu**

Run: `python3 verif_conseils.py --theme $APERCU`
Expected: `11/11 controles passent`, code 0. Un FAIL = on corrige avant d'aller plus loin, pas de bascule.

- [ ] **Step 2: captures headless de l'aperçu (profil neuf, une navigation par viewport)**

```bash
S=/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/dc54a5df-ab98-48ab-8b0d-b4443f73377a/scratchpad
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 - <<EOF
import sys, time, shutil, base64
sys.path.insert(0, '_Scripts'); from cdp_headless import Chrome
S = '$S'; T = '$APERCU'
vues = [('accueil', '/', 'section.ch-cs'), ('article', '/blogs/conseils/chat-griffe-canape', '.ch-art-h1'), ('suite', '/blogs/conseils/chat-griffe-canape', '.ch-cs-suite'), ('index', '/blogs/conseils', '.ch-bl-h1')]
for nom, w, mobile, port in [('desk', 1440, False, 9371), ('mob', 390, True, 9372)]:
    for vue, chemin, ancre in vues:
        prof = f'{S}/cdp-{nom}-{vue}'; shutil.rmtree(prof, ignore_errors=True)
        c = Chrome(port=port, profile=prof)
        try:
            c.emulate(w, 1400, dpr=1 if not mobile else 2, mobile=mobile)
            c.goto(f'https://chateliers.com{chemin}?preview_theme_id={T}', wait=6)
            c.js(f"(function(){{var e=document.querySelector('{ancre}'); if(e) e.scrollIntoView({{block:'start'}}); window.scrollBy(0,-80);}})()"); time.sleep(1)
            c.shot(f'{S}/apercu-{vue}-{nom}.png'); print('shot', vue, nom)
        finally:
            c.close()
        port += 10
EOF
```
Regarder chaque capture : cartes alignées, images sans déformation, dates en français, rangée à glisser sur mobile (deuxième carte qui dépasse), aucun texte tronqué, aucun bloc blanc collé à un autre.

- [ ] **Step 3: pousser sur le thème en ligne, dans l'ordre**

```bash
python3 push_sections.py assets/chatelier.css snippets/ch-date-fr.liquid snippets/ch-carte-guide.liquid snippets/ch-conseils-cartes.liquid
python3 push_sections.py sections/ch-blog.liquid sections/ch-article.liquid sections/ch-accueil.liquid sections/ch-footer.liquid
python3 push_sections.py templates/article.json templates/blog.json
python3 verif_conseils.py
```
Expected: `11/11 controles passent` sur le site en ligne. `curl -sI https://chateliers.com/blogs/conseils/fabriquer-un-arbre-a-chat | head -1` → `HTTP/2 200`.

- [ ] **Step 4: supprimer le thème d'aperçu**

```bash
python3 shopify.py - <<EOF
mutation { themeDelete(id: "gid://shopify/OnlineStoreTheme/$APERCU") { deletedThemeId userErrors { message } } }
EOF
```

- [ ] **Step 5: journal et état de la niche**

Dans `Niches/arbre-a-chat/_index.md` : `updated: 2026-09-09`, et en tête d'`etape_suivante` : « BLOC CONSEILS EN ACCUEIL ET GABARIT BLOG POUR TOUS le 09/09. L'accueil lit les 3 derniers guides (snippet ch-conseils-cartes), toute la carte est le lien, fonds blanc → crème → trame → sombre. Les templates article.json et blog.json montent ch-article et ch-blog : plus de suffixe à poser. Dates en français (ch-date-fr), « À lire ensuite » en bas d'article, index du blog en grille, footer vers l'index. Harnais : verif_conseils.py, 11 contrôles. Pour les prochains articles : image à la une cadrée pour un recadrage 16:9 centré (sujet au centre). »
Dans `📜 Journal sessions.md` : une entrée datée 2026-09-09 reprenant les mêmes faits en trois lignes, avec les commits.
Dans ce plan : `statut: fait`.

- [ ] **Step 6: commit final**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/_index.md" "📜 Journal sessions.md" "Niches/arbre-a-chat/Plan — bloc Conseils et gabarit blog (2026-09-09).md"
git commit -m "docs(arbre-a-chat): bloc Conseils et gabarit blog en ligne, journal et plan clos"
```
