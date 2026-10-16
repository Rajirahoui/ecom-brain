---
niche: doudou-peluche
marque: Calinuage
type: seo-architecture
date: 2026-10-12
source: Ubersuggest FR (locId 2250), match_keywords et serp_analysis du 12/10 ; données dans _donnees/marche/serp_types_et_recoupement.json
maquette: build-theme/maquette-v2/ (site.py, cats_seo.py)
---

# SEO : quelle requête sur quelle page

Lié : [[BRIEF NICHE]]

Deux contrôles pour chaque requête, sur le top 10 Google France :
1. **Type de page** que Google classe déjà : collection, fiche produit, article ou accueil. On vise ce type-là, pas un autre.
2. **Recoupement** avec les requêtes voisines (URL communes dans le top 10). 4 ou plus sur 10 : même intention, une seule page. 0 à 2 : deux pages séparées. 3 : à trancher.

Deux requêtes sur une même page alors que Google affiche des résultats différents, c'est une page qui ne se classe sur aucune. Deux pages pour une même intention, c'est de la cannibalisation.

## Carte des requêtes

| Requête | Volume | Top 10 (coll / prod / article) | Type visé | Page Calinuage |
|---|---|---|---|---|
| doudou | 33 100 | 9 / 0 / 0 | Collection | `/collections/doudou` |
| doudou bebe | 14 800 | 9 / 0 / 0 | Collection | `/collections/doudou` (6 URL communes avec doudou naissance, 4 avec doudou) |
| doudou naissance | 1 300 | 10 / 0 / 0 | Collection | `/collections/doudou` |
| doudou bebe garcon | 2 900 | 2 / 4 / 0 | **Fiche produit** | fiche de l'ourson bleu ciel, titre « … doudou bébé garçon » (0 URL commune avec doudou) |
| ours en peluche | 9 900 | 6 / 0 / 1 | Collection | `/collections/ours-en-peluche` |
| ours doudou | 2 900 | 7 / 1 / 0 | Collection | `/collections/doudou-ours`, **plus tard** (0 URL commune avec ours en peluche) |
| nounours | 9 900 | 7 / 0 / 0, SERP mêlée (Wikipédia, vidéo, pack local) | aucune page | mot présent dans les textes seulement |
| peluche en ours | 9 900 | 6 / 1 / 1 | non ciblé | doublon presque parfait de ours en peluche, 1 seule URL commune : on ne crée pas une seconde page jumelle |
| doudou lapin | 9 900 | 4 / 1 / 0 | Collection | `/collections/doudou-lapin` |
| lapin peluche | 6 600 | 5 / 1 / 0 | Collection | `/collections/peluche-lapin`, **plus tard** (2 URL communes avec doudou lapin) |
| lapin doudou | 9 900 | 3 / 5 / 0 | **Fiche produit** | fiche du doudou plat lapin, titre « Plume, doudou lapin plat » |
| doudou lapin rose | 4 300 avec « doudou rose lapin » | 2 / 5 / 0 | **Fiche produit** | un produit **distinct** lapin rose (une variante Shopify n'a pas d'URL propre) : à sourcer |
| doudou plat | 1 600 | 6 / 1 / 1 | Collection | `/collections/doudou-plat` |
| doudou lange | 1 000 | 2 / 3 / 1 | **Fiche produit** | fiche d'un doudou lange (0 URL commune avec doudou plat) |
| peluche bebe | 1 900 | 0 / 4 / 1, SERP éclatée | **Fiche produit** | pas de collection ; « peluche bébé » dans le titre d'une fiche |
| coffret naissance | 2 900 | 7 / 0 / 1 | Collection | `/collections/coffret-naissance` |
| coffret cadeau naissance | 720 | 7 / 0 / 1 | Collection | même page (7 URL communes) |
| cadeau naissance | 8 100 | 6 / 0 / 2 | Collection avec bloc éditorial | `/collections/cadeau-naissance` |
| idee cadeau naissance | 3 600 | 5 / 0 / 3 | Collection avec bloc éditorial | même page (5 URL communes) |
| cadeau naissance garcon | 4 400 | 6 / 0 / 1 | Collection | `/collections/cadeau-naissance-garcon` (3 communes, toutes des pages génériques de grandes marques : on sépare) |
| cadeau naissance filleule | 5 400 | 0 / 0 / 7 | **Article** | `/blogs/conseils/cadeau-naissance-filleule` |
| cadeau naissance original | 1 300 | 1 / 0 / 5 | **Article** | `/blogs/conseils/cadeau-naissance-original` (0 URL commune avec filleule : deux articles) |
| peluche | 33 100 | 9 / 0 / 0 dont 3 accueils | Accueil, en secondaire | pari long terme face à Amazon et JouéClub |

