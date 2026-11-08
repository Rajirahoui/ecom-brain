# Pages Chateliers, correctifs on-page 2026-11 : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** appliquer les trois lots validés par Raji (titles, metas et ancres · collections : texte remonté, FAQPage, liens · technique : grille unique, pagination, alt) sur chateliers.com, sans rien mettre en ligne avant son GO sur l'aperçu.

**Architecture:** le Liquid vit dans `Niches/arbre-a-chat/build-theme/` (sections et snippets `ch-*`), tiré du thème MAIN, patché par substitution ciblée, poussé d'abord sur un thème d'aperçu puis sur le MAIN par `pousser_sections.py`. Les données (titles, descriptions, métachamps) s'écrivent par l'Admin API depuis des fichiers source datés et des scripts existants étendus. Un harnais lit les pages servies, avec cookie d'aperçu, et sert de test à chaque tâche.

**Tech Stack:** Shopify Admin GraphQL 2025-07 (client credentials, jeton 24 h : `_Scripts/shopify_token.sh ecombrain`), Python 3 sans dépendance, `pytest`, curl. Thème MAIN au 2026-11-08 : `203015225727` (« Formules v2 2026-11-02 »), lu en direct par `theme_live()`.

**Spec:** `docs/superpowers/specs/2026-11-08-collections-chateliers-on-page-design.md`

## Global Constraints

- Tout script se lance depuis `Niches/arbre-a-chat/build-theme/` après `set -a; source ~/.shopify-ecombrain.env; set +a`.
- Title rendu 50 à 60 caractères, meta 150 à 160 : bornes de `build_seo_meta.py`, qui refuse et n'écrit rien sinon.
- Chaînes interdites : `interdits.py` (dont « arbre à chat en bois », « arbres à chat en bois ») ; le push est refusé par `garde_gmc.py`.
- Zéro tiret cadratin, puces d'une ligne, aucun chiffre qui ne vienne d'une fiche : 71,8 cm (compact), 252 et 256 cm (sol-plafond).
- Avant tout `pousser_sections.py` : re-grep du marqueur local du patch ; après : curl de la page servie sur le même marqueur, et repousser le même fichier si elle ne le porte pas (constat du 18/09).
- Avant tout push sur MAIN : lister les thèmes UNPUBLISHED modifiés depuis moins d'un jour (`publier_theme.py --liste`), prévenir leur session s'il y en a.
- Jamais de régénération par `build_*.py` : les sections portent des patchs directs.
- Aperçu : la seule URL `?preview_theme_id=` ne suffit pas, il faut le cookie posé par la première requête ; le harnais contrôle l'id de thème servi dans la page.

## Review Focus

- Une collection sans `custom.faq` ou sans texte : le Liquid doit rendre zéro FAQPage et zéro bloc vide, pas un JSON tronqué. Test dans la tâche 4 (`hamac-chat`, sans FAQ).
- `collectionUpdate` avec `descriptionHtml` remplace la description entière et `metafieldsSet` refuse une valeur vide : le script relit chaque collection après écriture et compte les mots avant et après. Tâche 6.
- Un `?page=2` d'une collection à moins de 50 produits rend la page 1 : la branche `noindex` doit tenir sur `current_page`, pas sur un compte de produits. Tâche 3.
- Les titles d'articles ne bougent pas (décision de Raji) : le harnais ne doit rien exiger d'eux au-delà de l'ancre et des alt. Tâche 1.
- Sur mobile, le texte remonté pincé à cinq lignes ne doit ni déborder à 390 px ni cacher les pastilles de navigation. Tâche 3, mesure `audit_mobile.py`.

---

