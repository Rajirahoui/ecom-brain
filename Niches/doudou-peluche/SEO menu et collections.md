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

## Vague 2 : les requêtes « peluche X » (relevé du 16/10)

Source : `_donnees/sourcing-seo/serp_peluches.json` (23 SERP, 14 recoupements) et `serp_animaux.json` (15/10) pour les « doudou X ». Marques et personnages écartés d'office (Kiki, Stitch, Jellycat, Kaloo, Disney, Pokémon, Ikea…), comme les requêtes hors cible bébé (lestée, géante, XXL, kawaii, interactive).

**Une seule paire se regroupe : peluche ours / ours en peluche (7 URL communes).** Toutes les autres paires peluche / doudou demandent deux pages distinctes (0 à 3 URL communes).

| Requête | Volume | Type visé | Décision |
|---|---|---|---|
| peluche ours | 9 900 | Collection | même page que `/collections/ours-en-peluche`, en requête secondaire (texte, H2) |
| doudou ourson | 2 900 | Collection, serré, SERP faite de pages « ours en peluche » | à rattacher à `ours-en-peluche` après un recoupement avec cette requête ; 0 URL commune avec « doudou ours » |
| peluche lapin | 6 600 | Collection | `/collections/peluche-lapin` (déjà prévue), avec 4 lapins en peluche |
| peluche personnalisée | 5 400 | Collection, sd 50, SERP mêlée (photo, objets B2B) | **non ciblée** : 1 URL commune avec « doudou personnalisé » (8 100, sd 51), qui garde sa collection |
| peluche loup | 6 600 | Collection | **prudence** : la demande est tirée par la peluche de la pub Intermarché (18 100) ; à sourcer seulement si le modèle n'y ressemble pas |
| peluche chien | 3 600 | Collection | collection possible, SERP polluée par les jouets pour chien |
| peluche dinosaure | 3 600 | Collection (cache du 19/07) | collection, séparée de « doudou dinosaure » |
| peluche koala | 2 900 | Collection, serré | collection |
| peluche licorne | 2 900 | Collection | collection ; « doudou licorne » 1 300 vise une **fiche** |
| peluche singe | 2 900 | Collection | SERP polluée par l'actualité « Punch » (Ikea) ; plus tard |
| peluche panda | 1 900 | Collection | séparée de « doudou panda » (3 communes) |
| peluche girafe | 1 900 | Collection | séparée de « doudou girafe » (2 communes) |
| peluche capybara | 4 400 | **Fiche** | un produit au titre « peluche capybara » |
| peluche chat | 4 400 | **Fiche** | un produit au titre « peluche chat » |
| peluche lion | 1 900 | **Fiche** | titre de fiche ; « doudou lion » 1 600 reste une collection |
| peluche vache | 1 900 | Fiche | **non ciblée** : top 5 tenu par les grandes enseignes (DA mini 76) |
| doudou gaze de coton | 880 | **Fiche** | titre de Plume quand la matière est confirmée par le fournisseur |
| peluche bruit blanc | 2 400 | **Fiche** | produit électronique : CE et EN 71 plus la conformité électrique, à sourcer à part |
| doudou étiquette | 390 réel | Mixte | non ciblée |

### Colonne « Par animal » du méga-menu

Le méga-menu reçoit une colonne « Par animal » quand au moins deux animaux ont leur collection (4 produits et un texte, règle 4). Ordre d'entrée, par volume cumulé des requêtes de type collection :

1. **Lapin** : doudou lapin 9 900 (en ligne) + peluche lapin 6 600 ; il manque des lapins en peluche.
2. **Ours** : ours en peluche + peluche ours 9 900 (en ligne) + doudou ours 2 900 ; rien de sourcé.
3. **Dinosaure** : peluche 3 600 + doudou 1 600.
4. **Renard** : doudou renard 2 900 (peluche renard 3 600, pages séparées).
5. **Girafe** : peluche 1 900 + doudou 1 900.
6. **Panda** : peluche 1 900 + doudou 1 300 ; Bambou brodé compte déjà pour « doudou panda ».
7. **Chien, koala, licorne** : 2 900 à 3 600 chacun, une collection « peluche ».
8. **Vache, éléphant, souris, mouton** (doudou, 1 900 à 2 400) : collections « doudou ».

Côté thème, rien à coder : la colonne vient du menu Shopify (`build-theme/donnees/navigation.py`).

## Menu par thèmes (validé par Raji le 16/10)

Modèle repris de peluche.fr (`_donnees/marche/peluche-fr.md`) : tout rangé par animal sous des thèmes, des pages catégorie simples classées 1er à 3e sur 31 requêtes « peluche X ». Les thèmes sont des **titres de colonne en `<p>`, sans page** : aucun risque de cannibalisation.

- **Barre :** Doudous ▾ · Peluches ▾ · Doudou personnalisé · Cadeau de naissance ▾ · Conseils.
- **Doudous ▾ :** Doudous (bébé, plat, personnalisé) · Par animal (lapin, ours, renard, vache, girafe, éléphant, souris, mouton, lion, dinosaure, hippopotame, panda, tortue) · carte coffret.
- **Peluches ▾ :** Forêt (ours en peluche, lapin, renard, hérisson) · Ferme (cheval, mouton, cochon, poule) · Savane et banquise (koala, singe, panda, girafe, hippopotame) · Fantastiques (dinosaure, licorne) · Domestiques (chien) · Pour dormir (peluche musicale bébé, peluche veilleuse).
- **Cadeau de naissance ▾ :** idées, garçon, coffret · Conseils.

Ajouts de peluche.fr, tous de type collection : peluche cheval 1 900, cochon 1 600, mouton 1 600, poule 1 300, hérisson 1 300 (doudou hérisson 1 000 à part), hippopotame 1 300 (doudou hippopotame 1 600 à part), peluche musicale bébé 1 300, peluche veilleuse 880 ; « peluche ourson » 9 900 et « nounours en peluche » 1 600 vont sur `ours-en-peluche`. Non ciblés : bouillotte peluche (chauffant), chaton peluche (animaleries), peluche en crochet (tutoriels), sos doudou (article).

**Deux menus Shopify, posés par `build-theme/donnees/navigation.py` :**
- `menu-apercu` et `pied-apercu` : la structure complète, lue par le thème Calinuage tant qu'il est en aperçu.
- `main-menu` et `footer` : la même structure **élaguée** (règle 4 : un lien de collection n'apparaît qu'à 4 produits actifs, un article seulement s'il est publié). C'est ce que voit le public, et le menu grandit tout seul en relançant le script.
- **À la SHIP GATE :** repasser les réglages « Menu » de l'en-tête et du pied du thème sur `main-menu` et `footer` avant publication.

## Règles de build (thème Shopify)

1. Méga-menu et tiroir mobile rendus en HTML dès le chargement, masqués en CSS, jamais injectés en JavaScript. Contrôle : `curl` de la page, compter les `<a href="/collections/`.
2. « Doudous » est un vrai lien vers `/collections/doudou` ; le chevron est un `<button aria-expanded aria-controls>` séparé.
3. `<nav><ul><li><a>` ; titres de colonnes en `<p>`, jamais en `<h2>`.
4. Une collection n'entre au menu qu'avec 4 produits ou plus et son bloc de texte.
5. Chaque lien de la maquette porte son URL cible en `data-url`.
