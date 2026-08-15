---
type: entity
title: Meta Ads Library
aliases: [Ads Library, Bibliothèque publicitaire Meta, Facebook Ads Library]
entity_kind: plateforme
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [NICHE, META]
relations:
  - {type: permet, target: "[[Preuve concurrent parti de zéro]]"}
  - {type: permet, target: "[[Ratio ads actives-inactives]]"}
created: 2026-07-19
updated: 2026-08-15
tags: [outil, meta-ads, spy-tool, gratuit]
---

# Meta Ads Library

## Ce que c'est

La bibliothèque publicitaire publique de Meta — **la source de vérité** de l'analyse concurrentielle côté interruption : elle contient TOUTES les pubs actives (les spy tools en ratent). Gratuite. L'équivalent Meta du Google Ads Transparency Center déjà cité dans [[Angle marketing]]. Source : modules 1/2 Qamar + coachings. Claims `cited` sauf mention.

## Techniques de recherche

- Par **domaine nettoyé** (sans https:// ni slash final), puis « View Ads » sur la page : le compte d'ads peut passer de 40 à 150 car certaines pubs renvoient vers des advertorials ([[Advertorial]]).
- Par **mots-clés** : génériques e-com (free shipping, % off, get yours) + mots-clés de niche. **Multilingue obligatoire** (EN/FR/DE minimum) pour cartographier les marchés.
- Filtres : ads **actives** + **date de création > 2 semaines** (une pub active depuis 2 semaines+ ramène des ventes, sinon elle aurait été coupée [01:08]).
- Mention « **4+ publicités utilisent ce contenu** » = créa dupliquée car elle performe.
- Recherche SANS filtre actif : si les lancements récents bien exécutés ont toutes leurs ads inactives, le produit ne prend plus.
- Navigation « Go to page → Page transparency » pour ne pas perdre son scroll.

## Seuils de lecture

- Ad active > 1 mois = concurrent forcément rentable (011, [01:28]).
- Pub > 3 semaines-1 mois = phase de testing du concurrent validée.
- Ratios : [[Ratio ads actives-inactives]].

## ⚠️ Le hack anti-espionnage : les pubs « objectif Impressions » (coaching 148)

Piège tendu volontairement : des annonceurs lancent des pubs en **objectif Impressions à ~10 EUR/jour**. Elles ne vendent rien mais **remontent en tête du tri par impressions** — les copieurs répliquent la mauvaise créa. « La winneuse est peut-être trois ou quatre publicités derrière » [13:40]. **Parade : croiser DEUX tris** — impressions décroissantes dans la Library ET ancienneté de diffusion via [[TrendTrack]] (une pub qui tourne depuis longtemps a forcément de la traction).

## Trouver les leaders quand la recherche échoue (coaching 135)

1. Reprendre **la phrase la plus répétée dans l'ad copy** du concurrent connu et la chercher telle quelle.
2. **Se faire retargeter volontairement** : ajouter au panier chez le concurrent, avancer jusqu'au checkout, quitter — les autres vendeurs apparaissent dans le feed.
3. Chercher le produit sur Google, Instagram, Facebook.

## Vérifier CE que vendent les ads — recherche par URL de destination (session 2026-07-21)

Le comptage d'ads d'une PAGE ne dit pas sur quel PRODUIT elles portent :

1. Chercher **l'URL exacte de la page produit** en `keyword_unordered` (ex. `vitivie.com/products/antivol-pro`).
2. Ajouter `start_date[max]` pour compter les ads > 1 mois.
3. Si l'URL n'est pas indexée : extraire les liens sortants réels des cartes (`l.facebook.com/l.php?u=` décodé).

**Cas d'école (vérifié en session, 2026-07-21)** : vitivie.com affichait 180+ ads attribuées à l'antivol de volant. Vérification par URL : antivol = **0 ad active**, traceur GPS = **180 actives dont 130 > 1 mois**. Une pub vend le produit vers lequel elle redirige, quel que soit son contenu vidéo.

## Règle d'or

Seul Meta compte pour l'analyse concurrentielle d'interruption — Amazon, Google Shopping ne sont PAS des concurrents au sens de cette méthode (022). « Dans la bibliothèque publicitaire, il faut se perdre, il faut se balader » (014, [14:25]). Symétrique côté Google : c'est la SERP qui est l'arbitre, pas la Library.

## Sources

- [[wiki/sources/2026-07-19-qamar-recherche-produit-module]] — techniques et seuils.
- [[wiki/sources/2026-07-20-qamar-analyse-concurrentielle-module]] — méthode multilingue (026).
- [[wiki/sources/2026-07-20-qamar-coachings-groupes]] — leaders introuvables (135), hack impressions (148 via testing).

## Concepts / entités liés

- [[Preuve concurrent parti de zéro]] — la preuve se lit ici.
- [[TrendTrack]] / [[AdSpy]] — les compléments payants (historique, ancienneté).
- [[SERP]] — l'arbitre équivalent côté Google.
