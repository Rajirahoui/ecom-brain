---
type: livrable
title: "SEO : audit des pages money et question canonical"
niche: arbre-a-chat
etape: 7a
date: 2026-10-13
source: Search Console API (sc-domain:chateliers.com), storefront servi, Admin API thème MAIN 201137324415, Ubersuggest serp_analysis locId 2250
tags: [ecom, seo, gsc, collections, canonical, arbre-a-chat]
---

# SEO : audit des pages money et question canonical

Relevé du 2026-10-13 en lecture seule. Rien n'a été modifié sur Shopify ni dans le thème.

## 0. Verdicts en trois lignes

- **Canonical : faux problème.** La balise est servie sur 88 pages sur 88, elle est écrite sur quatre lignes, un grep d'une ligne ne la voit pas.
- **Le vrai frein n'est pas technique** : collections à 23-46 mots contre 413-1 180 chez les n°1, et `arbres-a-chat` vise « bois » avec 2 produits en bois sur 10.
- **Un correctif à deux minutes** : `griffoirs` n'a pas de title SEO, Google lit « Griffoirs – Chateliers ».

## 1. La question canonical, tranchée

### Ce qui est servi

- Thème servi : « Minuteur continu 2026-10-05 », id 201137324415, rôle `main` (lu dans `Shopify.theme` de chaque page).
- 88 URL du sitemap relevées une à une, 3 s entre requêtes, toutes en 200 et au-dessus de 200 Ko (aucune page de 429).
- `rel="canonical"` présent sur **88 sur 88** : accueil, 6 collections, 27 fiches, 40 articles, pages.
- Le motif `<link rel="canonical"` sur une seule ligne trouve **0 sur 88**. C'est l'origine du constat « pas de canonical sur les articles ».

Forme réelle dans le HTML servi (article IKEA, lignes 79 à 82) :

```html
<link
  rel="canonical"
  href="https://chateliers.com/blogs/conseils/arbre-a-chat-ikea"
>
```

### D'où vient la balise

- Elle n'est pas dans `layout/theme.liquid` : celui-ci appelle `{%- render 'meta-tags' -%}` (ligne 38 du live).
- Elle vit dans `snippets/meta-tags.liquid` du thème Horizon, lignes 130 à 133 du fichier live : `<link rel="canonical" href="{{ canonical_url }}">`, formatée sur quatre lignes.
- Ce snippet n'existe pas dans `build-theme/snippets/` en local, d'où le grep local à vide : c'est un fichier d'origine Horizon jamais rapatrié.
- La meta description suit le même format multi-ligne : présente sur les 8 pages lues, un grep d'une ligne la rate aussi.

### Ce que Google en retient

URL Inspection API, canonical déclaré contre canonical retenu par Google :

| URL | Déclaré = retenu | Dernier crawl |
|---|---|---|
| `/` | oui | 2026-10-04 |
| `/collections/arbres-a-chat` | oui | 2026-10-03 |
| `/collections/arbres-muraux` | oui | 2026-10-03 |
| `/collections/griffoirs` | oui | **2026-09-04** |
| `/collections/pieces-de-rechange` | oui | 2026-09-29 |
| `/collections/accessoires` | oui | **2026-09-04** |
| `/products/le-massif` | oui | 2026-09-14 |
| `/products/hamac-mural` | oui | 2026-10-13 |
| `/blogs/conseils/arbre-a-chat-ikea` | oui | 2026-10-02 |
| `/blogs/conseils/arbre-a-chat-b-m` | oui | 2026-09-24 |

- Verdict : aucune action canonical à mener. Toutes « Envoyée et indexée », robots ALLOWED.
- Le vrai signal de cette table est ailleurs : `griffoirs` et `accessoires` n'ont pas été recrawlées depuis 39 jours, Google juge une version du 04/09.
- Pour tout contrôle textuel futur : parser le HTML ou chercher `rel="canonical"` seul, jamais la balise ouvrante sur une ligne.

## 2. Ce que GSC dit des pages money (28 jours, 15/09 au 12/10)

Positions moyennes page par page, toutes requêtes confondues :

