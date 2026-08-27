---
type: concept
title: Suivi de conversion
aliases: [Pixel de conversion, Pixel Google Ads, Conversion tracking, Action de conversion, Tracking des conversions]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META, TECHNIQUE]
knowledge_domain: ecommerce
relations:
  - {type: permet, target: "[[Stratégie d'enchère]]"}
  - {type: permet, target: "[[Retargeting]]"}
created: 2026-08-08
updated: 2026-08-27
tags: [google-ads, tracking, rgpd, shopify]
---

# Suivi de conversion

## Définition synthétique

Le suivi de conversion est le dispositif qui renvoie à la régie publicitaire l'information « cette visite issue d'un clic payant a débouché sur un achat ». Concrètement, une action de conversion est déclarée côté Google Ads et un fragment de code — le pixel — est posé sur la boutique pour la déclencher. C'est la brique qui conditionne tout le reste : sans elle, la plateforme ne sait pas ce qui a vendu, aucun ROAS n'est calculable produit par produit, et aucune enchère automatique n'a de matière pour apprendre.

## Points importants

- **Ce que c'est** : un bout de code posé sur le site, qui crée une communication entre la boutique — Shopify en l'occurrence — et Google Ads, de sorte que la plateforme sache quel client venu d'une annonce a acheté (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:12:23) `asserted`. Voir [[Shopify]] et [[Google Ads]].
- **Ordre d'installation** : le pixel se pose *avant* le lancement des campagnes, une fois les produits approuvés et les comptes liés. La source en fait le point le plus important de sa méthode, la collecte de données passant avant la rentabilité immédiate (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:33:48) `asserted`.
- **Ce que la donnée permet à la plateforme** : identifier qui sont les acheteurs, à quel moment ils achètent, et cesser d'exposer l'annonce aux profils sans similitude avec les acheteurs passés — l'auteur décrit un affichage arbitré selon le profil et l'horaire (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:13:27) `asserted`.
- **Attribution fractionnaire** : quand un visiteur clique sur une annonce puis achète un autre produit, Google répartit la conversion entre les références, ce qui produit des nombres de ventes à virgule dans les rapports (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:07) `asserted`. À savoir avant de lire un ROAS produit par produit.
- **Fragilité de la pose manuelle** : un suivi installé à la main doit être tenu à jour et se désynchronise ; l'auteur déclare avoir rencontré des problèmes de tracking récurrents dans ce mode (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:14) `asserted`. Un tracking faux est pire qu'un tracking absent : il produit des décisions de coupe et de scaling sur des chiffres qui ne veulent rien dire.
- **Applications tierces citées** : [[Simprosys]], via son onglet dédié au tracking, et une seconde application nommée Nabu — installation en quelques clics, maintien à jour automatique, contre un abonnement mensuel (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:14, @00:34:46) `asserted`. La transcription automatique déforme le nom Simprosys ; la correction est portée par la page source.

### Consentement RGPD — exigence générale, absente de la source

La vidéo n'aborde à aucun moment le consentement. Pour une boutique qui vend en France et dans l'Union européenne, le dépôt de traceurs publicitaires et la transmission de données de conversion à une régie supposent le recueil préalable du consentement de l'internaute, une bannière permettant de refuser aussi simplement que d'accepter, une politique de confidentialité qui décrit ces traitements, et un mode de fonctionnement dégradé lorsque le consentement est refusé. Conséquence opérationnelle : les conversions remontées sont un sous-ensemble des ventes réelles, et l'écart entre les ventes Shopify et les conversions Google Ads est normal. **Ce paragraphe est une exigence générale du marché FR/EU, pas une claim de la vidéo ; il ne comporte volontairement aucun chiffre.**

