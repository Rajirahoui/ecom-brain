# Textes SEO des 58 collections — plan d'exécution

> **Pour les agents :** sous-skill requis : superpowers:executing-plans (exécution native, sans sous-agent : préférence durable de Raji). Les étapes sont en cases à cocher.

**But :** pour chaque collection, écrire puis mettre en ligne :
- un texte court sous le H1 ;
- un texte long replié sous la grille de produits ;
- le title et la meta description.

**Architecture :**
- Une source Markdown par collection, dans `Niches/tabouret-de-bar/collections-seo/`.
- Un script Python la contrôle, puis pousse :
  - `descriptionHtml` ;
  - `seo` ;
  - les metafields `tbar.texte_bas` et `tbar.texte_bas_bouton`.
- La section du thème affiche le bloc du bas dans un `<details>`.

**Outils :** Python 3 (`openpyxl`, `pytest`), GraphQL Admin Shopify via `_Scripts/shopify_admin.py`, Liquid.

**Spec :** `docs/superpowers/specs/2026-11-13-tabouret-collections-seo-design.md`

## Contraintes globales

- Intro : texte visible de 140 à 260 caractères, mot-clé dans la 1re phrase, 1 ou 2 `<strong>`.
- Corps :
  - 220 à 400 mots ;
  - exactement 1 H2, de 2 à 4 H3, aucun autre niveau ;
  - le mot-clé de la collection dans chaque Hn.
- `<strong>` sur la page (intro + corps) : de 5 à 9, aucun en double, casse et accents ignorés.
- Liens :
  - de 1 à 4 vers `/collections/<handle connu>` ou `/collections/all` ;
  - dont obligatoirement la collection suivante de la même colonne du menu, en boucle fermée.
- Mots sémantiques : au moins 6 des 12 de la ligne de l'onglet « Sémantique » (accents ignorés).
- Titre SEO : 60 caractères au plus, avec le mot-clé. Meta description : de 110 à 155 caractères.
- Bouton : il porte le mot-clé et ne contient aucune balise.
- Texte interdit : « livraison », « gratuit », « garantie », « fait main », `[`, `data-start`.
- Aucun Hn identique sur deux collections, ni identique à un Hn de l'accueil (§ 3 de `SEO — Accueil.md`).
- Chaque texte est écrit à part. Angle chaise : dossier, confort, repas. Angle tabouret : assise, hauteur, usage, matière.

## Points à surveiller à la revue

1. **Pousser tout le thème écraserait les photos choisies dans l'éditeur** (`templates/index.json`). Ne pousser que `sections/tb-collection.liquid` et `assets/tb-commun.css`.
2. **Mot-clé accordé** (« tabourets de bar noirs », « chaises hautes de bar ») : un titre correct doit passer. Test `test_titre_mot_cle_accorde`.
3. **Collection sans metafield** : la page ne doit afficher ni bouton ni `<details>` vide. Test `test_section_sans_metafield_rien`.
4. **Accents ou apostrophe typographique** dans les mots sémantiques (« d’assise ») : ils doivent être reconnus. Test `test_semantique_apostrophe`.
5. **Relance du script** : renvoyer une collection déjà poussée ne doit rien dupliquer. `metafieldsSet` et `collectionUpdate` sont idempotents par nature. Vérification à l'étape 4.4.

---

### Tâche 1 : script de contrôle et d'envoi

**Fichiers :**
- Créer : `_Scripts/tb_collections_seo.py`
- Test : `_Scripts/test_tb_collections_seo.py`

