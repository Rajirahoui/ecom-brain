---
type: concept
title: Litiges et processeurs de paiement — survie du compte
created: 2026-07-20
updated: 2026-07-20
tags: [paiement, stripe, shopify, sav, risque]
sources: [[05_CERVEAU_META_ADS/wiki/sources/2026-07-20-qamar-boutique-module|2026-07-20-qamar-boutique-module]]
---

# Litiges et processeurs de paiement

L'equivalent cote paiement du [[compte-pub-restreint]] cote pub : un compte processeur blackliste ne se rouvre pas. Source : video 046 + coaching 050. Claims cited.

## La regle de survie

- **SAV quotidien obligatoire** : boite mail lue et repondue au moins 1 fois/jour. Clients sans reponse → litiges bancaires → **blacklist definitive Stripe/Shopify Payments** (« ensuite vous ne pouvez plus rouvrir ») → obligation de passer par des agences. Au-dela de 100-200 ventes/jour : deleguer le SAV.
- **Annoncer les delais partout** (vrais, en fourchette : « 6 a 10 jours ouvres ») : page de paiement, FAQ, footer, et email de confirmation de commande modifie → reduit drastiquement les mails et litiges. Delais constates : AliExpress ~12 j, agent 6-8 j.
- Configuration avec les **vraies informations legales** (SIRET, numero fiscal, KBIS) — validation 24-48 h.

## Processeurs

- **Shopify Payments + Stripe** (principal ; versements J+7 puis J+3 avec l'historique — gerer le fonds de roulement en scaling : ne pas surdepenser en pub avant les payouts).
- **PayPal : a retirer en testing** — des clients retrouvent le produit sur AliExpress et ouvrent des litiges meme livres ; le remettre en phase marque (contenu propre, packaging neutre). En Allemagne PayPal est incontournable MAIS reserves bloquees (ex. 4 kEUR geles sur 10 kEUR encaisses plusieurs mois) = frein tresorerie debutant (050) — une raison de plus d'eviter l'Allemagne au debut ([[cross-market-duplication]]).

## Packaging et origine

Via l'agent : possible de cacher les mentions « Chine », **mais « vous ne dites pas non plus que ca vient de France, il ne faut pas mentir »** (046, [12:59]) — coherent avec [[dropshipping-halal]] (position no 4 et 9).