| Page | Impr. | Clics | Position |
|---|---|---|---|
| `/collections/arbres-muraux` | 109 | 0 | 77,7 |
| `/collections/griffoirs` | 83 | 0 | 62,9 |
| `/collections/pieces-de-rechange` | 73 | 0 | 36,1 |
| `/collections/arbres-a-chat` | 40 | 1 | 61,0 |
| `/collections/accessoires` | 2 | 0 | 6,5 |
| `/products/griffoir-vertical-42-cm-base-stable` | 21 | 0 | 45,6 |
| `/products/le-massif` | 20 | 1 | 6,8 |
| `/products/hamac-mural` | 17 | 0 | 65,2 |
| `/products/arbre-a-chat-170-cm-multi-niveaux` | 6 | 0 | 35,5 |
| `/products/arbre-a-chat-du-sol-au-plafond-5-niveaux` | 5 | 0 | 63 |
| `/` | 6 | 2 | 1,5 (requêtes anonymisées, marque) |

- La tête `arbre a chat` ne donne **aucune impression** à aucune page du site sur 55 jours.
- `herbe a chat` : aucune impression pour `/collections/accessoires` sur 55 jours.

### Cannibalisation

- **Blog contre collection : aucune mesurée** sur les requêtes money. Les articles prennent des requêtes « enseigne + arbre à chat » qu'aucune collection ne vise.
- Cas limite : `arbre à chat mural ikea` en position 6 sur l'article IKEA, la collection murale n'apparaît pas dessus. Pas un conflit, un relais à exploiter (lien déjà présent).
- **Produit contre collection : un cas réel**, `griffoir sisal vertical` : fiche `griffoir-vertical-42-cm-base-stable` en 39,4 (14 impr.), collection `griffoirs` en 47,3 (15 impr.).
- Même paire sur `griffoir vertical chat` (62 contre 73,8) et `griffoir chat vertical` (63,5 contre 75,5).

### Gains rapides (position 11 à 30)

- Une seule ligne sur les collections : `pièces pour poteau griffoir`, collection pièces en 17,7, 21 impressions.
- Ubersuggest donne 0 recherche mensuelle sur cette requête : gain réel faible, ne pas bâtir dessus.
- Aucune fiche produit entre 11 et 30 sur une requête produit.

## 3. Tableau par page

Texte de collection = `descriptionHtml` relu par Admin API, seul texte éditorial rendu par la section `ch-collection-generique`. Texte du n°1 = paragraphes de 12 mots et plus hors menu, en-tête et pied.

### `/collections/arbres-a-chat`

| | Chateliers | n°1 SERP `arbre a chat bois` (cache 2026-08-24) |
|---|---|---|
| Page | collection | arbresauxchats.com/collections/bois, collection |
| Title | Arbre à chat : la collection Chateliers | Arbre a chat｜Bois – Les Arbres Aux Chats |
| H1 | Nos arbres à chat, construits comme des meubles | Arbre a chat Bois |
| Meta description | aucune en propre, repli sur la description (275 caractères) | |
| Texte | 46 mots, sans H2 éditorial | 620 mots en 18 paragraphes, 1 H2 + 8 H3 (pourquoi, comment choisir), FAQ |
| Produits | 10 | 110 |
| Filtres | aucun | oui |
| Requêtes GSC | 14, toutes contiennent « bois », positions 58 à 78 | |

- **Écart de fond** : la page vise `arbre a chat bois`, mais `specs.matiere` ne donne une structure bois qu'à Le Massif et au nid fermé (« Feutre épais et bois »).
- Les 8 autres : peluche, panneau de particules (184 cm), sisal sans matière de structure publiée.
- Le n°1 aligne 110 produits en bois. Écrire « bois » dans le title pour coller à la requête serait une description fausse : gate HALAL.
- La SERP de la tête `arbre a chat` (cache 2026-08-16) : positions 1, 3, 4, 8 sont des pages catégorie (gifi, animalis, maxizoo, monmagasinvert), une seule page d'accueil (arbresauxchats, position 2).

### `/collections/arbres-muraux`

