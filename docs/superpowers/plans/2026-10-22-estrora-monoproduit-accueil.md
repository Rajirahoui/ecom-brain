# Estrora monoproduit : ménage, Notre histoire et nouvel accueil — plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Estrora ne parle plus que de la table basse relevable : menus, pied de page, panier, cookies, pages et accueil.

**Architecture:** Les menus, les collections, les redirections et les pages sont des données de boutique : on les modifie par l'Admin API, effet immédiat sur le site en ligne. Tout le code et les gabarits passent sur la copie de thème `210343100746` (« Estrora — DA table basse »), jamais sur le thème en ligne `207213265226`. Raji publie la copie après avoir vu l'aperçu.

**Tech Stack:** Shopify Admin GraphQL (`Niches/luminaires/build-media/swap_galet_media.gql`), thème Horizon + blocs `estrora-*`, Liquid, CSS en fin de `assets/estrora.css`.

**Spec:** demande de Raji du 2026-10-22 dans la conversation : « supprime toutes les collections dans le hamburger et tout ce qui parle d'autre chose que la table basse, modifie Notre histoire, refais la page d'accueil : épurée et belle, les 2 vidéos, photos zoomées et texturées, même police que la fiche produit ». Raji a dit « vas-y » : pas de questions, on décide et on informe.

## Global Constraints

- Gate HALAL : aucun chiffre ni fait inventé. Seules mesures admises : 90 × 47,8 × 46 cm fermée, plateau levé à 61,7 cm (fiche `refs/temu-601102233034991/fiche.md` + images 06 et 07 validées). Vérins à gaz = « selon le constructeur ».
- Aucun nombre de clients, aucune note boutique, aucun avis sur l'accueil (décision du 2026-09-10).
- Texte sans signature IA : pas de tiret long, pas de « pas X, c'est Y », pas de phrase de friction. Un seul style de bouton (`e-btn e-btn--dark`).
- Aucun mot qui trahit le dropshipping, sauf la phrase de transparence « fabriquée par un atelier partenaire hors de l'Union européenne, expédiée sur commande » (HALAL > Brand).
- Jamais de vert. Palette, police (Newsreader + Albert Sans) et coins de 16 px déjà en place sur la copie : on ne les touche pas.
- Collections : dépubliées, pas effacées. Retour possible.
- Toute nouvelle règle CSS va dans une couche datée en fin de `assets/estrora.css`.
- Écrire le schéma d'un bloc avant le gabarit qui utilise ses nouveaux réglages (Shopify retire en silence une clé inconnue).

## Review Focus

- Mobile 390 px : le hero, les deux vidéos et la grille des gros plans tiennent sans défilement horizontal.
- La vidéo carrée garde son format 1:1 ; la vidéo 16:9 garde le sien. Aucune n'est rognée.
- La fiche produit garde sa vidéo de section après la modification du bloc `estrora-video`.
- Panier vide, plan du site, recherche : aucun mot de luminaire, aucun lien vers une collection dépubliée.
- Le titre de l'onglet et la meta description de l'accueil parlent de la table.

---

### Task 1 : Ménage des données de boutique (en ligne tout de suite)

**Files:** script `Niches/luminaires/build-theme/monoproduit_menage.py`, sauvegarde avant écriture dans `Niches/luminaires/produits/_sauvegardes/menage-monoproduit-2026-10-22.json`.

- [ ] Sauvegarder menus `main-menu` et `pied-boutique`, publications des 6 collections, corps des pages `notre-histoire`, `conditions-generales-de-vente`, `plan-du-site`.
- [ ] `main-menu` → un lien « La table basse relevable » vers `/products/table-basse-relevable-extensible-rangement`. Même chose pour `pied-boutique`.
- [ ] Dépublier de la boutique en ligne : `applique-murale`, `luminaires`, `suspension`, `plafonnier`, `lampadaire`, `abat-jour`.
- [ ] Redirections 301 vers `/` : les 6 collections et les 16 fiches luminaires en brouillon.
- [ ] CGV : la liste « Luminaires d'intérieur / Lampes et suspensions décoratives / Éclairage d'appoint et accessoires » devient « Mobilier de salon : table basse relevable et extensible avec rangement ».
- [ ] Plan du site : meta description sans « luminaires ».
- [ ] Vérifier : relire menus, publications et redirections par l'API.

### Task 2 : Notre histoire

