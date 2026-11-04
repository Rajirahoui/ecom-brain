---
type: livrable
title: "SEO : les articles de la-fontaine-chat, mesurés"
niche: arbre-a-chat
etape: 7a
releve: 2026-11-04
tags: [ecom, seo, teardown, blog, concurrents, arbre-a-chat]
---

# SEO : les articles de la-fontaine-chat, mesurés

> Le blog est le gros morceau de ce concurrent : 176 URL sous `/blogs/infos` sur 245 URL au sitemap.
> Deux questions à trancher : sa longueur d'article contredit-elle notre format court du 02/11, et son blog vend-il.
> Prolonge `SEO — teardown la-fontaine-chat.com, le texte des pages (2026-11-04)`, § 7, qui laissait ce chiffre ouvert.

## 0. Ce que vaut l'échantillon

- **5 articles lus sur 10 tirés au hasard** parmi les 176, soit 2,8 % du blog. Les 5 autres ont rendu HTTP 429.
- Deux tentatives antérieures ont échoué entièrement : 20 URL demandées pendant 50 minutes, toutes throttlées. Leur hôte limite agressivement une IP qui enchaîne les pages.
- Les chiffres ci-dessous sont donc des ordres de grandeur, pas une distribution. Ils suffisent pour trancher les deux questions, pas pour calculer une moyenne de blog.
- Mesure faite sur le bloc `<main>` de la page servie. Le `<h1>` n'y apparaît pas : il est rendu hors de `<main>` chez eux, ce qui n'autorise pas à dire qu'il manque.

## 1. Les cinq articles

| Article | Mots | H2 | H3 | Gras | FAQ | Encart à retenir | Liens vers le catalogue |
|---|---|---|---|---|---|---|---|
| `grande-fontaine-ou-plusieurs-petites-multi-chats` | 1 027 | 7 | 3 | 9 | oui | oui | **0** |
| `meilleures-fontaines-eau-chat-2026` | 1 586 | 12 | 5 | **47** | oui | non | **0** |
| `fontaine-chat-marque-connue-vs-no-name` | 924 | 6 | 3 | 9 | oui | oui | **0** |
| `fontaine-silencieuse-connectee-ou-avec-capteur` | 777 | 8 | 0 | 8 | oui | non | 1 collection |
| `pourquoi-mon-chat-met-il-ses-pattes-dans-leau` | 558 | 5 | 0 | 6 | non | non | **0** |

Médianes : **924 mots**, 7 H2, 9 gras. FAQ sur 4 sur 5, balisage `FAQPage` servi sur 3 sur 5 (types `Question` et `Answer` présents). Aucun sommaire sur les cinq. `Person` est déclaré dans le schéma des cinq, donc un auteur existe au balisage.

## 2. Première réponse : leur longueur ne contredit pas notre format court

924 mots de médiane, 558 au plus court, un seul article au-dessus de 1 500 et c'est son comparatif « meilleures fontaines 2026 » qui porte 47 gras. **Le format court décidé par Raji le 02/11, 700 à 900 mots, est dans leur plage.** La règle des 2 000 mots de la formation n'est pas ce que pratique le concurrent qui vend, et rien dans ce relevé ne demande de rallonger nos articles.

Ce qui distingue leur article long, ce n'est pas la longueur : c'est **l'intention**. Le comparatif annuel est la seule page du lot à viser une requête d'achat, et c'est la seule qui dépasse 1 500 mots. Le rapport se lit dans l'autre sens : on allonge quand la requête est commerciale, pas pour atteindre un quota.

## 3. Deuxième réponse : leur blog ne vend pas

**Un article sur cinq pointe vers une collection. Aucun ne pointe vers une fiche produit.** Médiane de liens commerciaux par article : **0**.

C'est le trou de leur dispositif, et il est large. 176 pages d'information sur l'hydratation du chat, un catalogue de 45 fiches à côté, et presque aucun chemin entre les deux. Le blog capte, le catalogue vend, et rien ne relie les deux étages.

Notre situation est l'inverse, et c'est à notre avantage : l'audit du 13/10 § 4 a compté **25 des 40 articles de Chateliers qui lient `/collections/arbres-a-chat`**, et 9 qui lient les muraux. Nos articles ont une destination commerciale, les leurs pas.

> [!check] Ce qu'on ne copie pas
> Leur volume d'articles impressionne et leur maillage ne suit pas. Produire 174 pages sans bascule vers le catalogue, c'est payer du trafic en contenu et le rendre à Google. Notre règle reste celle de la recette : un guide sans destination commerciale est un article de média, pas une page de store.

## 4. Ce qui reste ouvert

- La distribution réelle sur 176 articles : il faudrait un relevé étalé sur plusieurs jours pour sortir du 429, ou une sonde à une page par heure.
- Leur fréquence de publication et la date du premier article : non relevées, elles diraient en combien de temps ce volume a été construit.
- Leurs 47 gras sur un article de 1 586 mots sortent du plafond du vault (2 à 6 par article). Le relevé ne dit pas si ça leur profite ou si ça leur coûte : à surveiller sur la position de ce comparatif, pas à imiter.