| | Chateliers | n°1 SERP `arbre a chat mural` (cache 2026-09-05) |
|---|---|---|
| Page | collection | arbresauxchats.com/collections/arbre-a-chat-mural, collection |
| Title | Arbre à chat mural : parcours et hamac | Arbre a chat｜Mural |
| H1 | Arbres à chat muraux : la hauteur sans le sol | Arbre a chat mural |
| Texte | 23 mots | 499 mots en 16 paragraphes, 1 H2 + 9 H3, FAQ |
| Produits | 5 | 50 |
| Filtres | aucun | oui |
| Requêtes GSC | `arbre a chat mural` 80,4 · `arbre à chat mural` 81,2 · `arbres a chat mural` 77,7 · `arbre a chat suspendu` 62,8 | |

- Title, H1 et meta portent déjà la requête : l'on-page balisé n'est pas le frein.
- Écart : texte divisé par 20, catalogue divisé par 10.
- La SERP porte 4 blocs « produits populaires » : une part du trafic se joue en Shopping, pas en organique.

### `/collections/griffoirs`

| | Chateliers | n°1 SERP `griffoir chat` (cache 2026-08-07) |
|---|---|---|
| Page | collection | maxizoo.fr/c/chat/griffoirs/, catégorie |
| Title | **Griffoirs – Chateliers** (aucun title SEO posé) | Meubles pour chat & griffoirs \| MAXI ZOO |
| H1 | Griffoirs pour chat, sisal et fixation murale | Meubles pour chat |
| Texte | 31 mots | 413 mots, 6 H2 (pourquoi griffe-t-il, quels griffoirs, comment déshabituer), FAQPage |
| Produits | 6 | non mesuré (rendu JS) |
| Filtres | aucun | oui |
| Requêtes GSC | `griffoir mural` 73,6 · `griffoir sisal vertical` 47,3 · `griffoir sisal` 63,6 · `griffoir mural chat` 79 · `griffoir mural pour chat` 72,2 | |

- La boutique la plus proche de nous, pourtoimonchat.com en position 2 : title « Griffoir Chat », H1 « Griffoir Chat », 1 180 mots, 16 H3, 40 produits.
- Écart : title sans « chat » ni « mural » alors que 7 requêtes sur 15 contiennent « mural ». Volumes : `griffoir chat mural` 320, `griffoir mural` 170.
- Dernier crawl 2026-09-04 : le H1 actuel n'a peut-être jamais été vu.

### `/collections/pieces-de-rechange`

| | Chateliers | n°1 SERP `piece detachee arbre a chat` (relevé du jour, 2026-10-13) |
|---|---|---|
| Page | collection | petrebels.com/fr/pc/pieces-detachees/ (403 à la lecture, Cloudflare) ; fantail.eu en 4, lisible |
| Title | Pièce détachée arbre à chat : poteau sisal | Pièces détachées · fantail : Pièces d'arbre à chat : bois, acier, connecteurs, tissus |
| H1 | Pièces détachées pour arbre à chat | fantail : Pièces d'arbre à chat |
| Texte | 23 mots, **périmé** : « entrent au catalogue une fois la référence commandée et reçue » alors que 4 poteaux sont en ligne | fantail : 525 mots en 20 paragraphes |
| Produits | 4 | fantail : 23 |
| Requêtes GSC | `pièces détachées arbre à chat` 51,9 · `pièces pour poteau griffoir` 17,7 · `poteau sisal` 40,8 | |

- Meilleure position moyenne des collections (36,1) sur une SERP peu disputée : DA 17 à 33 hors amazon, leroymerlin, cdiscount.
- Le title dit « poteau sisal » alors que la collection porte aussi un poteau jute.

### `/collections/accessoires`

| | Chateliers | n°1 SERP `herbe a chat` (cache 2026-10-04) |
|---|---|---|
| Page | collection | hariet-et-rosie.com, **page guide** (différence herbe à chat et herbe-aux-chats) |
| Title | Herbe à chat et accessoires pour arbre à chat | Quelle est la différence entre l'herbe à chat et l'herbe-aux-chats ? |
| H1 | Herbe à chat et compléments | Herbe à chat et herbe-aux-chats : comment faire la différence |
| Texte | 26 mots | 586 mots, 5 H2 informatifs |
| Produits | 2 | 9 liés |
| Requêtes GSC | aucune sur `herbe a chat` en 55 jours | |

