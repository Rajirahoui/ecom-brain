---
type: concept
title: Campagne Shopping
aliases: [Google Shopping Ads, Annonce Shopping, Campagne produit]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[Google Merchant Center]]"}
  - {type: complète, target: "[[Campagne Search]]"}
created: 2026-08-26
updated: 2026-08-26
tags: [ecom, concept, google-ads, shopping]
---

# Campagne Shopping

## Définition synthétique

Les annonces produit affichées avec image, prix et marchand, alimentées par le flux du Merchant Center. C'est **la campagne principale de l'e-commerce sur Google** : la plus rentable, celle qui porte l'essentiel du budget, et celle sur laquelle se juge une niche.

Elle place le produit dans une grille de comparaison directe — d'où le fait que le prix, l'image et les avis y pèsent plus que le texte.

## Points importants

- **80 % du budget**, les 20 % restants allant à la Search.
- **Elle dépend entièrement du flux** : produit bloqué au Merchant Center = pas de diffusion.
- **Trois leviers de CTR, par ordre d'impact** : le prix, l'image, les avis vérifiés.
- **Les avis vérifiés remontés dans l'annonce** sont sous-exploités — « 90 % des concurrents ne le font pas ».
- **Une promotion permanente n'est pas affichée** : Google détecte le prix barré en place toute l'année.
- **Elle se lit chez les concurrents comme un signal de maturité** : des annonces portant des avis signalent des acteurs installés.
- **Un CPC max sous l'enchère du marché empêche la diffusion** avant même de coûter de l'argent.

## Méthodes

1. Installer l'app **Google & YouTube** (ou Simprosys) → flux envoyé au Merchant Center → produits validés.
2. Vérifier la **balise de conversion** avant de lancer.
3. Lancer avec un CPC max cohérent avec l'enchère du marché ; en cas de non-diffusion, +10 à 15 centimes.
4. Laisser tourner **7 à 10 jours** avant toute analyse, sans couper pendant la phase d'apprentissage.
5. Surveiller les **termes de recherche** et n'exclure que le franchement hors niche.
6. A/B tester dans l'ordre : prix (drastique), image (pattern concurrent puis différenciation), avis.

## Chiffres

- Répartition 80 % Shopping / 20 % Search — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-11-15-les-quatre-campagnes]] @00:00:17)
- CTR cible ≥ 1 % — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-12-ab-test-shopping]] @00:00:25)
- « 80 % des e-commerçants font du Shopping » — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-04-trendtrack-adlibrary]] @00:11:08)

## Contradictions / points de vue

- ⚠️ **Claim de mécanisme non établie** : Google adapterait les prix montrés en Shopping au profil de dépense de l'internaute (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-08-analyser-marche]] @00:01:10) `asserted`. La personnalisation des résultats existe, la modulation des prix par profil n'est documentée nulle part. La consigne pratique — analyser en navigation privée — reste bonne pour d'autres raisons.

## Sources

- [[wiki/sources/2026-08-26-la-meute-app-google-ads-11-15-les-quatre-campagnes]] @00:00:00 — campagne principale, répartition de budget.
- [[wiki/sources/2026-08-26-la-meute-app-google-ads-12-ab-test-shopping]] @00:00:25 — CTR et leviers d'A/B test.
- [[wiki/sources/2026-08-26-la-meute-app-google-ads-16-apres-le-lancement]] @00:00:46 — diagnostic de non-diffusion.
- [[wiki/sources/2026-08-26-la-meute-app-google-ads-08-analyser-marche]] @00:02:42 — lecture des annonces concurrentes.

## Concepts liés

- [[Campagne Search]] — `complète` : l'un porte le budget, l'autre prolonge sur les requêtes de catégorie.
- [[Google Merchant Center]] — `dépend_de` : sans flux validé, pas de campagne.
- [[CTR]] — voisinage : la métrique qui juge l'annonce.
- [[Nature des campagnes Google]] — voisinage : ce que la part de Shopping dit d'un concurrent.