### Task 1 : le harnais qui lira les pages servies

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/verif_collection_seo.py`
- Test: `Niches/arbre-a-chat/build-theme/test_verif_collection_seo.py`

**Interfaces:**
- Produces: `lire(url, theme_id=None) -> str` (HTML servi ; avec `theme_id`, pose le cookie d'aperçu par une première requête sur `/?preview_theme_id=<id>` et vérifie que `Shopify.theme.id` dans la page vaut `theme_id`, sinon `SystemExit`) · `controles_collection(html, nb_produits) -> list[tuple[str, bool, str]]` · `controles_article(html, handle_collection) -> list[...]` · `controles_accueil(html) -> list[...]` · CLI `python3 verif_collection_seo.py [--theme ID] [--url URL]` qui rend un code non nul au premier échec.

- [ ] **Step 1 : écrire les tests sur des fixtures HTML**

`tests-fixtures/collection-double-grille.html` = la page `/collections/arbres-a-chat` servie le 2026-11-08 (déjà dans `/tmp/p1.html` de la session, sinon la re-télécharger une fois). `tests-fixtures/collection-cible.html` = une page écrite à la main qui porte l'état attendu (un seul conteneur, intro, FAQPage, noindex sur page 2).

```python
def test_double_grille_detectee():
    r = dict((n, ok) for n, ok, _ in controles_collection(FIX_DOUBLE, 17))
    assert r["grille unique"] is False
    assert r["liens produit = produits + navigation"] is False
    assert r["faqpage present et egal aux h3"] is False
    assert r["intro 150 a 200 mots sous le h1"] is False

def test_cible_passe():
    r = dict((n, ok) for n, ok, _ in controles_collection(FIX_CIBLE, 17))
    assert all(r.values()), r

def test_page2_noindex():
    assert ("robots noindex sur page > 1", True, "") in controles_collection(FIX_PAGE2, 17)

def test_article_ancre_exacte():
    r = dict((n, ok) for n, ok, _ in controles_article(FIX_ARTICLE_MURAUX, "arbres-muraux"))
    assert r["ancre exacte arbre a chat vers /collections/arbres-a-chat"] is False
```

Contrôles de `controles_collection` (noms exacts) : `grille unique` (aucune classe `ch-mob`, un seul `<h1>`) · `liens produit = produits + navigation` (liens `/products/` uniques = `nb_produits` et total ≤ uniques × 2) · `intro 150 a 200 mots sous le h1` (mots du premier `.ch-coll-desc`) · `texte seo present une fois` · `faqpage present et egal aux h3` (les `name` du FAQPage = les `<h3>` après « Questions fréquentes », même ordre) · `robots noindex sur page > 1` (vrai quand le `<title>` contient « Page » et la meta robots dit noindex ; vrai aussi, trivialement, quand le title ne contient pas « Page ») · `title 50 a 60 rendus` · `meta 150 a 160`. Contrôles article : `ancre exacte arbre a chat vers /collections/arbres-a-chat` · `lien vers sa collection` · `vignettes avec alt` (toutes les `img` de `.ch-cs-img` ont un `alt` non vide). Accueil : `ancres overlay avec texte` (aucun `<a>` vide vers `/collections/`) · `title commence par Chateliers`.

- [ ] **Step 2 : lancer les tests, vérifier qu'ils échouent**

Run: `python3 -m pytest test_verif_collection_seo.py -v`
Expected: FAIL, `ModuleNotFoundError: verif_collection_seo`

- [ ] **Step 3 : implémenter `verif_collection_seo.py`**

Parsing par `html.parser` et `re`, stdlib seule. `lire()` avec `urllib.request` et un `http.cookiejar.CookieJar` partagé ; User-Agent Chrome ; une seule requête par page (Shopify bride les rechargements).

- [ ] **Step 4 : tests verts**

Run: `python3 -m pytest test_verif_collection_seo.py -v`
Expected: PASS (4 tests)

- [ ] **Step 5 : contrôle négatif sur le live**

Run: `python3 verif_collection_seo.py --url https://chateliers.com/collections/arbres-a-chat`
Expected: code 1, échecs nommés `grille unique`, `liens produit = produits + navigation`, `intro 150 a 200 mots sous le h1`, `faqpage present et egal aux h3`. Noter la sortie dans le commit.

