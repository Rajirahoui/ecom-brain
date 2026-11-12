# Le Tabouret de Bar : build du thème et sourcing de nuit — plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** mettre en place sur `nkzpcw-1y.myshopify.com` le méga-menu, la page d'accueil et la fiche produit **à l'identique des maquettes**. En parallèle, sourcer sur Temu les bons tabourets de bar, et faire pour chacun un carrousel de 9 images et une fiche SEO.

**Architecture :**
- Copie du thème Horizon. On y ajoute des sections maison préfixées `tb-`, qui reprennent le HTML et le CSS des maquettes avec les mêmes tokens.
- Méga-menu = menu `main-menu` imbriqué sur 3 niveaux, rendu par `tb-header`.
- Les photos provisoires sont téléversées dans Fichiers et choisies dans les réglages des sections : Raji les remplace dans l'éditeur de thème.
- Écritures par l'Admin GraphQL (`themeFilesUpsert`, `menuUpdate`, `collectionCreate`, `productCreate`), avec le jeton de `~/.shopify-tabouret.env`.

**Tech Stack :** Liquid (Online Store 2.0), Admin GraphQL 2025-10, Python 3.12 (scripts), Codex CLI (images), Chrome CDP 9251 (Temu).

**Spec :**
- maquettes `Niches/tabouret-de-bar/maquette-src/accueil-v2.html` et `fiche-produit-v1.html`, avec leurs captures ;
- méga-menu : onglet « Collections » de `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx` (58 collections en 6 colonnes) ;
- sémantique : onglet « Sémantique » ;
- règles des carrousels : mémoire `carrousel-tabouret-schema-regles`.

## Global Constraints

- Palette A, et rien d'autre : `--blanc:#FFFFFF; --creme:#F2F1E7; --noir:#171717; --gris:rgba(23,23,23,.62); --trait:rgba(23,23,23,.16)`.
- Polices des maquettes : Tenor Sans (titres), DM Sans (texte), Gloock (logo « Tabouret »). **Elles sont auto-hébergées dans `assets/`, pas chargées depuis Google**, pour le RGPD.
- Les photos provisoires sont celles des maquettes (Maison Pavane, Monde du Tabouret). Raji les remplacera. Elles sont listées dans `Build — reste manuel.md` comme **bloquantes avant le retrait du mot de passe**.
- Produits en `DRAFT`, boutique sous mot de passe : on ne touche jamais au mot de passe.
- `get-shop-info` avant toute écriture, et le domaine doit valoir `nkzpcw-1y.myshopify.com`.
- Pas de faux avis, pas de compteur, pas de prix barré. Les blocs « avis » et « photos clients » restent cachés, comme dans les maquettes.
- Carrousels : slide 2 de dos en trois-quarts arrière, aucune slide pivot, avis de Chirine D. avec la ligne « Avis sur le tabouret en velours marron », cotes en chiffres seuls, jamais d'argument sans preuve.
- Fiche : carrousel et description, toujours les deux.

## Décisions prises sans Raji (il dort ; à relire au réveil)

1. **Le menu reprend les 5 entrées de la maquette :**
   - « Tabourets de bar » : méga-panneau de 5 colonnes (matière 11, fonction 7, couleur 11, style 5, usage 3) ;
   - « Chaises de bar » : méga-panneau de 3 colonnes, avec les 21 collections ;
   - « Hauteurs » : 65 cm et réglable, pour les tabourets comme pour les chaises ;
   - « Styles » : les 5 styles, plus chaise design et chaise scandinave ;
   - « Guide des hauteurs » : ancre `/#hauteurs`.
2. **58 collections créées vides**, publiées sur la boutique en ligne (cachée derrière le mot de passe) : un lien du menu ne doit jamais donner une 404. Le texte d'intro viendra à l'étape 7.
3. **Le travail se fait sur une copie d'Horizon**, publiée à la fin si tout est vérifié. L'Horizon d'origine reste en sauvegarde, non publiée.
4. **Produits** en DRAFT, au **prix provisoire** = prix fournisseur × 2,5 arrondi à ,90, avec le tag `prix-provisoire`. Le vrai prix se fixe à l'étape 3.
5. **Cartes produits de l'accueil** : un bloc avec un sélecteur de produit. Sans produit choisi, la carte de la maquette (photo, nom, prix provisoires) s'affiche en remplacement, et cette carte est listée comme bloquante.

## Review Focus

1. Le méga-menu sur mobile (tiroir et accordéons) : tout s'ouvre et se ferme, rien ne déborde à 360 px.
2. L'accent des titres et des handles (« Chaise de bar extérieur ») : le libellé garde son accent, le handle n'en a pas, et le lien répond 200.
3. Une section sans image choisie : rendu propre (fond crème), jamais une image cassée.
4. Une fiche produit avec une seule variante ou sans le metafield des cotes : les blocs vides disparaissent, aucun texte « [crochet] » ne s'affiche.
5. Le tag `prix-provisoire` et les cartes de remplacement restent visibles dans l'admin, et sont listés dans `Build — reste manuel.md`.

---

### Task 1 : outillage Admin API

**Files :** créer `_Scripts/shopify_admin.py` et `_Scripts/test_shopify_admin.py`.

**Produces :**
- `gql(query:str, variables:dict|None=None) -> dict` : lève une erreur sur `errors` comme sur des `userErrors` non vides ;
- `slug(titre:str) -> str` : « Chaise de bar extérieur » donne `chaise-de-bar-exterieur` ;
- `upsert_theme_files(theme_id:str, files:dict[str,str]) -> None` : envoie par paquets de 10 ;
- `assert_shop() -> None` : vérifie que `myshopifyDomain == 'nkzpcw-1y.myshopify.com'`.