> [!warning] Ligne licite / ligne interdite (gate HALAL)
> - **Licite** : mesurer ses propres ventes, avec le consentement de l'internaute, pour piloter des enchères et savoir ce qui vend réellement.
> - **Interdit** : déclencher des conversions qui ne correspondent à aucune vente, ou utiliser les données récoltées pour afficher au client une rareté, une urgence ou un chiffre de popularité qui n'existe pas. La mesure sert à décider, jamais à fabriquer de la preuve.
- **Une balise mal installée fait remonter de mauvaises informations, donc Google Ads s'optimise mal** — étape présentée comme primordiale (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-09-10-configuration]] @00:00:00) `asserted`. Rien ne casse visiblement : c'est toute la mesure post-lancement qui devient fausse.
- ⚠️ **Le tracking TikTok est jugé moins fiable que celui de Meta**, sur une même période et une même audience. L'auteur le formule comme une **théorie** et admet que le problème peut venir de sa propre configuration. Sa parade : juger la rentabilité **globale** plutôt que plateforme par plateforme. (source: [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:12:09) — `asserted`
- **Hypothèse d'attribution, non mesurée** : TikTok serait en haut du funnel, la conversion se produisant ensuite via Meta ou en organique quand la personne retape le nom de la marque. Donnée comme hypothèse. (source: [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:13:15) — `asserted`
- 📌 **Le vault n'a aucune procédure de pixel Meta ou TikTok.** La balise Google et le Consent Mode sont couverts ; l'installation des pixels sociaux n'est écrite nulle part, alors qu'une audience de reciblage n'existe pas sans eux.

## Méthodes

1. **Déclarer l'action de conversion** côté Google Ads : menu Objectifs → Récapitulatif → Créer une action de conversion → type site web (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:14) `asserted`.
2. **Préférer une application tierce à la pose manuelle** sur Shopify : renseigner le compte Google Ads et le compte Merchant Center dans l'application, laisser l'installation se faire et le suivi rester à jour (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:46) `asserted`.
3. **Vérifier avant de lancer** que des conversions remontent effectivement, puis seulement lancer les campagnes.
4. **Contrôler la cohérence** entre les ventes de la boutique et les conversions remontées, en gardant à l'esprit l'attribution fractionnaire et la perte liée aux refus de consentement.

## Chiffres

> [!caution] Conflit d'intérêt
> L'auteur de la source vend un accompagnement e-commerce et recommande des outils tiers. Le chiffre ci-dessous est un ordre de grandeur donné à l'oral, jamais une grille tarifaire vérifiée.

- 5 à 10 €/mois — coût mensuel évoqué pour une application tierce de suivi de conversion sur Shopify — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:46)

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:12:23 — définition du pixel et de la traçabilité entre la boutique et Google Ads.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:13:27 — ce que la plateforme fait de la donnée de conversion pour arbitrer l'affichage.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:33:48 — pose du pixel avant lancement, primauté de la collecte de données.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:14 — désynchronisation du suivi posé manuellement, recommandation d'une application tierce.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:46 — seconde application citée, installation et coût mensuel.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:07 — attribution fractionnaire des conversions entre produits.

> Les horodatages absents de la liste de claims de la page source sont lus directement dans le transcript brut de la même vidéo. Ils portent le label `asserted` — affirmation de l'auteur, sans mesure publiée. Aucun label n'a été relevé.
- [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:12:09 — fiabilité comparée des trackings, et le jugement en global.

## Concepts liés

- [[Stratégie d'enchère]] — relation déclarée `permet` : les modes automatiques, ROAS cible en tête, n'existent que s'ils reçoivent des conversions fiables.
- [[ROAS]] — voisinage opérationnel, aucune relation déclarée : la valeur de conversion remontée par le pixel est le numérateur du ROAS.
- [[Simprosys]] — voisinage opérationnel, aucune relation déclarée : application citée pour poser et maintenir le suivi.
- [[Shopify]] et [[Google Ads]] — les deux extrémités de la liaison que le pixel établit.
- [[Retargeting]] — `permet` : sans pixel posé, pas d'audience à recibler.