- [ ] **Step 6 : commit**

```bash
git add Niches/arbre-a-chat/build-theme/verif_collection_seo.py Niches/arbre-a-chat/build-theme/test_verif_collection_seo.py Niches/arbre-a-chat/build-theme/tests-fixtures/collection-*.html
git commit -m "test(chateliers): harnais verif_collection_seo, rouge sur le live du 08/11"
```

### Task 2 : aligner le dépôt sur le thème en ligne, créer l'aperçu

**Files:**
- Modify (par tirage) : `build-theme/sections/ch-collection-generique.liquid`, `sections/ch-article.liquid`, `sections/ch-accueil.liquid`, `sections/ch-header.liquid`, `snippets/ch-schema.liquid`, `snippets/ch-carte-guide.liquid`

**Interfaces:**
- Produces: `APERCU` = id numérique du thème d'aperçu, noté dans `build-theme/.apercu-2026-11-08` (une ligne), lu par les tâches 3 à 9.

- [ ] **Step 1 : tirer les six fichiers du MAIN**

Run: `python3 tirer_theme.py 203015225727 sections/ch-collection-generique.liquid sections/ch-article.liquid sections/ch-accueil.liquid sections/ch-header.liquid snippets/ch-schema.liquid snippets/ch-carte-guide.liquid`
Expected: six lignes `-> chemin`, aucun `ABSENTS DU THEME`.

- [ ] **Step 2 : lire la dérive**

Run: `git diff --stat -- Niches/arbre-a-chat/build-theme/sections Niches/arbre-a-chat/build-theme/snippets`
Expected: zéro ou quelques lignes. Si une section diffère, lire le diff : c'est le live qui fait foi, on garde la version tirée.

- [ ] **Step 3 : commit d'alignement**

```bash
git add Niches/arbre-a-chat/build-theme/sections Niches/arbre-a-chat/build-theme/snippets
git commit -m "chore(chateliers): dépôt aligné sur le thème MAIN 203015225727 avant les correctifs on-page"
```

- [ ] **Step 4 : créer l'aperçu**

Run: `python3 apercu_theme.py "Collections SEO 2026-11-08" | tail -1 > .apercu-2026-11-08 && cat .apercu-2026-11-08`
Expected: un id numérique. Le script attend la fin de la copie et compare les listes de fichiers.

### Task 3 : une seule grille, l'intro sous le H1, la pagination en noindex

**Files:**
- Modify: `build-theme/sections/ch-collection-generique.liquid` (tout le fichier)
- Modify: `build-theme/snippets/ch-schema.liquid:54-56`

**Interfaces:**
- Consumes: `APERCU`.
- Produces: la section rend un seul conteneur `.ch-coll` ; `.ch-coll-desc` rend `collection.description` et porte l'id `ch-intro` ; le texte du bas garde la classe `.ch-texte-seo` et reçoit l'id `ch-guide`.

- [ ] **Step 1 : réécrire la section**

Garder le bloc `.ch-desk` comme unique source et supprimer le bloc `.ch-mob` et la ligne 1 de style. Dans le bloc gardé : `<h1>` inchangé ; `.ch-coll-desc` reçoit `id="ch-intro"` et, après son contenu, `<a class="ch-coll-suite" href="#ch-guide">Lire le guide complet</a>` ; les pastilles gardent les libellés longs. Déplacer tous les styles inline de mise en page du bloc dans un `<style>` de section avec classes (`ch-coll-tete`, `ch-coll-pills`, `ch-coll-grille`, `ch-coll-carte`) et deux media queries à 767 px : padding 16 px, h1 34 px, pastilles en ligne défilante, grille à deux colonnes, prix sous le titre, `.ch-coll-desc` pincé à 5 lignes (`display:-webkit-box; -webkit-line-clamp:5; -webkit-box-orient:vertical; overflow:hidden`) et `.ch-coll-suite` visible ; en desktop `.ch-coll-suite` masqué. Styles de `.ch-coll-desc h2, h3, ul` alignés sur ceux de `.ch-texte-seo`. Le texte du bas : `<div class="ch-texte-seo" id="ch-guide">`.

