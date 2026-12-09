# Lot 2, articles natifs DE, NL, EN-AU : plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** trois articles écrits nativement, indexés seulement dans leur langue : DE « geschenk zur geburt » sur /de-de et /de-lu, NL « kraamcadeau » sur /nl-nl et /nl-be, EN « baby shower gift ideas » sur /en-au.

**Architecture :** un blog Shopify par langue (`ratgeber`, `advies`, `guides`) dont le contenu par défaut est la langue native : rien à traduire, et le thème n'indexe un blog que dans sa langue. `gate_articles.py` et `envoyer_articles.py` prennent `--langue` (défaut `fr`, comportement actuel inchangé) ; constantes de langue dans une table `LANGUES`. Le thème préfixe les liens internes du corps par `routes.root_url`, pour que /de-lu lie /de-lu.

**Tech :** Python 3 (auto-runners `python3 tests/test_*.py`), Admin GraphQL 2026-10 (`boutique.py`), Liquid, Chrome debug 9222 (PAA Google), sous-agents Sonnet pour la rédaction.

**Spec :** `Niches/doudou-peluche/Design, 6 marchés et SEO multilingue (2026-12-08).md` § Lot 2. Décisions de construction prises ici (Raji a délégué le 09/12 : « fais tout ça toi-même »).

## Global Constraints

- « Trois articles natifs : DE autour de « geschenk zur geburt », NL autour de « kraamcadeau », EN-AU autour de « baby shower gift ideas ». Mêmes contrôles que les articles français (`gate_articles.py` adapté par langue). »
- Format long : 1 200 à 1 700 mots, 1 tableau, encarts `cl-rep`, `cl-ret`, `cl-toc`, un `[[PRODUIT]]`, 2 à 6 `<strong>`, H3 jamais seul, FAQ = questions PAA Google verbatim (au moins 4).
- HALAL : zéro chiffre, avis ou témoignage inventé ; aucune statistique ; aucun prix dans le corps ; aucune affirmation de conformité (EN 71, CE, ACCC) ni d'âge (« ab Geburt », « vanaf de geboorte », « from birth » compris) ; zéro tiret cadratin ; aucune femme sur l'image.
- Voix du BRIEF § 0 ; de « Sie », nl « je », en australien.
- Une niche, un store : `016bth-kb.myshopify.com`, `verifier_boutique` avant toute écriture.

## Review Focus

- Article servi à la racine française (`/blogs/ratgeber/x`) : contenu allemand sous `lang=fr`, doit être `noindex` (test `test_blog_indexe_seulement_dans_sa_langue`).
- Lien interne du corps lu depuis /de-lu : doit mener à /de-lu, pas à la racine ni à /de-de (test `test_liens_du_corps_gardent_la_langue`).
- Handle de collection non traduit dans un lien (`/collections/cadeau-naissance` sous /de-de) : 301, refusé par le gate (contrôle des liens servis).
- Accueil traduit : montre les articles du blog de sa langue, jamais les français (test `test_accueil_montre_le_blog_de_sa_langue`).
- Articles français : comportement inchangé avec `--langue` absent (suite `--negatif` du gate verte).

---

### Task 1 : Thème, un blog par langue

**Files :** Modify `theme/snippets/cl-meta.liquid`, `theme/sections/cl-guides.liquid`, `theme/sections/cl-article.liquid`. Test `tests/test_theme.py`.

**Interfaces :** Produces les handles de blog `ratgeber` (de), `advies` (nl), `guides` (en), `conseils` (fr) ; tout autre blog compte comme fr.

