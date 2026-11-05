---
type: livrable
title: "Audit GSC et indexation : ce qui bloque vraiment"
niche: arbre-a-chat
etape: 10
releve: 2026-11-05
source: Search Console API (searchAnalytics + urlInspection), sc-domain:chateliers.com
tags: [ecom, seo, gsc, indexation, arbre-a-chat]
---

# Audit GSC et indexation : ce qui bloque vraiment

> Relevé du 2026-11-05 : 107 URL inspectées une par une par l'URL Inspection API, et 28 jours de performances par date, page et requête.
> Prolonge `Audit GSC — chute des impressions (2026-10-13)` et `SEO — audit pages money et canonical (2026-10-13)`.

## 0. Les trois lignes

- **L'indexation n'est pas le frein.** 22 fiches sur 38 ne sont pas indexées, et elles pèsent **0 impression** sur 28 jours. Les 16 indexées en pèsent 98, pour **0 clic**.
- **Le frein est la position des pages money.** Les quatre collections marchandes sont en position 42 à 75. L'accueil est à 92,8 sur `arbre a chat`.
- **Le trafic du store est son blog** : 1 281 impressions et 16 clics sur 28 jours, soit 78 % des impressions.

## 1. Ce que Google a indexé, page par page

| Verdict | Nombre |
|---|---|
| Envoyée et indexée | **65** |
| Google ne reconnaît pas cette URL (jamais crawlée) | **36** |
| Détectée, actuellement non indexée | 6 |

Les 36 jamais crawlées sont 22 fiches produit, 3 collections, 9 articles et 2 pages.

## 2. Le motif des fiches absentes : une par famille

Ce n'est pas aléatoire. Pour chaque famille de quasi-doublons, Google a gardé une page et ignoré ses sœurs.

| Famille | Indexée | Jamais crawlées |
|---|---|---|
| Arbre 184 cm | `7-poteaux-sisal-2-condos-hamac` | les **6 coloris** (gris clair, gris anthracite, vert, noir et rouge, rose et bleu, rose et vert) |
| Sol-plafond | `du-sol-au-plafond-5-niveaux` | 252 brun, 252 vert, 256 beige |
| Griffoir cactus | base jute | base verte |
| Ensemble mural 5 pièces | noir | bois clair |
| Poteau de rechange | sisal, sisal brun | sisal vert, jute |
| Griffoir mural | souris | feuille |

**Ce n'est pas un défaut de découverte.** `arbre-a-chat-184-cm-noir-et-rouge` est lié depuis l'article Gifi (crawlé le 15/09) et depuis Botanic (crawlé le 03/11), et il n'a jamais été visité. Les pages servent un `robots: index, follow`, un canonical propre vers elles-mêmes, un `Product` et un `BreadcrumbList` valides, un title et une meta distincts. Techniquement, rien ne leur manque. Google a simplement décidé qu'une page par famille suffisait.

Deux chemins possibles, et c'est un arbitrage de catalogue, pas de SEO :

1. **Regrouper les coloris en variantes d'une seule fiche.** C'est la réponse standard, elle concentre les signaux sur une URL. Elle touche le flux Merchant Center, les pastilles de coloris du thème et les fiches de sourcing.
2. **Différencier réellement chaque page.** Un texte propre par coloris, et pas la même description à la couleur près. Plus coûteux, et le gain reste incertain tant que la famille vend le même meuble.

## 3. Ce que pèse chaque famille de pages, 28 jours

| | Pages avec impressions | Impressions | Clics |
|---|---|---|---|
| Blog | 31 | **1 281** | **16** |
| Collections | 5 | 233 | 2 |
| Fiches produit | 14 | 98 | **0** |
| Pages | 8 | 21 | 1 |

Les 22 fiches jamais crawlées pèsent **0 impression**. Les indexer ne changerait donc rien à court terme : les 16 déjà indexées ne produisent aucun clic.

## 4. Les positions, et ce qu'elles disent

| Page | Impressions | Position |
|---|---|---|
| `/blogs/conseils/arbre-a-chat-animalis` | 277 | 8,7 |
| `/blogs/conseils/arbre-a-chat-gifi` | 252 | 8,8 |
| `/blogs/conseils/combien-de-m2-pour-un-chat-en-appartement` | 111 | 8,7 |
| `/collections/pieces-de-rechange` | 90 | 42,4 |
| `/collections/griffoirs` | 57 | 68,2 |
| `/collections/arbres-muraux` | 47 | 75,0 |
| `/collections/arbres-a-chat` | 34 | 68,7 |
| `/` | 10 | 1,6 (5 clics) |

Sur les requêtes : 113 requêtes, 596 impressions, **2 clics**. La page 1 porte 38 requêtes et 291 impressions pour **1 clic**. La première requête du site est `arbre à chat animalis`, 120 impressions, position 8,2, zéro clic.

> [!warning] Les requêtes « enseigne » sont navigationnelles
> Quelqu'un qui tape `arbre à chat animalis` veut Animalis. Nous apparaissons huitième et il ne clique pas. C'est le moteur des impressions du store, et c'est un moteur qui ne convertit pas. Les deux seuls clics du relevé viennent de `arbre a chat b&m` et `arbre a chat noz`.

## 5. Le pari « priorité 1 » du vault ne s'est pas matérialisé

`SEO — Carte mots-clés` § 6 appelle `arbre a chat maine coon` « la meilleure ligne du tableau, priorité 1, c'est là que la première position se joue », sur un volume relevé de 5 400.

Mesure : l'article fait **1 impression en 28 jours**, en position 5,0. Même constat sur `chat-griffe-canape`, 1 impression en position 4,0.

Une position 5 sur une requête à 5 400 recherches par mois rendrait des centaines d'impressions. L'écart dit que le volume Ubersuggest relevé sans accents ne décrit pas ce que Google envoie. **À vérifier avant de rejouer un arbitrage sur ces chiffres** : c'est le même instrument qui a fixé tous les planchers de la carte.

## 6. Ce qui a été corrigé le 2026-11-05

- **Meta description de `/collections/arbres-a-chat`**, qui était vide sur la page money principale. 149 caractères, title préservé (le bloc `seo` se remplace en entier).
- **`/collections/arbre-a-chat-sol-plafond` ajoutée au pied de page**, dans `sections/ch-footer.liquid`, blocs ordinateur et mobile. C'était la seule des huit collections à n'être liée depuis aucune page. Vérifié servi.
- Constat à retenir : **le pied de page est écrit en dur dans le thème**, il ne lit aucun menu de l'admin. Modifier `footer-boutique` dans Shopify n'a aucun effet visible.

## 7. Ce qui reste ouvert

- L'arbitrage des coloris, § 2. C'est le plus gros gisement d'URL, et il appartient au catalogue.
- Les quatre collections à 42-75 de position : c'est là que se joue le trafic marchand, pas dans l'indexation.
- `hamac-chat` et `niche-pour-chat` sont liées depuis le pied de page depuis leur création et restent jamais crawlées : le lien interne seul ne suffit pas à déclencher un crawl sur ce domaine.
- La demande d'indexation manuelle n'est pas disponible : le compte `loris09890` n'a pas accès à la propriété chateliers, elle y figure en « Non confirmé ».