**Interfaces produites :**
- `Source` (dataclass) : `handle`, `seo_titre`, `seo_description`, `intro`, `bouton`, `corps` (tous `str`, Markdown réduit).
- `lire_source(p: Path) -> Source`. L'en-tête YAML simple est écrit `cle: "valeur"`, et le corps suit le second `---`.
- `md_vers_html(md: str) -> str`. Il gère `## `, `### `, les paragraphes, `**x**` → `<strong>x</strong>` et `[a](u)` → `<a href="u">a</a>`.
- `porte_mot_cle(texte: str, handle: str) -> bool`. Il vérifie deux choses, sur un texte normalisé (minuscules, sans accents, apostrophes unifiées) :
  - la base `tabouret(s)( hauts?)? de bar` ou `chaise(s)( hautes?)? de bar` est présente ;
  - chaque attribut du handle est présent. L'attribut est le handle privé de sa base, moins les mots `et`, `en`, `avec` et `cm`, avec le `e` ou le `s` final retiré. `sans-dossier` reste « sans dossier ».
- `lire_semantique() -> dict[str, list[str]]` lit le xlsx, onglet « Sémantique », colonne D découpée sur « · ». La clé est le handle, via `sa.slug(colonne C)`.
- `suivante(handle: str) -> str` donne la collection suivante dans la colonne du menu, en boucle. L'ordre est celui de `tb_collections_menu.lire_collections()`.
- `controler(src: Source, sem: list[str]) -> list[str]` renvoie la liste des erreurs (vide si tout est bon).
- `controler_site(srcs: list[Source]) -> list[str]` contrôle les Hn en double entre collections et avec l'accueil.
- `pousser(srcs: list[Source]) -> None` envoie `collectionUpdate`, puis `metafieldsSet` (type `multi_line_text_field` pour `texte_bas`, `single_line_text_field` pour `texte_bas_bouton`).
- CLI : `python -I _Scripts/tb_collections_seo.py [handles…] [--push]`. Sans handle, le script prend toutes les sources présentes.

- [ ] **1.1 Écrire les tests qui échouent.** Chacun a sa fixture `Source` en ligne :
  - `test_md_vers_html` : `"## A\n\nTexte **b** [c](/collections/all)"` donne `"<h2>A</h2><p>Texte <strong>b</strong> <a href=\"/collections/all\">c</a></p>"` ;
  - `test_titre_mot_cle_accorde` : `porte_mot_cle("Des tabourets de bar noirs pour une cuisine blanche", "tabouret-de-bar-noir")` est vrai ; `porte_mot_cle("Quel bois choisir ?", "tabouret-de-bar-bois")` est faux ; `porte_mot_cle("Chaises hautes de bar en rotin", "chaise-de-bar-rotin")` est vrai ; `porte_mot_cle("Tabouret de bar 65 cm ou 75 cm ?", "tabouret-de-bar-65-cm")` est vrai ;
  - `test_semantique_apostrophe` : un corps qui contient « hauteur d'assise » compte le mot « hauteur d’assise » ;
  - `test_controle_ok` : une source valide renvoie `[]` ;
  - `test_controle_erreurs` : chaque règle des contraintes globales, cassée une à une, produit une erreur qui la nomme (intro trop courte, H3 sans mot-clé, `<strong>` en double, lien vers une collection inconnue, collection suivante non liée, « livraison », titre SEO de 61 caractères) ;
  - `test_controle_site_doublon` : deux sources avec le même H3 → 1 erreur ; un H2 égal à « Quelle hauteur de tabouret de bar choisir ? » → 1 erreur ;
  - `test_suivante_boucle` : `suivante("chaise-de-bar-velours") == "chaise-de-bar"` et `suivante("tabouret-de-bar-bois") == "tabouret-de-bar-industriel"`.
- [ ] **1.2 Lancer** `python -I -m pytest _Scripts/test_tb_collections_seo.py -q`. Attendu : échec, le module est introuvable.
- [ ] **1.3 Écrire `_Scripts/tb_collections_seo.py`** selon les interfaces. Les Hn de l'accueil sont lus dans `Niches/tabouret-de-bar/theme-src/build/sections/*.liquid` (balises `<h1>` à `<h4>`).
- [ ] **1.4 Relancer les tests.** Attendu : tout passe.
- [ ] **1.5 Commit** : `git add _Scripts/tb_collections_seo.py _Scripts/test_tb_collections_seo.py`, message `tabouret : contrôle et envoi des textes SEO de collection`.

### Tâche 2 : bloc du bas dans la section collection