- [ ] **Step 2 : la branche pagination dans le schéma**

Dans `snippets/ch-schema.liquid`, avant `{%- else -%}` de la chaîne robots (ligne 54), insérer :

```liquid
{%- elsif request.page_type == 'collection' and current_page > 1 -%}
<meta name="robots" content="noindex, follow">
```

- [ ] **Step 3 : pousser sur l'aperçu**

Run: `grep -c "ch-coll-suite" sections/ch-collection-generique.liquid && python3 pousser_sections.py --theme $(cat .apercu-2026-11-08) sections/ch-collection-generique.liquid snippets/ch-schema.liquid`
Expected: `1` puis deux fichiers poussés, zéro refus du garde.

- [ ] **Step 4 : harnais sur l'aperçu**

Run: `python3 verif_collection_seo.py --theme $(cat .apercu-2026-11-08) --url https://chateliers.com/collections/arbres-a-chat ; python3 verif_collection_seo.py --theme $(cat .apercu-2026-11-08) --url "https://chateliers.com/collections/arbres-a-chat?page=2"`
Expected: `grille unique` OK, `liens produit = produits + navigation` OK, `robots noindex sur page > 1` OK sur la seconde ; `intro` et `faqpage` encore KO (données des tâches 6 à 8).

- [ ] **Step 5 : mesure mobile**

Run: `python3 audit_mobile.py --help` puis la commande de mesure sur `https://chateliers.com/collections/arbres-a-chat` avec l'aperçu, à 390 px.
Expected: zéro débordement horizontal, H1 lisible, pastilles visibles sous l'intro pincée.

- [ ] **Step 6 : commit**

```bash
git add Niches/arbre-a-chat/build-theme/sections/ch-collection-generique.liquid Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid
git commit -m "feat(chateliers): collection en grille unique, intro sous le H1, pagination en noindex"
```

### Task 4 : FAQPage des collections dans le schéma

**Files:**
- Modify: `build-theme/snippets/ch-schema.liquid` (branche `request.page_type == 'collection'`, après le BreadcrumbList)
- Modify: `build-theme/verif_schema.py` (deux entrées `ATTENDU`)

**Interfaces:**
- Consumes: `collection.metafields.custom.faq.value`, liste JSON `[{q, a}]` posée par la tâche 8.

- [ ] **Step 1 : étendre `verif_schema.py`**

Ajouter à `ATTENDU` : `('collection.metafields.custom.faq.value', "la collection doit lire sa FAQ dans custom.faq, jamais dans le corps")` et `('"@type": "FAQPage"', "FAQPage attendu")`. Lancer : `python3 verif_schema.py` → Expected: deux `RATE`.

- [ ] **Step 2 : ajouter le bloc**

Copier le bloc FAQPage de `sections/ch-article.liquid` lignes 187 à 203 dans la branche collection de `ch-schema.liquid`, avec `{%- assign faq = collection.metafields.custom.faq.value -%}` et la même garde `{%- if faq and faq.size > 0 -%}`.

- [ ] **Step 3 : verif_schema vert, push aperçu, contrôle**

Run: `python3 verif_schema.py && python3 pousser_sections.py --theme $(cat .apercu-2026-11-08) snippets/ch-schema.liquid && curl -s -c /tmp/cj -b /tmp/cj "https://chateliers.com/?preview_theme_id=$(cat .apercu-2026-11-08)" -o /dev/null && curl -s -b /tmp/cj https://chateliers.com/collections/hamac-chat | grep -c FAQPage`
Expected: verif_schema 0 raté ; `0` FAQPage sur `hamac-chat` (pas de métachamp, rien de rendu, pas de JSON cassé).

- [ ] **Step 4 : commit**

