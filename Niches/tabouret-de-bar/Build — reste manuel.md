---
type: build
niche: "Tabouret de bar"
created: 2026-11-13
updated: 2026-11-13
---

# Build — ce qui reste à faire avant de retirer le mot de passe

> Construit pendant la nuit du 12 au 13 novembre 2026, sur ordre de Raji : « mets en place la maquette, même police, mêmes photos, je les changerai ».
> Thème publié : « Le Tabouret de Bar — maquette » (`gid://shopify/OnlineStoreTheme/211229081925`). L'Horizon d'origine (`211074908485`) est gardé non publié : pour revenir en arrière, le republier dans Boutique en ligne › Thèmes.
> Sources du thème : `Niches/tabouret-de-bar/theme-src/`. La partie générée vient de `_Scripts/tb_theme_build.py` (accueil, CSS) et les fichiers `manuel/` sont écrits à la main. Pour pousser : `python -I _Scripts/tb_theme_build.py --push`.
> Plan et décisions : `docs/superpowers/plans/2026-11-12-tabouret-build-nuit.md`.

## 🔴 Bloquant avant le retrait du mot de passe

1. **Photos provisoires de l'accueil.** Elles viennent de Maison Pavane et de Monde du Tabouret, et ne nous appartiennent pas.
   - **Fait le 2026-11-17 :** les 12 scènes de tabourets (héros, mosaïque, îlot, styles, lettre) sont refaites avec nos tabourets, même cadrage et même décor que la photo concurrente, et posées en ligne. Fichiers `accueil-NN-….jpg`, sources et briefs dans `assets/accueil/`.
   - **Reste provisoire :** les 26 photos des cartes « Nos coups de cœur » (à remplacer en même temps que les cartes inventées, point 2) et les 4 photos de personnes de « Notre promesse » et des trois engagements (artisan, préparation de colis, service client, fondateurs). On ne génère pas de fausses personnes : il faut de vraies photos de Raji ou d'autres visuels.
   - Ils sont dans Contenu › Fichiers, nommés `provisoire-NN-….jpg` ; la carte URL → fichier est dans `maquette-src/photos-provisoires.json`.
2. **Cartes produits inventées sur l'accueil** : sections « Composez votre îlot » et « Nos coups de cœur » (Henrik, Baudoin, Sierra…). Ce sont les noms et prix fictifs de la maquette.
   - Il faut soit les remplacer par nos vrais produits, soit cacher ces sections.
   - Ne jamais les laisser en ligne : ce serait afficher des produits et des prix qui n'existent pas.
3. **Prix provisoires.** Les produits portent le tag `prix-provisoire` : prix fournisseur × 2,5, arrondi à ,90. Les vrais prix se fixent à l'étape 3 (offre), puis on retire le tag.
4. **Textes entre crochets de la maquette sur l'accueil.** Ils attendent une vraie réponse :
   - « Notre promesse » : ton histoire ;
   - FAQ « Les tabourets arrivent-ils montés ? » et « Comment retourner un tabouret ? » ;
   - « Fait pour durer : pièces de rechange [À valider] ».
5. **Ligne « Note des avis réels — vide au lancement »** sur le héros : à retirer, ou à brancher sur de vrais avis.
6. **Provenance de l'avis de Chirine D.** (dernière image de chaque carrousel) à écrire sur la fiche, au lancement.
7. **Délais de livraison** du bandeau (« expédiée sous 2 jours ouvrés, livrée en 2 à 4 jours ») : à confirmer avec le fournisseur choisi.

## 🟠 À faire, non bloquant

- Produits en `DRAFT` : c'est voulu. Ils passent en `ACTIVE` à l'étape 8 seulement, après le SHIP GATE et ton feu vert. Tant qu'ils sont en brouillon, les collections affichent « Les modèles de cette collection arrivent bientôt » et le bloc « Vous aimerez aussi » reste caché.
- Icônes Instagram, Facebook et Pinterest du pied de page : cachées tant qu'aucune adresse n'est saisie (Personnaliser › Pied de page).
- Texte d'introduction des 58 collections (étape 7, SEO) : la sémantique est prête dans l'onglet « Sémantique » du tableur.
- Contact, panier, recherche et compte gardent l'en-tête d'Horizon. Il affiche lui aussi le méga-menu, avec son propre style.
- Le format monétaire de la boutique affiche « €219,90 » dans les pages Horizon (panier). Nos pages affichent « 219,90 € ». Pour harmoniser : Paramètres › Général › Format de devise, mettre `{{amount_with_comma_separator}} €`.

## Ce qui est en place

- **Méga-menu** : `main-menu` sur 3 niveaux.
  - « Tabourets de bar » : 5 colonnes, 37 collections.
  - « Chaises de bar » : 3 colonnes, 20 collections.
  - « Hauteurs », « Styles », « Guide des hauteurs ».
  - Tiroir mobile en accordéons.
- **58 collections automatiques** : un produit tagué du handle d'une collection y entre tout seul.
- **Accueil** : les 17 blocs de la maquette, mêmes polices auto-hébergées (Tenor Sans, DM Sans, Gloock), palette A. « Avis » et « Chez vous » sont cachés, comme prévu.
- **Fiche produit** :
  - même structure que la maquette, branchée sur le vrai produit ;
  - puces, caractéristiques et FAQ dans les metafields `tbar.*` ;
  - ajout au panier réel, barre collante ;
  - tableau comparatif réduit aux lignes vraies.
- **Lettres d'information** : vrai formulaire client Shopify (tags `newsletter`, `guide-hauteurs`).
- **Produits DRAFT** : velours marron, simili cuir marron, tissu gris clair, coussins vert, plus ceux sourcés pendant la nuit (voir `fiches-produits/README.md`).
- **Captures** : `screenshots/accueil-v1-1440.jpg`, `screenshots/fiche-velours-1440.jpg`.