**Fichiers :**
- Modifier : `Niches/tabouret-de-bar/theme-src/manuel/sections/tb-collection.liquid`
- Modifier : `Niches/tabouret-de-bar/theme-src/manuel/assets/tb-commun.css`
- Test : `_Scripts/test_tb_theme_build.py` (ajout)

**Interfaces consommées :** les metafields `tbar.texte_bas` (HTML) et `tbar.texte_bas_bouton` (texte) de la tâche 1.

- [ ] **2.1 Tests qui échouent :**
  - `test_section_collection_bloc_bas` : le fichier contient `collection.metafields.tbar.texte_bas`, un `<details class="tb-coll-seo">` placé après `endpaginate`, un `<summary>` sans balise `<h` ;
  - `test_section_sans_metafield_rien` : le `<details>` est entouré d'un `if collection.metafields.tbar.texte_bas != blank`.
- [ ] **2.2 Lancer** : échec attendu.
- [ ] **2.3 Ajouter le bloc** après `{%- endpaginate -%}`. Ajouter le CSS `.tb .tb-coll-seo` :
  - largeur de 760 px au plus, centrée, texte aligné à gauche ;
  - `summary` en bouton noir, comme les autres CTA ;
  - H2 et H3 dans la police de titre.
- [ ] **2.4 Relancer** `python -I -m pytest _Scripts/test_tb_theme_build.py -q`. Attendu : tout passe.
- [ ] **2.5 Pousser les 2 fichiers seulement.** `python -I _Scripts/tb_theme_build.py` (sans `--push`) reconstruit `build/`. Ensuite, `sa.upsert_theme_files(THEME_ID, {…les 2 fichiers de build/…})`. Ne pas pousser `templates/index.json`.
- [ ] **2.6 Commit.**

### Tâche 3 : les textes, par lots (6 lots)

Lots, dans l'ordre du menu :
- L1 : collections 1 à 10 ;
- L2 : 11 à 21 ;
- L3 : 22 à 32 ;
- L4 : 33 à 42 ;
- L5 : 43 à 50 ;
- L6 : 51 à 58.

Pour chaque lot :

- [ ] **3.x.1 Écrire** une source `Niches/tabouret-de-bar/collections-seo/<handle>.md` par collection, avec :
  - la ligne de l'onglet « Sémantique » (mots, questions, noms propres, mots des clients) ;
  - les chiffres des seules fiches de la collection (`scratchpad/coll-produits.txt`, `produits-specs.txt`).
- [ ] **3.x.2 Contrôler** : `python -I _Scripts/tb_collections_seo.py`. Attendu : `0 erreur`. Le contrôle du site porte sur toutes les sources écrites.
- [ ] **3.x.3 Pousser** : `SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python -I _Scripts/tb_collections_seo.py <handles du lot> --push`. Attendu : `poussé` pour chaque handle, sans erreur utilisateur (`userErrors`).
- [ ] **3.x.4 Vérifier sur la vitrine** (Chrome 9260, `scratchpad/temu/entrer-vitrine.mjs`) deux collections du lot :
  - 1 seul H1 ;
  - les Hn attendus ;
  - le `<details>` qui s'ouvre ;
  - les `<strong>` ;
  - le rendu à 1440 et 390 px.
- [ ] **3.x.5 Commit** : sources et journal.

### Tâche 4 : clôture

- [ ] **4.1** Écrire `Niches/tabouret-de-bar/SEO — Collections.md` : la méthode, les contrôles, la liste des 58 H2 et H3. Aucun lien wiki hors du cerveau.
- [ ] **4.2** Mettre à jour le journal `📜 Journal sessions.md` et la mémoire `reprise-session.md`.
- [ ] **4.3** `python -I -m pytest _Scripts/test_tb_collections_seo.py _Scripts/test_tb_theme_build.py -q`. Attendu : tout passe.
- [ ] **4.4** Relancer `--push` sur une collection, puis relire ses metafields par GraphQL. Attendu : un seul `tbar.texte_bas`, avec un contenu identique.
