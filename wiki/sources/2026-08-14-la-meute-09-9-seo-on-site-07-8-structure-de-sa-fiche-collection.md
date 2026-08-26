---
type: source
title: "La Meute 9.8 — Structure de la fiche collection"
created: 2026-08-26
updated: 2026-08-26
tags: [seo, la-meute, collection, liquid, structure-hn, shopify, metafield]
sources: "[[raw/transcripts/2026-08-14-la-meute-09-9-seo-on-site-07-8-structure-de-sa-fiche-collection]]"
auteur: "La Meute — intervenant non nommé ; la seconde moitié est une vidéo réemployée de la version précédente de la formation"
publie: 2026-06
duree: environ 00:07:00
conflit_interet: "aucun ; recommande une application gratuite (Metafields Guru)"
---

# La Meute 9.8 — Structure de la fiche collection

## Résumé

La partie technique de la fiche collection : **corriger la structure Hn du thème** et **injecter un texte au-dessus de la grille produits**, ce que Shopify ne permet pas nativement.

Deux gestes concrets, tous deux en Liquid, tous deux réutilisables tels quels :
- **Nettoyer les faux H2** du thème Dawn — les libellés de filtres, de tri et le compteur de produits sont balisés `<h2>` sans raison, ce qui pollue la hiérarchie ; et **retirer le préfixe « Collection : »** du H1 dans la bannière.
- **Afficher un texte d'introduction avant les produits** via un **metafield** `seo.desc` et une ligne Liquid dans `main-collection-product-grid.liquid`.

L'auteur signale honnêtement que la seconde moitié est une **rediffusion de l'ancienne version** de la formation, jugée toujours valable.

## Claims

- **[00:00:44]** `asserted` — **La méthode est indépendante du thème.** La démonstration se fait sur **Dawn**, mais « c'est la même méthodologie pour tous les thèmes » — il faut comprendre la démarche, pas copier les chemins.
- **[00:01:04]** `asserted` — ⛔⭐ **Défaut de structure Hn du thème Dawn** : le H1 affiche **« Collection : » + le nom**, et les **filtres, le tri et le compteur de produits sont balisés en H2** — « je ne vois pas du tout pourquoi ». Résultat : des H2 parasites et des doublons dans la hiérarchie. → concepts: [[Structure Hn]]
- **[00:01:30]** `asserted` — **Précaution préalable** : **sauvegarder ou dupliquer le thème** avant toute modification du code. Répété `@00:05:54`.
- **[00:01:56]** `asserted` — ⭐ **Correction 1 — fichier `facets.liquid`** : y chercher les `<h2>` et **les passer en `<p>`**. Repères donnés : tout ce qui contient **`filter by`**, **`sort by`** ou **`product count`** — y compris les variantes mobiles, qui sont dupliquées. → concepts: [[Structure Hn]]
- **[00:03:29]** `asserted` — ⭐ **Correction 2 — fichier `main-collection-banner.liquid`** : le H1 contient le titre **plus un `<span class="visually-hidden">`** qui porte le préfixe et les deux points. **Retirer le span** pour ne garder que le titre de la collection dans le H1.
- **[00:04:03]** `asserted` — **Résultat attendu, vérifié à l'écran** : **un seul H1** (le nom de la collection), puis des H3, et le texte à sa place.
- **[00:04:32]** `asserted` — ⭐⭐ **Injecter un texte au-dessus de la grille produits — via metafield.** Application requise : **Metafields Guru**, gratuite (offre « Rookie » suffisante). → entities: [[Metafields Guru]]
- **[00:05:11]** `asserted` — **Procédure, collection par collection** : dans l'app, onglet **Collection** → créer un nouveau metafield → **Namespace : `SEO`**, **Key : `desc`** → y écrire l'introduction.
- **[00:05:31]** `asserted` — ⭐ **Raison d'être du texte, et elle est la justification de toute la leçon** : « c'est **le premier texte que le crawler va voir** en arrivant sur votre page collection ». D'où la consigne : le rédiger proprement, et **reformuler après ChatGPT** — l'auteur reconnaît que le sien est « du ChatGPT à la va-vite » parce que c'est une boutique de test.
- **[00:05:54]** `asserted` — **Procédure Liquid** : `Boutique en ligne → Modifier le code` → fichier **`main-collection-product-grid.liquid`** → descendre **juste après le `endstyle`** → coller la ligne qui affiche `metafield seo.desc value`, **au-dessus de la ligne qui affiche la liste des produits**.
- **[00:06:43]** `asserted` — Le code exact est **fourni sous la vidéo**, pas dicté à l'oral.

## Contradictions repérées

Aucune contradiction interne, ni avec le wiki existant, ni avec les primaires Google.

⚠️ **Deux claims à croiser avec la leçon précédente.** 9.7 `@00:20:31` disait qu'afficher un texte au-dessus des produits « n'est pas possible par défaut » ; cette leçon donne la solution. Les deux se lisent ensemble : **9.7 pose le besoin, 9.8 l'implémente.** De même, 9.2 `@00:06:24` décrivait « un texte d'environ 200 caractères sous le H1 » sur `sac-cabine.com` — c'est le rendu de ce metafield.

⚠️ **Une dette de contenu identifiée.** Le **code Liquid à coller n'est jamais lu à voix haute** (`@00:06:43`) : il est fourni en description de la vidéo. Il est donc **irrécupérable par le transcript et par les frames**. Même situation que les prompts de 9.7. Ce qui est reconstituable sans lui : la logique (afficher `collection.metafields.seo.desc` avant la boucle produits) est simple et le vault peut l'écrire lui-même — **ce n'est pas un blocage**, contrairement aux prompts.

⚠️ **Point de méthode à retenir au-delà du thème Dawn.** La correction des faux H2 (`@00:01:56`) vaut pour tout thème : les **composants d'interface** — filtres, tri, compteurs, libellés de navigation — n'ont rien à faire dans la hiérarchie de titres. C'est un contrôle à ajouter au SHIP GATE, indépendamment de La Meute.

## Ce que la couche visuelle ajoute

**Non lue. 24 images.** L'essentiel est verbalisé (noms de fichiers, mots-clés à chercher, ordre des opérations) ; ce qui manque à l'écran est **le code exact**, qui de toute façon n'y figure pas — il est en description. Priorité visuelle **basse** malgré la nature technique de la leçon.

## Hook opérationnel

`knowledge_domain: technical`

- **Cerveau TECHNIQUE** — claim `@00:01:04` : ⭐ **auditer la structure Hn du thème avant tout contenu.** Sur Dawn : `facets.liquid` (filtres, tri, compteur en H2) et `main-collection-banner.liquid` (span dans le H1). À intégrer à la recette build Shopify comme passe systématique.
- **Cerveau TECHNIQUE** — claim `@00:04:32` : **metafield `seo.desc` + une ligne Liquid** pour placer un texte avant la grille produits. Solution native, gratuite, sans application payante.
- **Cerveau TECHNIQUE** — claim `@00:01:30` : **dupliquer le thème avant toute édition de code.** Règle de sécurité à porter dans la recette build, indépendamment de cette leçon.
- **Cerveau INTENTION** — claim `@00:05:31` : **le premier texte lu par le crawler sur une collection est celui-là.** Il justifie qu'on y mette le mot-clé de collection et l'intention, pas une phrase d'ambiance.
