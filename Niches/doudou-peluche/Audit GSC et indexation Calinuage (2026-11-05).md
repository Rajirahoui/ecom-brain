---
niche: doudou-peluche
store: calinuage.com
type: audit
date: 2026-11-05
source: Search Console API (searchAnalytics + urlInspection), Admin API, storefront
---

# Audit GSC et indexation Calinuage : le catalogue est sain, huit collections portent un verdict périmé

## 0. Les trois lignes

- **180 URL inspectées, 141 indexées.** Aucun défaut technique sur les fiches : les 8 jamais crawlées sont ACTIVE, dans le canal, dans le sitemap.
- **8 collections réelles et pleines portent un verdict « noindex » daté du 22-23 octobre**, quand elles étaient encore vides. Le thème noindexe une collection vide ; les tags sont arrivés après, le verdict n'a pas suivi. `/collections/doudou`, 27 produits, tête de niche, en fait partie.
- **368 impressions et 5 clics sur 30 jours**, première impression le 23/10. Position moyenne 68,7 → 46,9. La courbe monte, elle part de zéro.

## 1. L'état d'indexation, 180 URL

| Verdict | Nombre | Lecture |
|---|---|---|
| Envoyée et indexée | **141** | accueil, 2 index de blog, 5 articles, 26 collections, 12 pages, 95 fiches |
| Exclue par la balise noindex | 28 | 19 vides et dépubliées (attendu) + **8 pleines, verdict périmé** + `frontpage` (attendu) |
| Google ne reconnaît pas cette URL | 7 | 6 fiches + 1 article publié ce matin |
| Explorée, actuellement non indexée | 3 | `/agents.md` (attendu), 2 fiches de famille dupliquée |
| Introuvable (404) | 1 | `laver-un-doudou`, crawlé le 02/11, publié le 03/11 |

## 2. Les 8 collections à verdict périmé, par valeur

| Collection | Produits | Requête de tête |
|---|---|---|
| `/collections/doudou` | 27 | doudou |
| `/collections/cadeau-naissance` | 34 | cadeau de naissance |
| `/collections/doudou-plat` | 27 | doudou plat |
| `/collections/doudou-personnalise` | 16 | doudou personnalisé |
| `/collections/doudou-lapin` | 11 | doudou lapin |
| `/collections/peluche-singe` | 4 | peluche singe |
| `/collections/coffret-naissance` | 1 | coffret naissance |
| `/collections/peluche-girafe` | 1 | peluche girafe |

Vérifié ce jour : les 8 rendent 200, sans aucune balise `robots`, avec leurs cartes produit, **et servent exactement les mêmes octets à Googlebot qu'à Chrome** (161 786 o sur `/collections/doudou` dans les deux cas). Le `noindex` que GSC affiche n'existe plus sur la page ; c'est la mémoire du crawl du 22-23 octobre.

Correction appliquée : demande d'indexation sur les 8, par la Search Console, `_Scripts/gsc_indexer.py`. Quota Google ≈ 10 par jour et par propriété.

## 3. Les 8 fiches hors index : rien à réparer

6 jamais crawlées (`doudou-oie-personnalise-creme`, `-kaki`, `doudou-plat-lapin-oursons-calins`, `peluche-herisson`, `peluche-oie-blanche`, `peluche-singe-orange-a-longs-bras`) et 2 crawlées non indexées (`peluche-cochon-allongee-35-cm`, `peluche-dinosaure-t-rex-gris`).

Les 8 sont ACTIVE, dans le canal Online Store, créées le 21 ou 23 octobre, présentes dans `sitemap_products_1.xml` (106 URL). Le sitemap est crawlé. Les 2 crawlées-non-indexées suivent le motif déjà relevé sur Chateliers : **Google garde une page par famille quasi identique** (une seule peluche allongée 35 cm, un seul T-Rex). Les 6 autres attendent leur tour de budget de crawl, 13 jours après publication.

## 4. Ce qui porte le trafic, 28 jours

187 impressions, 4 clics sur les pages :

| Page | Impressions | Clics | Position |
|---|---|---|---|
| `/collections/ours-en-peluche` | 98 | 0 | 71,9 |
| `/collections/peluche-lion` | 20 | 0 | 68,8 |
| `/` | 9 | **3** | 3,8 |
| `/products/peluche-singe-rose-a-longs-bras` | 5 | **1** | 4,6 |

49 impressions sur les requêtes, 0 clic : `ours en peluche` 24 imp position 69,9 · `doudou vache` 5 imp 83,6 · `nounours en peluche` 95. Tout le volume mesurable est sur des génériques en page 7 ou plus loin. Les 4 clics viennent de la marque et d'une fiche en position 4,6.

## 5. Les 18 collections dépubliées n'ont rien coûté

Contrôle demandé après coup : **0 impression sur 28 jours** pour les 18, sur un total de 369 impressions et 68 pages. La dépublication n'a retiré aucun trafic. Elles apparaîtront en 404 dans le rapport GSC pendant quelques semaines, c'est le comportement attendu.

## 6. Ce qui n'est pas en cause, vérifié ce jour

- **robots.txt** : aucune ligne ne bloque `/collections/` ni `/products/`.
- **Sitemaps** : index complet, 6 fichiers, 106 fiches, tous crawlés.
- **Le blog** : 6 articles publiés, 5 indexés ; `laver-un-doudou` a été crawlé le 02/11, la veille de sa bascule du 03/11 à 08:00, et `cadeau-naissance-original` est passé en ligne ce matin. Les deux se résoudront au prochain crawl. **23 articles restent programmés jusqu'au 28/11.**
- **`/agents.md`** : fichier de découverte agentique servi par Shopify, annoncé dans `sitemap_agentic_discovery.xml`. Crawlé le 24/10, non indexé. Comportement normal, rien à corriger.
- **`/pages/guide-7-premiers-jours`** : `noindex, follow` volontaire, c'est la page de l'ebook offert.

## 7. Ce qui reste ouvert

- La demande d'indexation ne garantit rien : elle met en file, Google décide. À remesurer le 12/11 sur les 8 collections.
- Les volumes Ubersuggest restent non confirmés par le terrain, comme sur Chateliers : `ours en peluche` produit 24 impressions en 28 jours à la position 69,9, ce qui ne dit rien de son volume réel.
- Les familles quasi identiques (6 oies personnalisées, 3 phoques, 8 vaches) vont continuer à ne garder qu'une page chacune. L'arbitrage variantes contre fiches séparées n'est pas tranché.
