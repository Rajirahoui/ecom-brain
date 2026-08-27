---
type: concept
title: AB test
aliases: [A/B test, Test AB, Split test, AB testing]
topics: []
knowledge_domain: ecommerce
cerveaux: [TECHNIQUE, CREATION]
relations:
  - {type: utilise, target: "[[Taux de conversion]]"}
created: 2026-08-23
updated: 2026-08-27
tags: [ecom, concept, cro, mesure]
---

# AB test

## Définition synthétique

Comparaison contrôlée de deux variantes (page, offre, prix, email) sur un trafic réparti, tranchée par les données et non par l'intuition. La discipline tient en trois exigences : assez de volume, assez de temps, et ne mesurer que les visiteurs réellement exposés au changement.

## Points importants

- **Volume** : ~3 000 visites minimum par variante (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-11-07-26-live-expert-bundle]] @00:18:24) `asserted` ; « des milliers », confirmé côté CRO (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-26-01-25-live-cro-avec-louis]] @00:25:16) `asserted`.
- **Durée** : 1-2 semaines minimum — la semaine porte sa propre saisonnalité (week-end ≠ mardi) (source: live CRO @00:23:00) `asserted`.
- **Significativité statistique** : plus l'écart entre les deux taux est petit, plus il faut de données — calculateurs en ligne, notion de minimum detectable effect (source: live CRO @00:23:27) `asserted`.
- **Périmètre de mesure** : un test sous la ligne de flottaison (FAQ) ne se compte que sur les visiteurs qui l'ont vu — compter tout le trafic noie l'effet (source: live CRO @00:24:21) `asserted`.
- **Jamais en phase de testing débutant** : le trafic n'y suffit pas, l'A/B test est un outil de scaling (source: live bundle @00:17:59) `asserted`. Les grosses marques testent en continu et remettent le gagnant en concurrence.
- Cas d'usage à haut rendement documentés : frais de port (sweet spot 4,99 €), profondeur de remise email (-15 % ≈ -25 %), prix (« tu ne peux pas perdre à A/B tester : si ça ne marche pas, tu rechanges »).
- **Un test doit être drastique** : 120 € → 80 € ou 150 €, jamais 119 € → 116 € (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-12-ab-test-shopping]] @00:02:11) `asserted`.
- **Une modification à la fois**, quelques jours d'observation, puis la suivante — sinon la donnée ne dit plus ce qui a produit l'effet (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-17-21-analyser-scaler-deleguer]] @00:00:23) `asserted`.
- **L'A/B testing s'applique aussi aux collaborations créateur** : tester des formats et des créateurs plutôt que conclure sur un seul essai — le taux de réponse et la variance y sont trop élevés pour qu'un essai unique décide. (source: [[wiki/sources/2026-08-27-la-meute-app-marketing-influence-strategie-et-criteres]]) — `asserted`

## Méthodes

1. Une hypothèse écrite (« si j'augmente X, alors Y »).
2. Une variable à la fois ; trafic réparti (50/50 ou pondéré) ; outils : VWO (gratuit), AB Convert/ShipScout (frais de port), A/B natif Klaviyo (emails).
3. Verdict à significativité atteinte seulement ; le gagnant repart en concurrence.

## Chiffres

- ~3 000 visites/variante — plancher praticien — 2026-07 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-11-07-26-live-expert-bundle]] @00:18:24)
- 1-2 semaines — durée minimale — 2025-01 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-26-01-25-live-cro-avec-louis]] @00:23:00)

## Contradictions / points de vue

- Aucune — trois intervenants convergent (bundle, CRO, email).

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-26-01-25-live-cro-avec-louis]] — méthodo complète et cas frais de port.
- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-11-07-26-live-expert-bundle]] — plancher de volume, interdiction en phase testing.
- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] — A/B sur la profondeur de remise.
- [[wiki/sources/2026-08-27-la-meute-app-marketing-influence-strategie-et-criteres]] — le test appliqué aux collaborations.

## Concepts liés

- [[Taux de conversion]] — relation `utilise` : la métrique arbitrée.
- [[Frais de port]] — le cas d'usage le plus rentable documenté du corpus.
