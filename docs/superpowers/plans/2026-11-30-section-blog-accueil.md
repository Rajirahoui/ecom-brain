# Section blog sur l'accueil — plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans (exécution native : Raji ne veut pas de sous-agents pour la production). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ajouter sous le texte SEO de l'accueil de le-tabouret-de-bar.com une section qui montre les 3 derniers articles du blog, puis la mettre en ligne.

**Architecture:** Une section Liquid écrite à la main (`theme-src/manuel/sections/tb-blog-accueil.liquid`, styles dans un `<style>` de la section), branchée dans `manuel/templates/index.json` après `tb_texte_seo`. En ligne, on part du `templates/index.json` du thème MAIN (il porte les réglages faits dans l'éditeur) et on y insère seulement la nouvelle entrée.

**Tech Stack:** Liquid Online Store 2.0, pytest (`_Scripts/test_tb_theme_build.py`), GraphQL Admin (`_Scripts/shopify_admin.py`).

**Spec:** `docs/superpowers/specs/2026-11-30-section-blog-accueil-design.md`

## Global Constraints
- H2 : « Nos conseils pour choisir votre tabouret de bar », sans lien, sans texte dessous.
- 3 articles de `blogs.actualites`, les plus récents, hors handles déjà liés par l'accueil.
- Carte : image non cliquable, date, H3 non cliquable, résumé, un seul lien « Lire le guide ».
- CTA : `<a class="btn btn-noir" href="/blogs/actualites">Voir tous nos guides</a>`.
- Aucun lien en double sur l'accueil, « tabouret de bar » dans chaque Hn, aucun H2 cliquable, CTA noirs.

## Review Focus
- Un article lié ailleurs sur l'accueil (90 cm, 110 cm, « Quelle hauteur choisir ? ») ne doit pas réapparaître dans la section → test : défaut du réglage = handles liés par les autres sections actives.
- Article sans image → la carte s'affiche sans trou (pas d'`<img>` vide).
- Blog vide ou introuvable → la section ne s'affiche pas (pas de H2 orphelin).
- Moins de 3 articles disponibles après exclusion → la grille montre ceux qui restent.
- `index.json` en ligne réécrit avec un commentaire d'en-tête Shopify → on l'enlève avant `json.loads`, sans toucher aux autres réglages.

---

### Task 1: Section et tests

**Files:**
- Create: `Niches/tabouret-de-bar/theme-src/manuel/sections/tb-blog-accueil.liquid`
- Modify: `Niches/tabouret-de-bar/theme-src/manuel/templates/index.json` (entrée `tb_blog_accueil` après `tb_texte_seo`)
- Test: `_Scripts/test_tb_theme_build.py`

- [ ] Tests rouges : `test_accueil_section_blog_apres_le_texte_seo`, `test_accueil_section_blog_un_lien_par_carte_et_cta_noir`, `test_accueil_section_blog_exclut_les_articles_deja_lies`, `test_accueil_section_blog_rien_sans_article` ; `test_construire_accueil_complet` passe à 18 sections.
- [ ] `python -m pytest -q _Scripts/test_tb_theme_build.py` → échecs attendus.
- [ ] Écrire la section (réglage texte `exclus`, boucle `limit` manuelle à 3).
- [ ] `python -m pytest -q _Scripts/test_tb_*.py` → tout vert.

### Task 2: Mise en ligne
- [ ] Jeton (`SHOPIFY_ENV_FILE=~/.shopify-tabouret.env bash _Scripts/shopify_token.sh`), `assert_shop`.
- [ ] `themeDuplicate` du MAIN `212593967429` → copie « Accueil : section blog (30-11) ».
- [ ] Sur la copie : pousser la section, puis l'`index.json` du MAIN + l'entrée `tb_blog_accueil`.
- [ ] Aperçu `?preview_theme_id=` PC et mobile (Chrome, `vitrine_html.mjs`) : 3 cartes, aucun lien en double, Hn.
- [ ] `themePublish` de la copie (accord de Raji du 30/11), vérifier l'accueil en ligne.
- [ ] Trace : `📜 Journal sessions`, `Niches/tabouret-de-bar/_index.md`.