```bash
git add Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid Niches/arbre-a-chat/build-theme/verif_schema.py
git commit -m "feat(chateliers): FAQPage de collection depuis custom.faq"
```

### Task 5 : ancres exactes et alt des vignettes

**Files:**
- Modify: `build-theme/sections/ch-article.liquid:104-125`
- Modify: `build-theme/sections/ch-accueil.liquid:87,113,264,299` et son `<style>`
- Modify: `build-theme/sections/ch-header.liquid:546`
- Modify: `build-theme/snippets/ch-carte-guide.liquid:27`

- [ ] **Step 1 : le bloc collection des articles**

Dans `ch-article.liquid`, la carte « LA COLLECTION » : le second `<span>` devient `{% if coll.handle == 'arbres-a-chat' %}Voir la collection arbre à chat{% else %}Voir tous les {{ coll.title | downcase }}{% endif %}`. Après la boucle des deux produits, ajouter :

```liquid
{%- if coll.handle != 'arbres-a-chat' -%}
<a href="/collections/arbres-a-chat" class="ch-art-carte">
  <span style="font-size: 11.5px; letter-spacing: 0.1em; font-weight: 700; color: #B4532A;">LA COLLECTION PRINCIPALE</span>
  <span style="font-size: 16.5px; font-weight: 700; color: #2B1F14;">Voir la collection arbre à chat</span>
</a>
{%- endif -%}
```

- [ ] **Step 2 : l'accueil et le tiroir**

`ch-accueil.liquid` : dans les deux `<a ... aria-label="Arbres à chat"></a>` (lignes 87 et 264), insérer `<span class="ch-vh">Arbre à chat : voir la collection</span>` et retirer l'`aria-label` ; les deux « Voir tout le catalogue → » (113 et 299) deviennent « Voir toute la collection arbre à chat → » ; ajouter dans le `<style>` de la section `.ch-root .ch-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}`. `ch-header.liquid` ligne 546 : « Voir le catalogue → » devient « Voir la collection arbre à chat → ». La navigation « Arbres à chat » du header ne change pas.

- [ ] **Step 3 : l'alt**

`ch-carte-guide.liquid` ligne 27 : `alt="{{ article.title | escape }}"`. Décision de Raji du 2026-11-08 : le suffixe « – Chateliers » reste sur les articles, leurs titles ne sont pas touchés.

- [ ] **Step 4 : push aperçu et contrôles**

Run: `python3 pousser_sections.py --theme $(cat .apercu-2026-11-08) sections/ch-article.liquid sections/ch-accueil.liquid sections/ch-header.liquid snippets/ch-carte-guide.liquid && python3 verif_collection_seo.py --theme $(cat .apercu-2026-11-08) --url https://chateliers.com/blogs/conseils/combien-de-m2-pour-un-chat-en-appartement && python3 verif_collection_seo.py --theme $(cat .apercu-2026-11-08) --url https://chateliers.com/`
Expected: article : `ancre exacte` OK, `vignettes avec alt` OK ; accueil : `ancres overlay avec texte` OK, `title commence par Chateliers` encore KO (geste de la tâche 9).

- [ ] **Step 5 : commit**

```bash
git add Niches/arbre-a-chat/build-theme/sections/ch-article.liquid Niches/arbre-a-chat/build-theme/sections/ch-accueil.liquid Niches/arbre-a-chat/build-theme/sections/ch-header.liquid Niches/arbre-a-chat/build-theme/snippets/ch-carte-guide.liquid
git commit -m "feat(chateliers): ancre exacte arbre à chat et alt des vignettes"
```

### Task 6 : les scripts de données acceptent une source datée, l'intro et la FAQ

**Files:**
- Modify: `build-theme/build_seo_meta.py` (`--source`, blocs absents tolérés, motif interdit « bois »)
- Modify: `build-theme/poser_textes_collection.py` (`--source`, zones `<!-- intro -->…<!-- /intro -->` → `descriptionHtml`, FAQ → `custom.faq`, relecture et comptage)
- Test: `build-theme/test_build_seo_meta.py`, `build-theme/test_poser_textes_collection.py`