- [ ] Réécrire le corps de `notre-histoire` (texte validé ci-dessous), image de la table fermée dans le salon au lieu de l'applique Silex 30.
- [ ] Vérifier le rendu : zéro mot de luminaire.

Texte : ouverture sur le dîner penché au-dessus d'une table basse ; « Un salon qui sert à tout » ; « Une seule table, trois positions » (61,7 cm, déplié, coffre) ; « Ce que nous faisons, concrètement » (mesures publiées, rien d'inventé, phrase de transparence) ; « Ce que vous ne verrez jamais ici » ; contact.

### Task 3 : Restes de luminaires dans le thème (copie 210343100746)

- [ ] `config/settings_data.json` panier : `vide_texte` « La table basse relevable se lève, se déplie et range tout dans son coffre. », `vide_cta` « Voir la table ».
- [ ] `sections/estrora-panier.liquid` : lien du bouton panier vide vers la fiche de la table, plus `/collections/luminaires`.
- [ ] `snippets/estrora-cookies.liquid` : « des luminaires qui vous ressemblent » → « une boutique qui vous ressemble ».
- [ ] `sections/footer-group.json` : `baseline` « La table basse qui se lève, se déplie et range. Livrée en France et en Belgique. »
- [ ] `sections/header-group.json` : `col1_titre` « La table ».
- [ ] `snippets/estrora-schema.liquid` + `layout/theme.liquid` : sur l'accueil, titre « Table basse relevable et extensible avec rangement | Estrora » et meta description « Table basse relevable et extensible avec coffre de rangement : le plateau monte à 61,7 cm pour dîner depuis le canapé. Livraison offerte en France et en Belgique. »

### Task 4 : Blocs de l'accueil

**Files:** Modify `blocks/estrora-video.liquid` ; Create `blocks/estrora-gros-plans.liquid` ; couche CSS « ACCUEIL TABLE BASSE — 2026-10-22 ».

- [ ] `estrora-video` : nouveaux réglages `produit` (product, repli `product`), `source` (`section` = `custom.video_section` | `galerie` = première vidéo des médias), `disposition` (`large` | `duo`), `puce1`…`puce4`, `cta_texte`, `cta_lien`. Cadre au ratio de la vidéo (`video.aspect_ratio`). Valeurs par défaut = comportement actuel de la fiche.
- [ ] `estrora-gros-plans` : `titre`, `intro`, 3 emplacements `image`/`titre`/`texte`. 3 colonnes sur PC, défilement à aimantation sur mobile.
- [ ] Vérifier : la fiche produit affiche toujours sa vidéo 16:9.

### Task 5 : Nouveau `templates/index.json`

Ordre : hero (fermée, PC `cle-169-1-fermee.png`, mobile recadrage 3:4 de `02-fermee-meme-cadrage.png`) → réassurance → vidéo 16:9 « Fermée, levée, dépliée » → bloc canapé (`05-vue-canape-tele`) → bloc recevoir, image à droite (`05-table-dressee-quatre`) → bloc rangement (`04-rangement-coffre`) → gros plans (`08-matiere-gros-plan`, recadrage des bras de `09-vue-de-cote-levee`, `10-tiroir-etagere`) → vidéo carrée en duo avec les mesures → FAQ table.

- [ ] Téléverser les images (`estrora-accueil-*.jpg`) dans Fichiers.
- [ ] Écrire le gabarit (textes dans `Niches/luminaires/accueil/accueil-table-basse.json`).
- [ ] Vérifier : rendu de l'aperçu, 2 balises `<video>`, H1 unique, zéro mot de luminaire, captures mobile 390 et PC 1280.

### Task 6 : Gros plans neufs (en attente de l'écran de Raji)

App ChatGPT, mode Chat, « Créer une image », références = vraies photos. Quatre macros : veinage du décor brun avec charnière, pied en acier noir et vis, bras de levage, tiroir en tissu. Prend la main sur l'écran : seulement quand Raji laisse le Mac. Les fichiers remplacent ceux de la Task 5 sans toucher au gabarit.

### Task 7 : Trace

- [ ] `Niches/luminaires/_index.md` (journal), `📜 Journal sessions.md`, mémoire projet Estrora.
- [ ] Signaler à Raji, sans y toucher : prix à 0,00 € sur la table en ligne, description et `custom.cote` de l'ancienne table (100 × 50 cm, chêne clair).