- [ ] **Step 1 : tests rouges** dans `tests/test_theme.py` : `test_blog_indexe_seulement_dans_sa_langue` (cl-meta : les quatre handles apparaissent, `noindex` posé quand la langue du blog diffère de `request.locale.iso_code`, sur `article` et `blog`) ; `test_accueil_montre_le_blog_de_sa_langue` (cl-guides choisit le blog selon `request.locale.iso_code`, n'exige plus `== 'fr'`) ; `test_liens_du_corps_gardent_la_langue` (cl-article remplace `href="/` par un préfixe tiré de `routes.root_url`). Remplace `test_articles_francais_hors_des_autres_langues`.
- [ ] **Step 2 : rouge vérifié**, `python3 tests/test_theme.py`.
- [ ] **Step 3 : code.** Un `case` blog.handle → langue dans cl-meta et cl-guides ; dans cl-article, `assign racine_href = 'href="' | append: routes.root_url | append: '/' | replace: '//', '/'` puis `| replace: 'href="/', racine_href` (à la racine, inchangé).
- [ ] **Step 4 : vert**, `theme check` sans erreur, push des trois fichiers (`upsert.py --rapatrie`), racine FR relue : un article français garde ses liens `/collections/...`.
- [ ] **Step 5 : commit.**

### Task 2 : Gate et envoi par langue

**Files :** Modify `outils/gate_articles.py`, `outils/envoyer_articles.py`. Create `tests/test_articles_langues.py`.

**Interfaces :** Produces `LANGUES: dict[str, dict]` (clés `dossier`, `h2_paa`, `mots_bannis`, `pivot`, `liens_externes`, `prefixe`), `chemins(langue) -> (Path manifeste, Path dossier des corps)`, `controler_corps(html, refus, forme="long", langue="fr")`, `controler_liens_servis(langue, liens, refus_par_handle)`. CLI `--langue fr|de|nl|en`.

- [ ] **Step 1 : tests rouges** : `chemins("fr") == (articles/manifeste.json, articles)` et `chemins("de") == (articles/de/manifeste.json, articles/de)` ; `controler_corps` en `de` refuse « ab Geburt », « Zertifikat », « 29,90 € », « 40 % » et un H2 PAA français ; en `en` refuse « from birth » et « $49 » ; en `fr`, l'`--negatif` existant reste vert.
- [ ] **Step 2 : rouge vérifié.**
- [ ] **Step 3 : code.** `LANGUES` : `h2_paa` fr « Les questions que Google pose », de « Die Fragen, die Google stellt », nl « De vragen die Google stelt », en « The questions Google asks » ; préfixes de/nl/en = `/de-de`, `/nl-nl`, `/en-au`. Hors fr : tout montant (€, euro, $, AUD), tout « % » et tout nombre suivi d'une durée (Monate, Wochen, Stunden, Jahre ; maanden, weken, uur, jaar ; months, weeks, hours, years) sont refusés ; aucun lien externe ; liens internes vérifiés sur la page servie `https://calinuage.com<prefixe><lien>` (200 exigé, 301 refusé : handle non traduit). Envoi : blog créé s'il manque (`blog_titre` du manifeste), corps lu dans `articles/<langue>/`, image dans `articles/`.
- [ ] **Step 4 : vert** (`tests/test_articles_langues.py`, `gate_articles.py --negatif`).
- [ ] **Step 5 : commit.**

### Task 3 : Questions PAA

**Files :** Create `_donnees/paa/paa-langues-2026-12-09.json` (format des fichiers existants : `{requête: {"q", "paa": [...]}}`).

- [ ] **Step 1 :** Chrome debug, une recherche par marché : google.de `hl=de&gl=de` « geschenk zur geburt », google.nl `hl=nl&gl=nl` « kraamcadeau », google.com.au `hl=en&gl=au` « baby shower gift ideas » ; questions « Ähnliche Fragen » / « Mensen vragen ook » / « People also ask » relevées verbatim, dépliées une fois pour en avoir 6 ou plus. Captcha : arrêt, Ubersuggest `keyword_suggestions` en questions à la place, noté.
- [ ] **Step 2 : commit** du fichier.

### Task 4 : Rédaction et contrôle

**Files :** Create `articles/{de,nl,en}/manifeste.json` et un corps HTML par langue.

- [ ] **Step 1 :** manifestes : `blog`/`blog_titre` (`ratgeber` « Ratgeber », `advies` « Advies », `guides` « Guides »), `auteur` « Raji R. », une fiche (handle natif sans accent, titre avec le mot-clé, `title_tag` ≤ 60, `description_tag` ≤ 155, `resume`, `tags`, `image` = une une française déjà validée, regardée à l'œil, `alt` natif, `produit_encart`, `collection` handle français, `format` « long »).
- [ ] **Step 2 :** trois sous-agents Sonnet en parallèle, un par langue, avec : article modèle `articles/idee-cadeau-naissance.html` (structure, pas texte), règles du gate de la langue, questions PAA de la tâche 3, grappe de mots-clés du design, handles traduits des collections (`i18n/mots_cles.py`), voix du BRIEF.
- [ ] **Step 3 :** `python3 outils/gate_articles.py --langue <l>` à 0 refus pour chacune (corrections par moi).
- [ ] **Step 4 : commit.**

### Task 5 : Mise en ligne et vérification

- [ ] **Step 1 :** `python3 outils/envoyer_articles.py --langue <l> --publier` pour de, nl, en.
- [ ] **Step 2 :** pages servies (cdp_headless) : /de-de, /de-lu, /nl-nl, /nl-be, /en-au : `lang` juste, pas de `noindex`, liens du corps préfixés et en 200, zéro mot français, 390 px sans débordement ; /blogs/ratgeber/<h> à la racine : `noindex` ; accueil traduit : la carte de l'article natif.
- [ ] **Step 3 :** fiche niche (`taches`), DASHBOARD, Journal ; commit.