- [ ] Tests d'abord : `test_slug_accents_et_espaces`, `test_upsert_decoupe_par_paquets_de_10` (HTTP simulé), `test_gql_leve_sur_userErrors`. `python -m pytest _Scripts/test_shopify_admin.py` doit d'abord échouer, puis passer.
- [ ] Commit.

### Task 2 : thème de travail, polices et tokens

- [ ] `themeDuplicate` d'Horizon, nom « Le Tabouret de Bar — maquette ». ID noté dans `Niches/tabouret-de-bar/_index.md`.
- [ ] Télécharger les woff2 latin de Tenor Sans, DM Sans (300 à 800) et Gloock, puis `assets/tb-*.woff2`.
- [ ] `snippets/tb-tokens.liquid` : `@font-face` + `:root` (palette A, `--titre`, `--texte`, `--g`), rendu dans `layout/theme.liquid`.
- [ ] Vérification : relire le fichier par `theme { files }`.

### Task 3 : collections et menu

- [ ] Script `_Scripts/tb_collections_menu.py`. Il lit l'onglet « Collections » et crée les 58 collections sans doublon (par handle), puis les publie sur la boutique en ligne.
- [ ] Il construit `main-menu` sur 3 niveaux selon la décision 1 (`menuUpdate`, schéma vérifié dans la doc avant).
- [ ] Vérification : 58 handles relus, et `menu.items` qui correspond au plan.

### Task 4 : en-tête, méga-menu et pied de page

- [ ] `sections/tb-header.liquid` : bandeau d'annonce, logo à 3 étages, navigation, méga-panneau au survol et au focus, tiroir mobile en accordéons. On reprend le CSS de la maquette, et le menu est lu dans `linklists[section.settings.menu]`.
- [ ] `sections/tb-footer.liquid` : le pied de page de la maquette, menu `footer`.
- [ ] `sections/header-group.json` et `footer-group.json` pointent sur ces sections.

### Task 5 : photos provisoires

- [ ] Extraire les URL uniques des deux maquettes (47 + 24), puis `fileCreate` depuis l'URL. On obtient la table de correspondance URL → `shopify://shop_images/<nom>` dans `Niches/tabouret-de-bar/maquette-src/photos-provisoires.json`.

### Task 6 : page d'accueil

- [ ] Une section `tb-` par bloc visible de la maquette : 01 héros, 02 phrase, 03 mosaïque, 04 îlot, 05 coups de cœur, 06 hauteurs (`id="hauteurs"`), 07 manifeste, 08 styles, 10 annonce, 11 promesse, 12 zen, 14 FAQ, 15 texte SEO, 16 réassurance, 17 lettre d'information. Les sections 09 et 13 restent cachées.
- [ ] `templates/index.json` : ordre de la maquette, textes et photos de la maquette.

### Task 7 : produits

- [ ] Les 4 produits existants, plus ceux sourcés pendant la nuit, en DRAFT : 9 images du carrousel (nom = rôle), description de `fiches-produits/<slug>.md`, prix provisoire (décision 4), poids, tags couleur et matière.
- [ ] Chaque produit est ajouté aux collections qui lui correspondent.

### Task 8 : fiche produit

- [ ] Sections `tb-produit` (galerie en mosaïque et colonne collante, pastilles de couleur, bouton noir, réassurance, accordéons en cartes, bandeau défilant), `tb-hauteur-aide`, `tb-trois-etapes`, `tb-comparatif`, `tb-aimerez-aussi`, `tb-faq-produit`, et la barre d'achat collante.
- [ ] `templates/product.json`.

### Task 9 : vérification

- [ ] Playwright sur la prévisualisation, avec le mot de passe : accueil, fiche et 3 collections. Captures en 1440 et 390 px dans `Niches/tabouret-de-bar/screenshots/`, à comparer à `accueil-v2-*.jpg` et `fiche-produit-v1-*.jpg`.
- [ ] Les 58 liens du menu répondent 200, la console est sans erreur.
- [ ] Publication du thème de travail : un seul thème MAIN, Horizon d'origine conservé.

### Task 10 : sourcing de nuit, en boucle

Pour chaque tabouret Temu qui passe le filtre (au moins 4,5 étoiles, au moins 100 vendus, entrepôt local, dessin différent de ceux déjà faits, prix du lot au moins 50 €) :

- [ ] Relevé de la fiche et des avis : `refs/temu-<id>/`, `raw/avis-temu-<id>-<date>/`.
- [ ] Carrousel de 9 images, Codex en parallèle, chaque image contrôlée, rangé dans `assets/carrousels/<slug>-v1/`.
- [ ] Fiche SEO `fiches-produits/<slug>.md`. Elle contient :
  - le titre SEO, la meta description, le handle et les textes alternatifs ;
  - les mots sémantiques et les questions de la ou des pages de collection correspondantes (onglet Sémantique) ;
  - les verbatims du persona ;
  - les cotes du fournisseur.
- [ ] Ligne dans `fiches-produits/README.md`, puis produit DRAFT (Task 7).

### Task 11 : clôture

- [ ] `Niches/tabouret-de-bar/Build — reste manuel.md`, `_index.md`, `📜 Journal sessions.md`, mémoire `reprise-session`, commit.