**Interfaces:**
- Produces: `python3 build_seo_meta.py --source <json> [--dry-run]` · `python3 poser_textes_collection.py --source <md> [--ecrire]` · dans le module : `decouper(bloc_md) -> dict(intro_html, texte_html, faq: list[dict(q, a)])` et `compter_mots(html) -> int`.

- [ ] **Step 1 : tests**

```python
def test_source_sans_produits_acceptee(tmp_path):
    j = tmp_path / "s.json"; j.write_text(json.dumps({"collections": {"x": {"title": "Arbre à chat en sisal, du 72 au 256 cm de haut", "description": "d" * 155}}}), encoding="utf-8")
    assert charger(j)["collections"]["x"]["title"].startswith("Arbre")
    assert charger(j).get("produits", {}) == {}

def test_bois_refuse():
    assert any("bois" in r for r in controler("x", "Arbre à chat en bois et sisal pour le salon", "d" * 155))

def test_decoupe_intro_texte_faq():
    d = decouper(FIXTURE_MD)   # un bloc avec <!-- intro -->, <!-- debut -->, « Questions fréquentes » et 2 h3
    assert d["intro_html"].startswith("<h2>") and "<!-- intro -->" not in d["intro_html"]
    assert "Comment choisir" not in d["texte_html"]
    assert d["faq"] == [{"q": "Q1 ?", "a": "R1."}, {"q": "Q2 ?", "a": "R2."}]
    assert 150 <= compter_mots(d["intro_html"]) <= 200
```

- [ ] **Step 2 : rouge**

Run: `python3 -m pytest test_build_seo_meta.py test_poser_textes_collection.py -v`
Expected: FAIL (`charger`, `decouper` inexistants).

- [ ] **Step 3 : implémenter**

`build_seo_meta.py` : `charger(path) -> dict` ; `main()` prend `--source` (défaut `seo_meta.json`) et itère `data.get(bloc, {})` ; `INTERDITS` reçoit `(r"arbres? à chat en bois", "positionnement bois retiré le 17/09")`. `poser_textes_collection.py` : `decouper()` lit `<!-- intro -->…<!-- /intro -->` (optionnel) et `<!-- debut -->…<!-- fin -->` ; la FAQ = paires `<h3>` + `<p>` après `<h2>Questions fréquentes</h2>`, réponses débarrassées des balises ; `--ecrire` fait `collectionUpdate(descriptionHtml)` si intro, `metafieldsSet` de `custom.texte_seo` (rich text) et de `custom.faq` (type `json`), puis relit et imprime mots avant et après par champ ; `--retour` supprime aussi `custom.faq` par `metafieldsDelete`.

- [ ] **Step 4 : vert**

Run: `python3 -m pytest test_build_seo_meta.py test_poser_textes_collection.py -v`
Expected: PASS (3 tests)

- [ ] **Step 5 : commit**

```bash
git add Niches/arbre-a-chat/build-theme/build_seo_meta.py Niches/arbre-a-chat/build-theme/poser_textes_collection.py Niches/arbre-a-chat/build-theme/test_build_seo_meta.py Niches/arbre-a-chat/build-theme/test_poser_textes_collection.py
git commit -m "feat(chateliers): sources datées, intro et FAQ de collection dans les scripts de pose"
```

### Task 7 : les textes, relus par Raji avant écriture

**Files:**
- Create: `Niches/arbre-a-chat/SEO — textes de collection (2026-11-08).md` (copie du fichier du 13/10, puis édition)
- Create: `Niches/arbre-a-chat/build-theme/seo_meta_2026-11-08.json`
- Modify: `Niches/arbre-a-chat/SEO — Carte mots-clés.md` (nouveau § 7 quater)

- [ ] **Step 1 : les trois textes**