Caches Ubersuggest : septembre-octobre pour la plupart ; « doudou » (05/08), « cadeau naissance » (10/08) et « peluche » (19/07) plus anciens, sans qu'aucune paire ne change de côté du seuil.

## Règles anti-cannibalisation

1. **« doudou » vit sur `/collections/doudou`, pas sur l'accueil.** L'accueil garde la marque et le H1 « Le tout premier ami de votre enfant. ».
2. **Une fiche produit ne prend jamais le mot-clé d'une collection.** La fiche de l'ourson dit « ours en peluche » dans son texte, jamais en tête de title : le title de la fiche vise sa propre requête produit (« doudou bébé garçon », « lapin doudou »…).
3. **Les collections sœurs se lient entre elles** (« À découvrir aussi ») sans reprendre les requêtes des autres dans leur title ni leur H1.
4. **Les articles visent les requêtes éditoriales** (filleule, original) et renvoient vers les collections, jamais l'inverse sur les mêmes termes.
5. **Avant toute nouvelle page :** relancer `serp_analysis` sur sa requête et sur les deux plus proches, contrôler le type de page et le recoupement.

## Menu (maquette du 12/10)

- Barre : Doudous ▾ · Doudou lapin · Ours en peluche · Cadeau de naissance · Coffret naissance · Conseils.
- Méga-menu : Doudous et peluches (doudou bébé, doudou lapin, ours en peluche, doudou plat) · Cadeau de naissance (idées de cadeau de naissance, cadeau de naissance garçon, coffret naissance) · Conseils (choisir le premier doudou, laver un doudou, sécurité de nos doudous) · carte coffret.
- Pas de « Peluche bébé » : la requête vise des fiches produit.
- Collections de la maquette : doudou, doudou lapin, ours en peluche, doudou plat, cadeau de naissance, cadeau de naissance garçon (+ la page coffret). Textes, title et meta dans `cats_seo.py`.

## À sourcer ou créer pour tenir cette carte

- **Fiches à titre ciblé :** un ourson bleu ciel (« doudou bébé garçon ») ; un doudou plat lapin (« lapin doudou ») ; un doudou lange ; un lapin rose comme produit distinct.
- **Plus tard, quand le catalogue suit :**
  - collection **peluche lapin**, avec 4 lapins en peluche ou plus ;
  - collection **doudou ours**, avec 4 doudous ours ou plus ;
  - **2 articles** : cadeau naissance filleule et cadeau naissance original.
- **Collection coffret naissance :** Google y classe des collections. Il faut donc plusieurs coffrets (par exemple ourson, lapin, bleu ciel) plutôt qu'un seul produit à composer.

## Règles de build (thème Shopify)

1. Méga-menu et tiroir mobile rendus en HTML dès le chargement, masqués en CSS, jamais injectés en JavaScript. Contrôle : `curl` de la page, compter les `<a href="/collections/`.
2. « Doudous » est un vrai lien vers `/collections/doudou` ; le chevron est un `<button aria-expanded aria-controls>` séparé.
3. `<nav><ul><li><a>` ; titres de colonnes en `<p>`, jamais en `<h2>`.
4. Une collection n'entre au menu qu'avec 4 produits ou plus et son bloc de texte.
5. Chaque lien de la maquette porte son URL cible en `data-url`.