- Le relevé du jour montre en 1, 3 et 4 un guide, Wikipédia et une page conseils Jardiland, un bloc PAA en 2, puis les marchands.
- Les requêtes « herbe à chat comment l'utiliser » vont déjà à l'article `herbe-a-chat-a-quoi-ca-sert` (positions 2 à 10).
- L'arbitrage du 03/09 (collection sur `herbe a chat`, SERP lue transactionnelle) reste la décision en vigueur ; ce relevé est une donnée nouvelle à lui présenter, pas une décision prise.

### Accueil `/`

| | Chateliers | n°1 SERP `arbre a chat` (cache 2026-08-16) |
|---|---|---|
| Page | accueil | gifi.fr, catégorie « Arbre à chat et griffoir » |
| Title | Arbre à chat en bois et sisal pour le salon \| Chateliers | Arbre à chat et griffoir pas cher \| GIFI |
| H1 | Le salon est à lui aussi. Des arbres à chat assez beaux pour rester dans le salon, assez solides pour qu'il ose tous ses sauts | Arbre à chat et griffoir |
| Texte | 95 mots en paragraphes longs | 1 042 mots, 5 H2 de guide d'achat |
| Requêtes GSC | marque uniquement, position 1,5 | |

- L'accueil porte aussi « bois » dans son title : deux pages du site visent le même attribut, aucune ne le tient.

## 4. Maillage interne entrant

Compté sur les 88 pages servies, liens hors en-tête et hors pied de page, liens de la collection vers elle-même exclus.

| Collection | Menu (en-tête) | Pied de page | Pages sources distinctes | dont articles (sur 40) | Ancre dominante |
|---|---|---|---|---|---|
| `arbres-a-chat` | 4 liens | oui | 42 | 25 | « arbres à chat » |
| `arbres-muraux` | 3 liens | oui | 20 | 9 | « arbres à chat muraux », puis **« Muraux »** (8) |
| `griffoirs` | 3 liens | oui | 19 | 7 | « griffoirs pour chat », puis **« Griffoirs »** (9) |
| `pieces-de-rechange` | 6 liens | **non** | 12 | **1** | « Pièces de rechange » |
| `accessoires` | 3 liens | **non** | 9 | 2 | **« Accessoires »** (9) |

- Les ancres faibles « Muraux », « Griffoirs », « Accessoires », « Pièces » viennent des pastilles de `ch-collection-generique.liquid`, lignes 12 et 56.
- Elles contredisent les ancres fixées le 03/09 (« Arbres à chat muraux », « Griffoirs pour chat ») appliquées partout ailleurs.
- `sections/ch-article.liquid` ligne 111 rend « Voir tous les pièces de rechange » : faute d'accord visible sur un article.
- Les articles qui ont des impressions (gifi, b-m, animalis, zooplus, la-foir-fouille) lient tous `arbres-a-chat`, aucun ne lie `griffoirs` alors que l'article gifi reçoit `griffoir chat gifi` et `maison griffoir chat gifi`.

## 5. Données structurées

- Collections : `CollectionPage` + `ItemList` + `BreadcrumbList` (snippet `ch-schema`), PASS à l'inspection.
- `griffoirs` et `accessoires` remontent encore des avertissements `Product` d'une ancienne version : crawl du 04/09, pas l'état actuel.
- Fiches : `Product` + `Offer` + `MerchantReturnPolicy` + `OfferShippingDetails`, PASS ; avertissements non bloquants `aggregateRating`, `review`, `validFrom`, `deliveryTime`.
- Ne pas combler `aggregateRating` avec les avis importés du fournisseur : Google refuse les avis agrégés repris d'un autre site.
- Accueil : `Organization` + `WebSite` + `SearchAction`, aucun type à résultat enrichi, normal.
- Collections : deux titres de niveau 1 dans le DOM (un `<h1>` desktop, un `div role="heading" aria-level="1"` mobile) et la description rendue deux fois. Mineur, à garder en tête.

## 6. Correctifs priorisés

Effort : S = moins de 15 min, M = moins de 2 h, L = demi-journée et plus. Toutes les écritures Admin passent par `collectionUpdate` ou `productUpdate` sur le champ `seo` (il alimente le métachamp `global.title_tag` / `global.description_tag` que le thème sert).

### P1. Poser le title SEO de `griffoirs` (impact fort, effort S)