Pour `arbres-a-chat`, `griffoirs`, `arbres-muraux` : la description actuelle (46, 31 et 23 mots, relue par l'API) devient le début de la zone `<!-- intro -->`, suivie du premier bloc H2 du texte du 13/10 (157, 182 et 91 mots) ; viser 150 à 200 mots ; sur `arbres-muraux`, compléter avec le début du bloc « Parcours mural chat » ; le bloc déplacé disparaît de `<!-- debut -->…<!-- fin -->`. Sur `griffoirs`, réécrire pour que « griffoir pour chat » et « griffoir chat » totalisent au moins 6 occurrences contre 4 pour « griffoir mural », sans ajouter un mot sur le catalogue. Les quatre questions de FAQ ne bougent pas.

- [ ] **Step 2 : le JSON des titles et metas**

```json
{"collections": {
  "arbres-a-chat": {"title": "Arbre à chat en sisal, du 72 au 256 cm de haut", "description": "<150 à 160 car, reprend la meta actuelle en remplaçant « au 184 cm » par « au sol-plafond de 256 cm »>"},
  "griffoirs": {"title": "Griffoir chat : mural, en sisal ou sur pied | Chateliers", "description": "<la meta actuelle coupée à 160 car au plus, sans la dernière phrase>"},
  "arbre-a-chat-sol-plafond": {"title": "Arbre à chat sol-plafond jusqu'à 256 cm", "description": "<meta actuelle, 152 car>"},
  "hamac-chat": {"title": "Hamac pour chat : mural, radiateur ou fenêtre", "description": "<meta actuelle (131) complétée à 150 à 160 car avec la description de la collection>"},
  "niche-pour-chat": {"title": "Niche pour chat d'intérieur : cabanes et abris", "description": "<meta actuelle (120) complétée à 150 à 160 car>"}
}}
```

Run: `python3 build_seo_meta.py --source seo_meta_2026-11-08.json --dry-run`
Expected: `5 ecriture(s) prevue(s), 0 refus`.

- [ ] **Step 3 : la carte**

Ajouter à `SEO — Carte mots-clés.md` un « ## 7 quater. Titles du 2026-11-08 » : une ligne par collection (ancien title, nouveau, motif), la décision de garder le suffixe sur les articles, le title d'accueil « Chateliers : arbres à chat, griffoirs et parcours muraux ».

- [ ] **Step 4 : relecture de Raji**

Lui remettre le fichier texte et le JSON. Rien ne s'écrit avant son OK sur ces deux fichiers. Commit après OK :

```bash
git add "Niches/arbre-a-chat/SEO — textes de collection (2026-11-08).md" Niches/arbre-a-chat/build-theme/seo_meta_2026-11-08.json "Niches/arbre-a-chat/SEO — Carte mots-clés.md"
git commit -m "docs(chateliers): textes de collection 2026-11-08, intro et FAQ, titles relus"
```

### Task 8 : écrire les données

**Files:** aucun fichier, écritures Admin API.

- [ ] **Step 1 : à blanc puis réel**

Run: `python3 poser_textes_collection.py --source "../SEO — textes de collection (2026-11-08).md" && python3 poser_textes_collection.py --source "../SEO — textes de collection (2026-11-08).md" --ecrire`
Expected: trois collections, pour chacune `description avant N mots, après 150 à 200`, `texte_seo avant 590 à 656, après = avant moins l'intro`, `faq 4 questions`.

- [ ] **Step 2 : titles et metas**

Run: `python3 build_seo_meta.py --source seo_meta_2026-11-08.json`
Expected: `5 ressource(s) ecrite(s)`.

- [ ] **Step 3 : harnais sur l'aperçu, trois collections**

Run: `for h in arbres-a-chat griffoirs arbres-muraux; do python3 verif_collection_seo.py --theme $(cat .apercu-2026-11-08) --url https://chateliers.com/collections/$h; done`
Expected: tout OK sur les trois, dont `faqpage present et egal aux h3` et `intro 150 a 200 mots sous le h1`.

- [ ] **Step 4 : frontpage hors canal**

Run: une requête `publications(first:5){nodes{id name}}` pour l'id « Online Store », puis `publishableUnpublish(id: <gid collection frontpage>, input: [{publicationId: <id>}])` ; retour arrière : `publishablePublish`. Expected: `userErrors: []`, puis `curl -s https://chateliers.com/collections/frontpage -o /dev/null -w "%{http_code}"` → `404`. Le sitemap se régénère plus tard, à recontrôler à la tâche 9.

### Task 9 : GO de Raji, bascule sur le MAIN, accueil, contrôle final

- [ ] **Step 1 : remettre l'aperçu à Raji**

URL : `https://chateliers.com/collections/arbres-a-chat?preview_theme_id=<APERCU>` (le cookie se pose à la première visite). Lui demander un GO explicite. Rien ne se pousse sur le MAIN avant.

- [ ] **Step 2 : thèmes voisins**

Run: `python3 publier_theme.py --liste`
Expected: aucun thème UNPUBLISHED modifié depuis moins d'un jour hors l'aperçu ; sinon prévenir sa session avant de pousser.

- [ ] **Step 3 : pousser sur le MAIN et vérifier la page servie**

Run: `python3 pousser_sections.py sections/ch-collection-generique.liquid sections/ch-article.liquid sections/ch-accueil.liquid sections/ch-header.liquid snippets/ch-schema.liquid snippets/ch-carte-guide.liquid && sleep 30 && curl -s https://chateliers.com/collections/arbres-a-chat | grep -c "ch-coll-suite"`
Expected: `1`. Si `0`, repousser le même fichier et recontrôler (constat du 18/09).

- [ ] **Step 4 : geste de Raji, title d'accueil**

Boutique en ligne → Préférences → Titre de la page d'accueil : « Chateliers : arbres à chat, griffoirs et parcours muraux » ; meta description : la phrase actuelle si elle tient en 150 à 160 caractères et sans « en bois », sinon « Arbres à chat, griffoirs et parcours muraux en sisal, pensés pour rester dans le salon. Chaque fiche publie les cotes du fournisseur et son calcul de stabilité. » Expected après enregistrement : `curl -s https://chateliers.com/ | grep -o "<title>[^<]*"` commence par « Chateliers ».

- [ ] **Step 5 : harnais complet sur le live**

Run: `python3 verif_collection_seo.py --url https://chateliers.com/ && for h in arbres-a-chat griffoirs arbres-muraux hamac-chat; do python3 verif_collection_seo.py --url https://chateliers.com/collections/$h; done && python3 verif_collection_seo.py --url https://chateliers.com/blogs/conseils/combien-de-m2-pour-un-chat-en-appartement && python3 seo_audit.py --check all && python3 verif_gmc_theme.py --live`
Expected: tout vert sur le harnais ; `seo_audit --check meta` peut encore lister des titles d'articles au-dessus de 60, décision de Raji.

- [ ] **Step 6 : demandes d'indexation et consignation**

Run: `GSC_AUTHUSER=1 python3 ../../../_Scripts/gsc_indexer.py https://chateliers.com/ https://chateliers.com/collections/arbres-a-chat https://chateliers.com/collections/griffoirs https://chateliers.com/collections/arbres-muraux`
Expected: quatre « Indexation demandée » ou « déjà en file ». Puis une ligne datée au `🗂️ DASHBOARD.md` et au § 7 de l'analyse du 08/11 ; remesure GSC des trois collections le 06/12 avec le relevé déjà prévu.

- [ ] **Step 7 : commit final**

```bash
git add "🗂️ DASHBOARD.md" "Niches/arbre-a-chat/Analyse volume attendu contre obtenu, Chateliers (2026-11-08).md" Niches/arbre-a-chat/build-theme/.apercu-2026-11-08
git commit -m "docs(chateliers): correctifs on-page en ligne, aperçu et contrôles consignés"
```
