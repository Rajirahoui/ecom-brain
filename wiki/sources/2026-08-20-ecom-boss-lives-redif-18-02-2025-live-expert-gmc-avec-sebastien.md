---
type: source
title: "EcomBoss live — Expert GMC Sébastien : configuration, théorie des 100 € et barrières à l'entrée"
created: 2026-08-23
updated: 2026-08-23
tags: [ecom-boss, live, gmc, suspension, opsec, refus-gate]
sources: "[[raw/transcripts/2026-08-20-ecom-boss-lives-redif-18-02-2025-live-expert-gmc-avec-sebastien]]"
auteur: "Sébastien (expert déblocage GMC, Fiverr — 5 déblocages sur 6 commandes) + Gaspard, Hugo (EcomBoss)"
duree: 01:12:37
conflit_interet: "l'invité vend la prestation de déblocage décrite (150 €, engagement de résultat) ; l'hôte vend sa formation"
---

# EcomBoss live — Expert GMC Sébastien : configuration, théorie des 100 € et barrières à l'entrée

## Résumé

Masterclass de configuration GMC par un spécialiste du déblocage, puis Q&A dense : la « théorie des 100 € », la règle du produit unique pour valider, la dilution multi-shops, et un long passage barrières à l'entrée/OPSEC. Une claim de l'hôte est **rejetée** (piratage de contenu).

## Claims

- **[00:02:36]** `asserted` — Config GMC : nom = **nom commercial** du site (pas l'entité juridique), adresse = siège social, téléphone = celui du site ; **infos service client complétées APRÈS validation** du GMC, pas avant. → concepts: [[Suspension GMC]], [[Google Merchant Center]]
- **[00:05:35]** `asserted` — Délai d'acheminement déclaré **< 10 jours** : au-delà, le site est flagué dropshipping et le risque de blocage monte — noté dans les politiques Google. → concepts: [[Délai de livraison annoncé]], [[Suspension GMC]]
- **[00:08:07]** `asserted` — Footer en 3 colonnes (aide/support · politiques · coordonnées avec SIREN, TVA, horaires, moyens de paiement) et **concordance stricte** footer = page contact = GMC, au caractère près (« une virgule dans l'adresse et c'est niqué »). → concepts: [[Suspension GMC]]
- **[00:11:33]** `asserted` — La politique de retour répond à **toutes** les questions du parcours : échanges ? changement d'avis ? erreur de commande ? cassé ? étapes du remboursement ? sous quelle forme ? méthode de renvoi ? — « montrer à Google que vous prenez soin du client ». → concepts: [[Rétractation 14 jours]], [[Suspension GMC]]
- **[00:15:04]** `asserted` — Premier passage : **zéro grosse réduction, zéro avis importé** (avis seulement 1-2 semaines après validation, quand ça tourne) ; première image = produit sur **fond blanc sans texte** (c'est elle qui diffuse) ; FAQ et fioritures : le plus simple possible. → concepts: [[Suspension GMC]], [[Avis importés et conformité]]
- **[01:09:53]** `asserted` — **Description jamais en onglet dépliant** au passage du GMC (misrep vécue) — pavé visible d'abord, dépliant après validation. → concepts: [[Suspension GMC]]
- **[01:08:35]** `asserted` — **Valider le GMC avec un seul produit** (multiplier les produits multiplie les erreurs possibles), puis passer à 15+ produits pour la campagne ; fiches produit dupliquées d'un même modèle validé. → concepts: [[Suspension GMC]], [[Boutique monoproduit déguisée]]
- **[00:24:55]** `asserted` — **« Théorie des 100 € » (méthode Hugo)** : dépenser ~100 € en Search une semaine avant de lancer le Shopping — « Google baisse un peu la garde » ; appliquée 7 fois par l'hôte, toujours passée. Un élève est passé sans — la règle est un réducteur de risque, pas une condition. → concepts: [[Suspension GMC]], [[Timeline GMC vers Ads]]
- **[00:25:20]** `asserted` — Règle d'or : ne lier le GMC à Google Ads que quand **tous les produits sont verts depuis 24 h**. Red flag pile à la liaison = problème côté Ads → supprimer le compte Ads, en recréer un (autre email, autres moyens de paiement), relier après levée de réserve. → concepts: [[Timeline GMC vers Ads]]
- **[00:31:22]** `asserted` — L'adresse IP n'est **pas** un facteur de blocage (testé VPN, lieux, machines) ; la concordance du site l'est. Les numéros VoIP passent tant que quelqu'un décroche. Jamais écrire « dropshipping » à la vérification annonceur — « vente de marchandises en ligne ». → concepts: [[Suspension GMC]]
- **[00:36:03]** `asserted` — **Dilution du risque de ban** : une boutique par gros marché (anglophone/francophone), et Hugo va plus loin — un shop Search + un shop Shopping séparés : « tu es à un ban de perdre ton business ». → concepts: [[Cross-market duplication]], [[Suspension GMC]]
- **[00:57:27]** `asserted` — Fenêtres de lancement GMC : le rush Q4/Black Friday est le **pire** moment ; « en juillet, c'est trop facile, tout passe ». → concepts: [[Suspension GMC]], [[Produits saisonniers Q4]]
- **[00:44:37]** `asserted` — Barrières à l'entrée licites, à monter dès la rentabilité (« avant de se verser son premier salaire ») : branding fort, photoshooting propre + **watermark** sur toutes les photos (DMCA en 30 minutes), UGC payés à des micro-influenceurs de la niche (~200 €/vidéo), pub TV à heure creuse pour un « vu sur M6 » licite (~1 500 €), produits personnalisés ou compliqués, et le principe « le luxe ne se brade pas » (prix cassé = warning client). → concepts: [[Empreinte SEO]], [[Preuve invérifiable]]
- **[00:32:39]** `asserted` — Jamais de thème piraté : DMCA Shopify, compte sauté en plein scaling (cas vécu dans le groupe). → concepts: [[Suspension GMC]]

## Contradictions repérées

- **⛔ REJETÉE — [00:47:11]** (hôte) : « au début, on teste, on pirate — le site commence avec du contenu d'un concurrent étranger ». Vol de contenu/contrefaçon — contredit le gate (pas de contrefaçon) et expose au DMCA que la même discussion recommande d'utiliser contre les copieurs. **Arbitrage Raji 2026-08-23 : rejet — nos stores partent de contenus propres.**
- ⚠️ Signalée sans rejet — [00:43:20] : mentions légales postées en **image** pour être introuvable par recherche texte (anti-spy). Lisible par l'humain mais juridiquement fragile (accessibilité). Non retenu comme pratique par défaut.
- ⚠️ Mentionné, non recommandé même par les intervenants : achat de GMC « tout faits » (groupes Facebook Pakistan/Inde) — fiscalité et identité incontrôlables.
- Le « < 10 jours » de délai déclaré ne contredit pas notre plafond HALAL de 30 j : l'un est un seuil de **risque GMC**, l'autre une borne de licéité. Les deux se cumulent : déclarer vrai ET viser < 10 j.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau INTENTION** — théorie des 100 €, produit unique de validation, description hors onglet, règle des 24 h verts, dilution multi-shops, fenêtre juillet : promotion vers `Merchant_Center_et_Flux_Produit.md` § 2/§ 6 bis (réconciliation `précise`).
- **Cerveau MÈRE** — barrières à l'entrée licites : matière pour la stratégie générale (signalé).