- Objet : collection `griffoirs`, champ `seo.title`, aujourd'hui vide.
- Valeur proposée : `Griffoir chat : mural, en sisal ou sur pied | Chateliers` (55 caractères).
- « vertical » laissé volontairement à la fiche `griffoir-vertical-42-cm-base-stable` pour lever le doublon de la section 2.
- Contrôle : relire `<title>` servi après 2 s, puis demander l'indexation de l'URL dans l'interface GSC (P4).

### P2. Sortir `arbres-a-chat` de « bois » et lui donner la tête de marché (impact fort, effort S, GO de Raji requis)

- Pourquoi : 2 produits en bois sur 10, positions 58 à 78 sur les 14 requêtes « bois », et la SERP de la tête est faite de pages catégorie.
- Ce correctif renverse les deux décisions du 30/08 (accueil sur la tête, collection sur `arbre a chat bois`) : à valider avant exécution.
- Collection `arbres-a-chat`, `seo.title` : `Arbre à chat : sol-plafond, compact, pour chaton ou 2 chats` (58 caractères).
- Collection `arbres-a-chat`, `seo.description` (vide aujourd'hui) : `Arbres à chat sol-plafond, compacts, pour chaton ou pour deux chats. Matière et cotes du fabricant publiées sur chaque fiche.` (125 caractères).
- Collection `arbres-a-chat`, métachamp `custom.h1` : `Arbres à chat, du compact au sol-plafond`.
- Accueil, title (champ SEO de la boutique ou `seo_meta.json` selon la voie déjà utilisée par `build_seo_meta.py`) : `Chateliers : arbres à chat, griffoirs et parcours muraux`.
- `arbre a chat sol plafond` : 260 recherches, SD 20, transactionnel ; 4 produits de la collection y répondent, la fiche 5 niveaux y est en 59 à 92.
- Si Raji refuse : au minimum poser le `seo.description` ci-dessus et retirer « bois » du title de l'accueil, qui ne le tient pas non plus.

### P3. Ajouter un texte de bas de collection (impact fort, effort L)

- Écart mesuré : 23 à 46 mots chez nous, 413 à 1 180 chez les n°1, tous avec H2/H3 de guide de choix et FAQ.
- Thème : `sections/ch-collection-generique.liquid`, insérer après la grille desktop (avant la fermeture de `.ch-desk`) et après la grille mobile un rendu de `collection.metafields.custom.texte_seo`.
- Métachamp à créer : `custom.texte_seo`, type `rich_text_field`, rendu par `{{ collection.metafields.custom.texte_seo | metafield_tag }}`.
- Contenu, étape 5 copy : 400 à 600 mots par collection, 3 à 5 H2, une FAQ de 4 questions tirées des PAA, chaque chiffre sourcé fiche ou fabricant.
- Ordre : `arbres-a-chat` (selon P2), `griffoirs`, `arbres-muraux`, puis `pieces-de-rechange`.
- Pour `arbres-muraux`, H2 sur « parcours mural chat » (1 300) et « étagère murale chat », secondaires de la carte mots-clés section 1.
- Contrôle : un seul `<h1>` reste en tête, le texte n'apparaît qu'une fois par vue (desktop ou mobile).

### P4. Faire recrawler les pages corrigées (impact moyen, effort S, manuel)

- `griffoirs` et `accessoires` : dernier crawl 2026-09-04 ; `le-massif` : 2026-09-14.
- Après P1 à P3 : interface GSC, Inspection de l'URL, « Demander une indexation » sur les 5 collections et l'accueil (l'API ne propose pas cette action).

### P5. Réparer les ancres et le pied de page (impact moyen, effort S)

- `sections/ch-collection-generique.liquid` ligne 12, liste `pills` : `griffoirs:Griffoirs pour chat`, `arbres-muraux:Arbres à chat muraux`, `accessoires:Herbe à chat`, `pieces-de-rechange:Pièces détachées`.
- Même fichier ligne 56, liste `pills_m` : mêmes libellés, ou `Muraux` remplacé par `Arbres muraux` si la largeur mobile l'impose.
- `sections/ch-footer.liquid` lignes 23-26 et 67-70, bloc BOUTIQUE : ajouter `<a href="/collections/pieces-de-rechange">Pièces détachées arbre à chat</a>` et `<a href="/collections/accessoires">Herbe à chat et accessoires</a>`.
- `sections/ch-article.liquid` ligne 111 : remplacer `Voir tous les {{ coll.title | downcase }}` par un libellé sans accord, par exemple `Voir la collection {{ coll.title | downcase }}`.
- Local et live identiques pour `ch-footer` et `ch-collection-generique` ce jour ; `ch-footer.liquid` figure modifié dans git : relire le live juste avant de pousser.

### P6. Liens contextuels depuis les articles qui ont du trafic (impact moyen, effort M)

- Article `arbre-a-chat-gifi` (362 impr., position 8,6) : un lien vers `/collections/griffoirs`, ancre `griffoir pour chat`, sur la phrase « une dizaine de griffoirs entre 1,90 et 9,99 euros ».
- Articles `griffes-de-chat-usure-et-entretien` et `arbre-a-chat-solide` : un lien vers `/collections/pieces-de-rechange`, ancre `pièce détachée pour arbre à chat`.
- Article `herbe-a-chat-a-quoi-ca-sert` : le lien vers `accessoires` porte « nos accessoires » ; le passer en `herbe à chat en sachet`.
- Champ : `body` de l'article par `articleUpdate`, après sauvegarde du corps existant comme pour les lots précédents.

### P7. Remettre la collection pièces à jour (impact faible, effort S)

- `pieces-de-rechange`, `descriptionHtml` : retirer la phrase « entrent au catalogue une fois la référence commandée et reçue », fausse depuis l'arrivée des 4 poteaux (gate HALAL, description vraie).
- Proposition : `Le sisal s'use, l'arbre reste. Poteaux de rechange en sisal naturel, brun, vert ou en jute, à visser à la place de l'ancien.` (à vérifier contre les fiches avant pose).
- `seo.title` : `Pièce détachée arbre à chat : poteau sisal ou jute` (49 caractères).

### P8. Séparer la fiche et la collection sur « griffoir vertical » (impact faible, effort S)

- Fiche `griffoir-vertical-42-cm-base-stable`, `seo.title` aujourd'hui `Griffoir vertical 42 cm, base large et stable` : sans « chat » ni « sisal ».
- Valeur proposée : `Griffoir chat vertical 42 cm en sisal, base stable` (50 caractères).
- Combiné à P1, la fiche porte « vertical », la collection porte « mural » et « griffoir chat ».

### P9. Accessoires : présenter le relevé à Raji (impact incertain, effort S)

- Fait nouveau : SERP du 2026-10-04 à dominante guide en tête, zéro impression de la collection en 55 jours, l'article herbe déjà positionné sur les variantes « comment l'utiliser ».
- Option à lui soumettre : la tête `herbe a chat` passe à l'article, la collection prend `herbe a chat sachet` et `herbe a chat pour griffoir` (110, SD 12).
- Aucune écriture tant que l'arbitrage du 03/09 n'est pas rouvert par lui.

## 7. Ce qui n'est pas en cause

- Indexation, robots, canonical : propres sur les 10 URL inspectées et les 88 servies.
- Handles : la carte mots-clés (section 12) a déjà tranché, ne pas y toucher.
- Le nombre de produits par collection ne se corrige pas en SEO ; il pèse dans l'écart (5 contre 50 sur les muraux) et relève du sourcing.

## 8. Suivi des correctifs

- **P1 posé le 13/10** : title de `griffoirs`. La pose a effacé sa meta description (le bloc `seo` se remplace en entier), restaurée le même jour.
- **P3 posé le 13/10** : métachamp `custom.texte_seo` (rich text) créé, rendu ajouté dans `sections/ch-collection-generique.liquid` (une seule fois dans le DOM, hors desktop/mobile), textes de 525 à 616 mots posés sur `arbres-a-chat`, `griffoirs`, `arbres-muraux`, `pieces-de-rechange` et `arbre-a-chat-sol-plafond` par `build-theme/poser_textes_collection.py` (`--retour` pour retirer). Rendu mobile 390 px contrôlé sur griffoirs.
- **Collection `arbre-a-chat-sol-plafond` créée le 13/10** : 4 arbres, title, meta et H1 posés, publiée boutique, Google et Pinterest. Elle n'est liée que depuis le texte d'`arbres-a-chat` : ni menu ni pastille pour l'instant.
- P2, P5 : non validés par Raji le 13/10, laissés en l'état. P4 (demande d'indexation GSC) reste manuel.
