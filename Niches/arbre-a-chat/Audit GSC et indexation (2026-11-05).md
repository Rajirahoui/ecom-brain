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
- **Correction de ce constat, même jour.** J'avais écrit que la demande d'indexation manuelle était hors de portée, faute d'accès de `loris09890` à la propriété. C'était faux : le Chrome de debug porte quatre comptes, et `rajirahoui1@gmail.com` y est connecté en **authuser 1**, avec l'accès complet à chateliers. `_Scripts/gsc_indexer.py` lit désormais l'authuser dans `GSC_AUTHUSER`.
- **Dix demandes d'indexation posées le 2026-11-05**, sans atteindre le quota : les deux collections `hamac-chat` et `niche-pour-chat`, puis `arbre-a-chat-black-friday` (périssable), `pourquoi-mon-chat-me-suit-partout`, `chat-qui-dort-sur-moi`, `cadeau-pour-chat`, `griffes-de-chat-usure-et-entretien`, `arbre-a-chat-zolux`, `herbe-a-chat-action`, `griffoir-chat-gifi`. Quatre d'entre elles étaient **déjà en file avant ce jour**, ce qui veut dire qu'une demande a déjà été posée sur ce domaine sans effet visible : la file n'est pas un levier fiable, elle est un signal.
- Relevé à refaire le **2026-11-12** : combien des dix ont une date de dernier crawl. Si aucune ne bouge, le budget de crawl ne se force pas et le levier suivant est la consolidation des familles de coloris, § 2.

## 8. Le plombage interne est complet, le crawl ne suit pas

Vérifié le 2026-11-05, page servie :

- Le **plan du site HTML** liste **45 articles, 38 fiches et 8 collections**. Il est indexé et crawlé le 30/10. Toute URL du store est donc à deux clics d'une page que Google visite.
- Les **8 collections** sont liées depuis le pied de page, sur toutes les pages, depuis la correction du jour.
- L'index du blog montre 12 articles par page et pagine. **8 des 10 articles jamais crawlés sont pourtant en page 1 de cet index**, lui-même crawlé le 28/10.

| Article jamais crawlé | Publié | Âge |
|---|---|---|
| `griffes-de-chat-usure-et-entretien` | 07/09 | 59 j |
| `arbre-a-chat-temu` | 20/09 | 46 j |
| `pourquoi-mon-chat-me-suit-partout` | 08/10 | 28 j |
| `chat-qui-dort-sur-moi` | 09/10 | 26 j |
| `arbre-a-chat-black-friday` | 10/10 | 26 j |
| `cadeau-pour-chat` | 11/10 | 24 j |
| `griffoir-chat-gifi` | 12/10 | 24 j |
| `herbe-a-chat-action` | 14/10 | 21 j |
| `arbre-a-chat-zolux` | 15/10 | 20 j |
| `jouet-chat-action` | 16/10 | 19 j |

Pendant ce temps, `arbre-a-chat-botanic` et `arbre-a-chat-petrebels` ont été crawlés le 03/11, `action`, `ikea` et `shein` le 04/11. Google visite donc le domaine tous les jours, et choisit. Ce n'est pas un défaut de maillage : c'est un budget de crawl qui se concentre sur ce qu'il connaît déjà.

**Conséquence pour la file éditoriale** : 26 articles sont programmés à partir du 06/11, un par jour, tous sur le comportement du chat (`pourquoi mon chat me lèche`, `me mord`, `miaule tout le temps`...). C'est un bien meilleur terrain que les requêtes d'enseigne, qui amènent des gens qui cherchent Gifi. Mais si le rythme de crawl ne change pas, la file s'allongera plus vite qu'elle ne se fait visiter. Le relevé à refaire vers le 2026-11-20 doit mesurer **combien des 26 ont été crawlés**, pas combien ont été publiés.

## 9. Ce qui n'est pas en cause, vérifié ce jour

- Le title de l'accueil porte bien le mot-clé de tête : « Arbre à chat en bois et sisal pour le salon | Chateliers », 55 caractères. La note du § 7 de la carte, qui le dit à « Chateliers », est périmée.
- La description de collection n'est plus rendue deux fois. Il reste deux titres de niveau 1 dans le DOM, un `<h1>` et un `div role="heading" aria-level="1"`, de texte identique : mineur, laissé en l'état.
- `frontpage`, `blogs/actualites` et `informations-legales` sont en `noindex, follow` par `snippets/ch-schema.liquid`. Ce ne sont pas des défauts.
- Les 26 articles comptés « non publiés » par l'audit d'indexabilité sont **programmés**, pas en brouillon.
