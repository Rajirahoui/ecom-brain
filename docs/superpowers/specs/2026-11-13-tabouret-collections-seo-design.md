---
type: design
niche: "Tabouret de bar"
etape: "7a passe SEO"
created: 2026-11-13
statut: "approuvé par Raji le 2026-11-13"
---

# Design — textes SEO des 58 collections (Le Tabouret de Bar)

## Intention

Raji veut, pour chacune des 58 collections du méga-menu :
- un **texte court sous le H1** ;
- un **texte long sous la grille de produits**.

Les deux sont écrits pour le SEO et le copywriting. Tout ramène au mot-clé du H1 : les titres, les mots en gras, les mots sémantiques et les questions. La matière vient de la formation La Meute (9.7, 9.8, 9.12) et des données de la niche.

## Objectifs

- Texte sous le H1 : environ 200 caractères (140 à 260). Le mot-clé figure dans la 1re phrase, avec 1 ou 2 `<strong>` et un bénéfice concret. C'est le premier texte que lit le robot (La Meute 9.8).
- Texte du bas : 220 à 400 mots, replié derrière un bouton dont le libellé porte le mot-clé (La Meute 9.12). Il contient :
  - 1 H2 et 2 à 4 H3, tirés des questions Google de l'onglet Sémantique ;
  - le mot-clé de la collection (ou une variante) dans chaque titre ;
  - des mots sémantiques, des noms propres réels et des mots de clients sans attribution ;
  - des liens vers la collection voisine de la même colonne du menu, en boucle fermée (La Meute 9.10), et vers la mère si utile.
- `<strong>` : 5 à 9 par page, intro comprise, aucun en double.
- Title de 60 caractères au plus. Meta description de 155 caractères au plus, qui commence par un verbe d'action (La Meute 9.7).

## Hors périmètre

- Le passage des collections automatiques en manuelles.
- Les avis, la FAQ de collection et les images de collection.

## À éviter absolument

- Un modèle commun dont on ne change que le nom (La Meute 9.7 @14:25) : chaque texte est écrit à part.
- Une question reprise sur deux pages, ou déjà utilisée sur l'accueil.
- Une promesse invérifiable : livraison, délais, « fait main », avis.
- Un chiffre absent des fiches produits.
- Un texte « chaise de bar X » identique au texte « tabouret de bar X », alors que les produits sont les mêmes. Les angles diffèrent :
  - **chaise** = dossier, confort, repas ;
  - **tabouret** = assise, hauteur, usage, matière.
- Un `[crochet]` visible, ou des attributs `data-start` / `data-end` dans le HTML.

## Approches considérées

1. **Metafields et fichiers sources dans le vault, poussés par script** (retenue). Il y a un fichier source par collection. `_Scripts/tb_collections_seo.py` les contrôle, puis pousse la description, le SEO et les metafields `tbar.texte_bas` et `tbar.texte_bas_bouton`. `tb-collection.liquid` affiche le bloc du bas. Les tests vérifient tout avant l'envoi, et on peut relancer le script sans risque.
2. Saisie dans l'éditeur Shopify. Écartée : 58 × 2 textes à la main, sans contrôle des titres ni du gras.
3. Texte du bas codé en dur dans le thème. Écartée : 58 gabarits de collection, et du contenu dans le code.

## Construction

- Les sources sont dans `Niches/tabouret-de-bar/collections-seo/<handle>.md` :
  - en-tête : `seo_titre`, `seo_description`, `intro`, `bouton` ;
  - corps : Markdown réduit (`##`, `###`, `**gras**`, `[ancre](/collections/…)`).
- `_Scripts/tb_collections_seo.py` :
  - lit les sources ;
  - convertit en HTML propre ;
  - contrôle les règles ci-dessus ;
  - avec `--push`, envoie par `collectionUpdate` et `metafieldsSet`.
- Le thème ajoute à `theme-src/manuel/sections/tb-collection.liquid` un bloc `<details class="tb-coll-seo"><summary>…</summary>…</details>` après la grille, si le metafield existe. Le CSS va dans `theme-src/manuel/assets/tb-commun.css`.
- Les tests sont dans `_Scripts/test_tb_collections_seo.py` (TDD). La carte sémantique est lue dans le xlsx des mots-clés, onglet « Sémantique ».
- La mise en ligne se fait par lots de 10, sur une boutique sous mot de passe. Contrôle sur la vitrine : Hn, `<strong>`, rendu à 1440 et 390 px.

## Laissé au rédacteur

- Les questions précises retenues pour chaque collection, parmi celles de l'onglet Sémantique, reformulées pour porter le mot-clé.
- Le choix des chiffres cités : uniquement ceux des fiches produits de la collection.
